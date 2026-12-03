---
title: Immutable Backup and Recovery
doc_type: current-state
status: active
owner: engineering
last_updated: 2026-12-03
---

# Immutable backup and recovery

PostgreSQL backups replicate from Mumbai (`ap-south-1`) to a private bucket
in Hyderabad (`ap-south-2`). The destination uses SSE-S3 and defaults to S3
Object Lock Compliance mode for 30 days. Public access is blocked, the bucket
requires TLS, and the bucket owner controls objects. Cross-Region Replication covers
`digitvav3/db-backups/`, `demo/db-backups/`, and `legacy-v2/db-backups/`.
Source delete markers are excluded. Both regions use the same AWS account.
Regional recovery still depends on access to that account.

This setup protects PostgreSQL dumps and the release recovery set. ODK,
application attachments, and EBS snapshots have separate recovery procedures.

## Daily and monthly backups

Staging and demo use the application backup process at 01:30 and 02:30 UTC
respectively. See [Backup and Restore](backup.md) and the
[demo runbook](public-demo-deployment.md). The legacy v2 systemd timer runs at
12:25 UTC. Its uploader sends the
completed dump and SHA-256 sidecar with PUT-only access to its source prefix.
The initial migration backfilled the latest eligible backup per UTC day for
the preceding 30 days.

EventBridge invokes Lambda `digitva-hyderabad-backup` at 14:15 UTC daily. It
checks each environment's latest completed backup against a 25-hour window
for the dump timestamp and S3 upload time. It verifies the replica's SHA-256
and Compliance retention and saves one dump and checksum pair
per UTC month under `monthly/<environment>/<YYYY-MM>/database.dump` and
`database.dump.sha256`. The pins have separate 365-day Compliance retention.
The monthly dump transitions to Deep Archive after 30 days, and its lifecycle
expiry is set for day 367. Lambda errors and missed runs have CloudWatch alarms
with an SNS topic. Check subscription confirmation and delivery when handing
alert ownership over.

At rollout, the recovery bucket held 91 daily dumps and 91 matching checksum
sidecars (31 staging, 30 demo, and 30 legacy v2). Every version checked had
Compliance retention and SSE-S3 (`AES256`). The latest checksum-verified dumps
restored into isolated PostgreSQL instances with 148, 147, and 64 public tables,
respectively. A synthetic canary arrived as a Compliance replica and S3 refused
permanent deletion of its protected version. Two live Lambda runs verified all
three monthly pins without creating duplicate versions, and an EventBridge
invocation succeeded.

## Operator setup and verification

The [automation sources](../../scripts/immutable-backup/) contain
`lambda_function.py`, `digitva-upload-v2-backup.py`, and example systemd
units. Render [the AWS settings template](../../scripts/immutable-backup/config/aws-settings.example.json)
in a private working directory. Supply `SOURCE_BUCKET`, `DESTINATION_BUCKET`,
and `AWS_PROFILE` from operator configuration. Verify all three by checking
the profile's caller identity and the two buckets' regions and ownership.
Resolve `__AWS_ACCOUNT_ID__`, `__SOURCE_BUCKET__`, and `__DESTINATION_BUCKET__`
in the rendered settings and inspect the result before applying it. Mount
points, instance identifiers, account identifiers, and notification recipients
belong in the operator's deployment configuration.

1. Create the private destination with Object Lock enabled, enable versioning
   in both buckets, and verify public access blocks and encryption. Leave the
   default retention unset for the pilot. Copy a pilot dump and checksum
   sidecar to the destination, verify the checksum, and complete an isolated
   PostgreSQL restore. Then enable the 30-day Compliance default and explicitly
   apply Compliance retention to both pilot versions. Verify pilot protection
   before enabling replication and backfilling.
2. Apply the scoped bucket and IAM policies. Separate the uploader's scoped
   `PutObject` from the replication identity and the monitor's scoped read and
   monthly copy permissions. Restrict version downloads and archive retrieval
   to the recovery operator role. Preserve the object-lock policy during any
   role or bucket-policy change. Merge the new source replication and lifecycle
   rules by ID so unrelated rules stay intact. The destination daily lifecycle
   starts expiring current objects on day 31. S3 continues to protect each
   locked version through its retain-until date. Keep the monthly lifecycle rule
   scoped to the archive.
3. Install and enable the legacy v2 units with the private environment and
   paths filled in. Run the uploader once, then check both files and their
   replicated versions before a backfill.
4. Package and deploy `lambda_function.py` with handler
   `lambda_function.lambda_handler`. Run it twice and check for one protected
   monthly pair per environment before enabling the scheduled invocation.
   Check an actual EventBridge invocation and verify both alarms and a
   confirmed SNS receiver.
5. Upload a synthetic dump and sidecar under an authorized replica prefix but
   outside the monitor's live dump selection. Verify that both arrive with the
   expected SHA-256 and Compliance retention. Once retention is confirmed, use
   the synthetic version ID to check that S3 refuses permanent deletion.

## Recover a database

1. Choose the environment and recovery point. Run `list-object-versions`
   against `DESTINATION_BUCKET` in `ap-south-2`. Record the exact object key
   and version ID for both the dump and checksum sidecar. Inspect those versions
   with `head-object` for encryption, retention, and storage class.
2. For a Deep Archive dump, request retrieval with `restore-object` for the
   exact key and version ID. Wait for `head-object` on that version to show
   `ongoing-request="false"` and an expiry for the temporary copy. Then
   download both files with `get-object --version-id` from Hyderabad.
3. Calculate SHA-256 locally and compare it with the trusted sidecar. Load the
   dump with `pg_restore --exit-on-error --no-owner --no-privileges` into a
   fresh, isolated database on a compatible PostgreSQL version. Verify the
   migration head, expected schema, and representative counts offline.
   Keep the dump and restored data inside the authorized recovery environment.
4. Review the chosen recovery point, expected loss of later writes, and the
   cutover and rollback plan before changing `DATABASE_URL` or routing
   traffic. Preserve the current live database and keep it out of the restore
   command. Follow the reviewed cutover procedure in [Backup and Restore](backup.md).

### Offline restore drill

Run this Bash block in an authorized recovery environment. Set the exact
keys and version IDs selected above, an AWS recovery profile, and
`RECOVERY_SCRATCH_ROOT` to a protected directory. Preload the trusted
`postgres:17` image for a compatible dump. The database runs in disposable
tmpfs with networking disabled and uses only the container's local socket.

```bash
set -euo pipefail
umask 077
: "${AWS_PROFILE:?Set the recovery profile}" "${DESTINATION_BUCKET:?Set the destination bucket}"
: "${DUMP_KEY:?Set the dump key}" "${DUMP_VERSION_ID:?Set the dump version ID}"
: "${SIDECAR_KEY:?Set the checksum key}" "${SIDECAR_VERSION_ID:?Set the checksum version ID}"
: "${RECOVERY_SCRATCH_ROOT:?Set a protected scratch directory}"

scratch=$(mktemp -d "${RECOVERY_SCRATCH_ROOT%/}/digitva-restore.XXXXXXXX")
container=''
cleanup() {
  local docker_status=0
  if [[ -n "$container" ]]; then
    docker rm -f "$container" >/dev/null || docker_status=$?
  fi
  rm -f -- "$scratch/database.dump" "$scratch/database.dump.sha256"
  rmdir -- "$scratch"
  return "$docker_status"
}
trap cleanup EXIT

aws --profile "$AWS_PROFILE" --region ap-south-2 s3api get-object \
  --bucket "$DESTINATION_BUCKET" --key "$DUMP_KEY" \
  --version-id "$DUMP_VERSION_ID" "$scratch/database.dump" >/dev/null
aws --profile "$AWS_PROFILE" --region ap-south-2 s3api get-object \
  --bucket "$DESTINATION_BUCKET" --key "$SIDECAR_KEY" \
  --version-id "$SIDECAR_VERSION_ID" "$scratch/database.dump.sha256" >/dev/null

expected=$(awk 'NR == 1 {print tolower($1); exit}' "$scratch/database.dump.sha256")
actual=$(shasum -a 256 "$scratch/database.dump" | awk '{print $1}')
if [[ ! "$expected" =~ ^[0-9a-f]{64}$ || "$actual" != "$expected" ]]; then
  printf '%s\n' 'Dump checksum mismatch' >&2
  exit 1
fi

container=$(docker run -d --pull=never --network none \
  --tmpfs /var/lib/postgresql/data:rw,nosuid,nodev,mode=700 \
  -e POSTGRES_HOST_AUTH_METHOD=trust -e POSTGRES_DB=digitva_restore_drill \
  postgres:17 -c listen_addresses='')
ready=false
for attempt in {1..60}; do
  if docker exec "$container" sh -ec \
    'test "$(cat /proc/1/comm)" = postgres &&
     pg_isready -h /var/run/postgresql -U postgres -d digitva_restore_drill' >/dev/null; then
    ready=true
    break
  fi
  sleep 1
done
[[ "$ready" == true ]]

docker exec -i "$container" pg_restore --exit-on-error --no-owner --no-privileges \
  -h /var/run/postgresql -U postgres -d digitva_restore_drill < "$scratch/database.dump"
docker exec "$container" psql -X -v ON_ERROR_STOP=1 \
  -h /var/run/postgresql -U postgres -d digitva_restore_drill -Atc \
  "SELECT count(*) FROM information_schema.tables
   WHERE table_schema = 'public' AND table_type = 'BASE TABLE';"
```

## Recover the deployed release

The release set contains 19 objects under
`code/d4fc40bb96ce0fc50ba589577c1b9e4e2e8f9e27/` with 365-day Compliance
retention. The automation sources and configuration snapshots are kept in
`ops/digitva-backup-automation.tar.gz` under that recovery prefix. Use retained
version IDs and verify the downloaded files against `SHA256SUMS`, then
follow the set's `RESTORE.md`:

- Recreate the main checkout from `DigitVA-main.bundle` at commit
  `d4fc40bb96ce0fc50ba589577c1b9e4e2e8f9e27`.
- Restore `vendor/smartva-analyze` from `SmartVA-Analyze.bundle` at
  `790af12b84c724f3f85e82813cfc2e4c705b6277` and `vendor/who-icd11-api` from
  `who-icd11-api.bundle` at `6be9169fbc15eedd5db180150591bd8740f3a66a`.
  Compare `git submodule status` with the committed gitlinks.
- Load the archived arm64 image `digitva-app-d4fc40bb9-linux-arm64.oci.tar`
  and verify its release revision. Check the archived
  `expo-web-v2026.12.03.1.tar.gz` and `expo-web-v2026.12.03.1-who-package.tgz`,
  along with the signed Collect/Collect Plus APKs and Play AAB, against the
  release checksums. See [Android Release Builds](android-release-builds.md).

The Git bundle download and exact checkout passed. Recover application
secrets and access to the signer separately. A whole-service recovery drill
remains pending. Proposed ECS exercises are a monthly restore from S3
Standard and a quarterly Deep Archive retrieval followed by an isolated
restore.
