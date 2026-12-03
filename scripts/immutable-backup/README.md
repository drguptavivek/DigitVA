# Immutable backup workflows

This directory contains the deployed S3 replica checker, its focused tests, and the source uploader and systemd schedule for legacy PostgreSQL dumps. Names that identify an AWS account, bucket, host path, or host user are runtime settings or template placeholders. The S3 prefixes, Mumbai source region, Hyderabad destination region, and backup schedules describe the workflow.

## Check and package the Lambda

Run the tests from this directory in separate Python processes:

```sh
python3 -m unittest -v test_lambda_function.py
python3 -m unittest -v test_upload_backup.py
```

The Lambda test substitutes harmless bucket names before importing the handler. Both suites use an in-memory S3 fake and make no AWS calls.

Package the Lambda source for the AWS Python 3.12 runtime:

```sh
zip -j /tmp/immutable-backup-lambda.zip lambda_function.py
```

The Lambda reads required `SOURCE_BUCKET` and `DESTINATION_BUCKET` settings. Set optional `LEGACY_V2_PREFIX` to `legacy-v2/db-backups/minerva_v2/` after the uploader has populated that prefix. Its daily EventBridge schedule is `cron(15 14 * * ? *)` UTC. The reviewed account-specific role and resource settings are shown in `config/aws-settings.example.json`, which uses placeholders for account and bucket values.

The deployed timeout is 300 seconds. The rollout invocations took under
10 seconds each. Check observed durations as dump sizes grow.

The handler validates the newest daily dump by its UTC timestamp filename and S3 upload time, streams the dump and compares it with the adjacent SHA-256 sidecar, checks that the Hyderabad replica matches and has Compliance retention, and keeps one stable monthly copy. Monthly objects use `monthly/<environment>/<YYYY-MM>/database.dump` and `database.dump.sha256`; their metadata records the canonical hash and source key to resume safely after a partial write. Monthly objects receive a 365-day Compliance lock. S3 checksum fields, metadata, and retention are checked on later runs without downloading archived objects.

## Configure the legacy v2 uploader

The uploader reads required `SOURCE_BUCKET` and `LEGACY_BACKUP_DIR` environment settings. It sends one dump and its checksum to `legacy-v2/db-backups/minerva_v2/` in `ap-south-1`, using the instance role. The `--backfill` option uploads at most one verified dump per UTC day for the preceding 30 days.

Use an unprivileged service account that can read the database dump directory. An existing dump owner can run the service. For a fresh install, a dedicated non-login service user is optional if it has the required read access. Grant the EC2 role `s3:PutObject` only for `arn:aws:s3:::${SOURCE_BUCKET}/legacy-v2/db-backups/minerva_v2/*`. The uploader does not need bucket listing or read access. Keep its systemd state directory private to the service account.

Render the service template into a private temporary directory. The dump path is rendered as a quoted systemd value, so it can contain spaces.

```sh
umask 077
unit_tmp=$(mktemp -d)
trap 'rm -rf "$unit_tmp"' EXIT
export BACKUP_SERVICE_USER=backup-uploader
export SOURCE_BUCKET=your-source-bucket
export LEGACY_BACKUP_DIR='/srv/database backups'
export UNIT_OUTPUT="$unit_tmp/digitva-v2-backup-upload.service"
python3 - <<'PY'
import os
from pathlib import Path

template = Path("digitva-v2-backup-upload.service.example").read_text()
directory = os.environ["LEGACY_BACKUP_DIR"]
if any(character in directory for character in '\n\r"\\%'):
    raise SystemExit("The backup directory contains unsupported systemd characters")
values = {
    "BACKUP_SERVICE_USER": os.environ["BACKUP_SERVICE_USER"],
    "SOURCE_BUCKET": os.environ["SOURCE_BUCKET"],
    "LEGACY_BACKUP_DIR": directory,
}
for name, value in values.items():
    template = template.replace(f"@{name}@", value)
if any(f"@{name}@" in template for name in values):
    raise SystemExit("A systemd service setting is missing")
Path(os.environ["UNIT_OUTPUT"]).write_text(template)
PY
sudo install -o root -g root -m 0644 "$UNIT_OUTPUT" /etc/systemd/system/digitva-v2-backup-upload.service
sudo install -o root -g root -m 0644 digitva-v2-backup-upload.timer /etc/systemd/system/digitva-v2-backup-upload.timer
sudo install -d -o root -g root -m 0755 /usr/local/libexec
sudo install -o root -g root -m 0755 digitva-upload-v2-backup.py /usr/local/libexec/digitva-upload-v2-backup.py
sudo systemctl daemon-reload
sudo systemctl start digitva-v2-backup-upload.service
```

Check the dump and checksum in both regions, then run
`sudo systemctl enable --now digitva-v2-backup-upload.timer`. The timer runs
at 12:25 UTC each day, after the configured database backup time. The service
clears inherited AWS profile and credential variables so the instance role
is used. For an initial historical fill, run the uploader under the same
service identity and environment with a transient systemd unit:

```sh
BACKUP_SERVICE_USER=backup-uploader
SOURCE_BUCKET=your-source-bucket
LEGACY_BACKUP_DIR='/srv/database backups'
sudo systemd-run --wait --collect \
  -p "User=$BACKUP_SERVICE_USER" \
  -p StateDirectory=digitva-v2-backup-upload \
  -p StateDirectoryMode=0700 \
  -p UMask=0077 \
  --setenv "SOURCE_BUCKET=$SOURCE_BUCKET" \
  --setenv "LEGACY_BACKUP_DIR=$LEGACY_BACKUP_DIR" \
  --setenv AWS_CONFIG_FILE=/dev/null \
  --setenv AWS_SHARED_CREDENTIALS_FILE=/dev/null \
  /usr/bin/python3 /usr/local/libexec/digitva-upload-v2-backup.py --backfill
```

Verify the uploaded dump and checksum pairs before relying on the daily timer.
