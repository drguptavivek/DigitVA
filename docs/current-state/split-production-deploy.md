---
title: Split Production Deploy Runbook
doc_type: current-state
status: active
owner: engineering
last_updated: 2026-12-10
---

# Split Production Deploy Runbook

How to deploy a new version to the disaggregated (split) production: a reverse
proxy host, an app host running Docker Compose, and a database host running
native PostgreSQL. Run each step by hand over SSM. Placeholders and file
locations are as in [Split Production TLS](split-production-tls.md); this
runbook does not repeat the one-time setup described there.

For Digitvav3 staging, use the repository's `scripts/deploy-staging.sh <full-git-sha>`
from the Mac after the `Server images` workflow passes. It connects through SSM
to `i-0b2caee6465bfcac1` (`digitva` profile, `ap-south-1`), verifies a database
backup before deployment, preserves the hosted Android APK override, and prints
the previous image's rollback command. The shared server-side procedure remains
`scripts/deploy-server.sh`; neither script builds on the server.
The shared SSM command helper is `scripts/ssm.sh`; load-test scripts use the
same helper.

## Digitvav3: matched web release before the server image

This is the release sequence for the split WHO/app build introduced on
2026-10-25. Preparing these instructions does not authorize a deployment.
The accepted diagnostic run
[40198746587](https://github.com/drguptavivek/DigitVA/actions/runs/40198746587)
used source `3eaaf3b0c9b4f01763c3aa98685c106040687a48` with publishing disabled.
Its `expo-web-dev-3eaaf3b` artifact is not a published release or an updated
Compose pin. See [acceptance results](expo-connectivity-profile.md).

1. From the reviewed `main` commit, dispatch **Expo web export release**
   (`.github/workflows/expo-web-release.yml`) with `publish=true` and a new,
   unused `expo-web-vYYYY.MM.DD[.N]` tag. The workflow currently accepts only
   `main`; confirm the run's resolved `headSha` is the intended web source.
   From the operator's checkout, with `WEB_TAG` set to that new tag:

   ```bash
   gh workflow run expo-web-release.yml --ref main -f publish=true -f tag="$WEB_TAG"
   ```

2. Require both **Build WHO package** and **Build DigitVA app**, followed by
   **publish**, to succeed. The first job produces a package and complete-file
   hashes; the second verifies that exact input before exporting the app.
   Inspect `web-bundle-profile.json` in the run artifact: all gates must pass,
   the canonical instrument must be deferred, and `who_component.source_commit`
   must match the run's `headSha`. Do not waive a gate because export succeeded.

3. Download and verify the published release into a new directory:

   ```bash
   gh release download "$WEB_TAG" --dir "$RELEASE_DIR" \
     --pattern "$WEB_TAG.tar.gz*" --pattern "$WEB_TAG-who-package.tgz*" \
     --pattern who-build.json
   (cd "$RELEASE_DIR" && shasum -a 256 -c "$WEB_TAG.tar.gz.sha256")
   (cd "$RELEASE_DIR" && shasum -a 256 -c "$WEB_TAG-who-package.tgz.sha256")
   ```

   Set `RELEASE_DIR` to an empty operator-owned directory first. Compare
   `who-build.json` version/source/hash values to the run's profile and the
   app archive's `asset-manifest.json` `components.who`. Both archives belong
   to one release. Deploy the **complete app archive** through the existing
   image build; do not serve the WHO package archive as a second frontend.
   Production hosts need neither Node nor a separate WHO installation.

4. Set only `EXPO_WEB_TAG` and `EXPO_WEB_SHA256` in `docker-compose.yml`
   `x-release-pins` to the published app tag and verified **app tarball** SHA.
   Commit and push those pins. This produces a new **server source commit**;
   it will differ from the web build commit because it records the release
   pins. Do not use the WHO archive hash for `EXPO_WEB_SHA256`. Retain the
   Android/SmartVA pins and the existing immutable WHO ICD/DORIS image digest
   unless separately approved. Read the running engine's reported version;
   an image tag or Compose comment alone does not establish the DLL version.

5. Dispatch **Server images** for the full 40-character server commit:

   ```bash
   gh workflow run server-images.yml --ref main -f ref="$SERVER_SHA"
   ```

   The owner approves the `server-images` GitHub environment when requested.
   Wait for success and confirm the image tag is exactly `SERVER_SHA`.
   Publishing a web release alone does not change a running server.

6. In an approved staging window, run the repository wrapper from the Mac:

   ```bash
   scripts/deploy-staging.sh "$SERVER_SHA"
   ```

   It uses SSM, verifies the database backup, refuses a dirty host checkout,
   checks disk and image availability, deploys without server-side builds,
   and verifies the hosted APK files and unrelated `.env` settings did not
   change. Keep `DIGITVA_ANDROID_APK_DIR=/app/private/android-hosted`; staging's
   hosted APK 0.3.10 is independent of the older Compose APK pin. Require
   `DEPLOY_STAGING_OK`; record its previous commit/image and rollback command.

7. Check the installed public manifest reports the intended web tag/source
   and matching WHO metadata, app health is healthy, and migration current
   equals head. In a newly opened browser tab, sign in and check coding,
   `/app/training/interview`, resume/save/reload of an owned test interview,
   and the ICD search panel. Verify manifest/HTML/worker revalidation and
   hashed immutable assets through the public ingress. Existing tabs may
   retain their current worker until closed; do not force-activate an update
   during an interview. The public asset cache must contain no API responses,
   answers or private form definitions. Preserve TRN01's single-stage/NQA-off
   configuration. Healthy containers alone are not signed-in UI acceptance.

For an interactive staging session, the operator can use:

```bash
aws ssm start-session --target i-0b2caee6465bfcac1 --region ap-south-1 --profile digitva
```

Use the deployment output's rollback command as the `ubuntu` checkout owner
on `/data/DigitVA`, or `make prod-rollback TAG=<previous-full-image-sha>` there.
Rolling back the server commit restores its previous web release pins as well;
do not mix old/new WHO chunks or manually replace files in an immutable image.
Keep the verified backup and follow section 6 for any schema/data recovery.

```
Proxy host (nginx, public TLS) ──HTTPS :8000──► App host (ingress, app, Celery, Redis, WHO ICD-11 API, DORIS demo)
                                                       └──TLS :5432──► DB host (PostgreSQL 18)
```

Only the app host changes in a normal deploy. The proxy and database hosts
are checked, not changed.

## 0. Before you start

- Read the release's commit message and `handoff.md` "deploy notes" for new
  `.env` keys, migrations, or proxy changes.
- Pick a quiet time: a deploy restarts the app, worker and beat (about a
  minute of 502s through the proxy).
- On the app host, work as the user that owns the checkout, in the repo
  directory, and define the compose command once per session:

```bash
DC="docker compose --env-file .env --env-file /data/digitva-db.env -f docker-compose.yml -f docker-compose.external-db.yml"
```

`make prod`, `make prod-pull` and `make prod-down` use this command on this
host (they add the external-db overlay because `/data/digitva-db.env` exists)
plus `docker-compose.images.yml`, so `$DC` for `ps`, `exec` and `logs` below
also needs `-f docker-compose.images.yml` appended. **Nothing is built on the
host** ([policy](../policy/server-builds.md)): the app, worker, beat and DORIS
services run `ghcr.io/drguptavivek/digitva-app:<git sha>`, built by the
`Server images` GitHub workflow (native arm64 runner) from the commit being
deployed. Before a deploy, run that workflow for the release commit
(Actions, Server images, ref = the commit or `main`) and note the full sha.

## 1. Checks on the proxy and database hosts (no changes)

Proxy host:

- `sudo nginx -T | grep -E "client_max_body_size|proxy_pass|proxy_ssl_name|proxy_ssl_verify"`
  shows `client_max_body_size 55m` (or more), `proxy_pass https://<APP_PRIVATE_IP>:8000`,
  `proxy_ssl_name <BACKEND_TLS_NAME>`, `proxy_ssl_verify on`.
- The case list CSV export (`GET /api/v1/cases/export.csv`) streams registration
  numbers in plaintext. A proxy location for it must not buffer or spool to disk:
  `proxy_buffering off;` and `proxy_max_temp_file_size 0;` (the app also sends
  `X-Accel-Buffering: no`, which nginx honours, but the directives do not depend
  on the header). `deploy/ingress-routes.conf` already has them for the ingress.
  Check with `sudo nginx -T | grep -E "proxy_buffering|proxy_max_temp_file_size"`.
- `sudo certbot certificates` shows the public certificate valid.

Database host:

- `systemctl is-active postgresql@18-main` prints `active`.
- `sudo -u postgres psql -Atc "show max_connections"` is at least 40 (the
  app host uses at most 18).
- `df -h /data` has room for the migration and a day of WAL.

## 2. Preflight on the app host (no changes)

Record what is running now, for rollback:

```bash
git rev-parse HEAD | tee ~/deploy-previous-commit
$DC images | tee ~/deploy-previous-images
```

Configuration:

```bash
stat -c '%a %n' /data/digitva-db.env                     # 600
grep -E '^FLASK_(ENV|DEBUG)=' .env                        # prints nothing
for k in PUBLIC_BASE_URL APP_BIND_IP STATIC_ASSET_VERSION ATTACHMENT_STORE S3_SERVER S3_BUCKET S3_PREFIX S3_ACCESS_KEY_ID S3_SECRET_ACCESS_KEY SECRET_KEY CAPTCHA_HMAC_KEY AUTH_FACTOR_ENCRYPTION_KEY PII_KEM_PUBLIC_KEY PII_KEM_KEY_ID PII_BLIND_INDEX_KEY; do
  grep -q "^$k=." .env && echo "ok   $k" || echo "MISSING $k"
done
grep -q '^MAIL_BASE_URL=' .env && echo "rename MAIL_BASE_URL to PUBLIC_BASE_URL"
# PII KEM private key: outside the checkout, deploy user, 0600 (`make prod*`
# refuse otherwise; the checkout is bind-mounted into every app container).
key=$(sed -n 's/^PII_KEM_PRIVATE_KEY_PATH=//p' .env | tail -n1); key=${key:-/data/digitva-secrets/pii_kem_private_key}
stat -c '%a %U %n' "$key"                                  # 600 <deploy user>
case "$key" in "$PWD"/*|/*/../*|[!/]*) echo "MOVE the key outside the checkout";; esac
test ! -e private/pii_kem_private_key || echo "MOVE private/pii_kem_private_key to $key and delete the copy"
```

**First deploy after the key move (2026-10-21 fix batch).** Hosts that kept
the key at the old default `./private/pii_kem_private_key` must move it before
`make prod-pull`, or `make ensure-secrets-prod` stops the deploy:
`sudo install -d -m 700 -o <deploy user> /data/digitva-secrets && mv
private/pii_kem_private_key /data/digitva-secrets/ && chmod 600
/data/digitva-secrets/pii_kem_private_key` (back it up apart first). Beat then
starts with `private/` masked; DORIS runs the image's code (a new image on
every deploy).

Certificates (expiry dates; renew first if either is within 30 days):

```bash
sudo openssl x509 -in /etc/digitva-app/tls/server.crt -noout -enddate -ext subjectAltName
sudo openssl x509 -in /etc/digitva-db/ca.crt -noout -enddate
```

Database reachable over verified TLS from a throwaway container, before
anything is stopped:

```bash
$DC run --rm --no-deps --entrypoint sh minerva_app_service -c \
  'psql "$DATABASE_URL" -Atc "select current_user, version()"'
```

Stop here if any check fails.

## 3. Back up

A verified dump to the bucket (`<S3_PREFIX>db-backups/<db>/`), without
pruning older dumps:

```bash
$DC exec minerva_app_service flask backups db-dump --no-prune
$DC exec minerva_app_service flask backups db-list --limit 3
```

The newest line must say success. Note its object key for rollback. The
database volume's EBS snapshot is an independent second copy.

## 4. Deploy

New `.env` keys from the release notes go in first (and bump
`STATIC_ASSET_VERSION`). Then one command, which repeats step 3's verified
backup, checks out the sha, pins it and pulls:

```bash
scripts/deploy-server.sh <full git sha of the Server images build>
```

It refuses a sha whose image is not in GHCR (`docker manifest inspect`),
stops if the dump is not a success or the checkout has local changes, runs
`git checkout --detach <sha>` (the checkout is bind-mounted into the app,
worker and beat, so code and image must be the same commit), updates the
submodule, writes `DIGITVA_IMAGE_TAG=<sha>` to `.env`, runs `make prod-pull`
(`compose pull` and `up -d --no-build`, then the host log shipping, see
"Container logs" below; no builder, no build cache), waits for `minerva_app` to be
healthy, checks `flask db current` equals `flask db heads`, prints disk use,
and removes images other than this sha and the previous one.
The app container runs `flask db upgrade` before gunicorn starts; the worker
and beat wait for the app to be healthy. First deploy on a host: do the
one-time GHCR login in "Registry access" below; the script sets
`DIGITVA_IMAGE_TAG`.

Watch it come up:

```bash
$DC ps
$DC logs -f --since 5m minerva_app_service     # until gunicorn reports "Booting worker"
```

### Maintenance page

While a deploy runs, users see a "site under maintenance" page, not errors.
The ingress (`deploy/ingress-routes.conf`, shared by `doris-public-nginx.conf`
and `doris-public-nginx-tls.conf`) serves `deploy/maintenance/maintenance.html`
(English and Hindi) with status 503, `Retry-After: 120` and `Cache-Control:
no-store`. Paths under `/api/` get JSON instead, so the mobile app sees a
transient error, keeps its data and retries:
`{"error":{"code":"maintenance","message":"..."}}`.

- Automatic: whenever the app upstream gives nginx a 502, 503 or 504 (container
  restart during `make prod-pull`), nginx answers with the page.
- Switch: `scripts/deploy-server.sh` creates `deploy/maintenance/on` before
  step 5 and removes it once migrations are at head. nginx tests the file per
  request, so the ingress is not restarted. `/nginx-health` stays 200.
- Failure: the flag is removed only if `minerva_app` is healthy; otherwise it
  stays and the script prints the command. Clear it by hand with
  `rm deploy/maintenance/on` (in the checkout) once the app is healthy; turn it
  on by hand with `touch deploy/maintenance/on`.
- The first deploy that ships this recreates `digitva_ingress` to pick up the
  new mount. `ingress-demo.conf` (the demo stack) is not covered.

### Python environment volume

The checkout is bind-mounted over `/app`, so `/app/.venv` is the named volume
`<project>_minerva_venv`, which Docker fills from the image only when the
volume is created. `scripts/deploy-server.sh` removes it before `make
prod-pull` on every deploy, so a new image's dependencies are used. On
2026-10-27 a stale volume kept `pglast` out of the app and the deploy failed
health checks until the volume was removed by hand.

## 5. Post-checks

```bash
$DC exec minerva_app_service flask db heads      # one head
$DC exec minerva_app_service flask db current    # equals the head
$DC ps --format '{{.Name}} {{.Status}}'          # all Up; app (healthy)
```

The backend TLS through the ingress, verified as the proxy verifies it:

```bash
curl -fsS --cacert /etc/digitva-app/tls/ca.crt \
  --resolve <BACKEND_TLS_NAME>:8000:<APP_PRIVATE_IP> \
  https://<BACKEND_TLS_NAME>:8000/health && echo " backend ok"
curl -fsS -o /dev/null -w '%{http_code}\n' --cacert /etc/digitva-app/tls/ca.crt \
  --resolve <BACKEND_TLS_NAME>:8000:<APP_PRIVATE_IP> \
  https://<BACKEND_TLS_NAME>:8000/help/doris-demo           # 200
```

Through the public hostname, from any browser:

1. `https://<PUBLIC_HOSTNAME>/help/doris-demo` loads while logged out.
2. Sign in as an admin; **Admin → System health**: every certificate row OK,
   S3 access, write/delete and "public access blocked" OK.
3. Open one case on the coding screen and one attachment (signed S3 link).

## 6. Rollback

If the post-checks fail and the cause is not obvious within minutes, redeploy
the previous sha (the script prints it on failure; it is also the old
`DIGITVA_IMAGE_TAG`, kept on the host with its image):

```bash
make prod-rollback TAG=<previous full sha>
```

This is the same script without a new backup (`SKIP_BACKUP=1`): detached
checkout of that commit, pin, pull, start. Never `make prod-build`.

Redeploying the previous sha is safe only when that sha contains every
migration revision already applied to the database. If the release added a
revision, the old image cannot start against it: `boot.sh` stops with "the
database is at a migration this image does not contain" and the maintenance
page stays up. Then either roll forward with a fix, or roll back properly:
run `flask db downgrade <previous head>` with the NEW image first (only if
the release notes say the migration is reversible), then redeploy the old sha;
or restore the step 3 dump on the database host (`flask backups db-download
<object key> <path>` on the app host, copy it over, then
`pg_restore --no-owner --no-privileges` into a fresh database and switch
`DATABASE_URL`), never over the live database, and redeploy the old sha.
Restoring loses writes made since the dump.

The checkout stays detached at the deployed sha; each deploy names its sha, so
no `git checkout main` is needed.

## Registry access (one-time, owner)

Images are pulled from GHCR, so the host must be able to read the package
`digitva-app`. Options:

| Option | Trade-off |
| --- | --- |
| Read-only token (recommended): a classic PAT with only `read:packages` (fine-grained tokens cannot read GHCR packages), `echo $TOKEN \| docker login ghcr.io -u <user> --password-stdin` on each host | Packages stay private; a leaked token reads images only. Tied to a person; rotate yearly. Stored in `~/.docker/config.json`, mode 0600. |
| Public package (Package settings, change visibility) | No credentials on hosts. Safe only because the repository is public and `.dockerignore` keeps `.env` and `private/` out; anyone can pull. |
| `GITHUB_TOKEN` from CI | Not usable on servers (expires with the job). |

The first `Server images` run creates the package private and links it to the
repository (`org.opencontainers.image.source`). Create the GitHub environment
`server-images` (Settings, Environments) with required reviewers and the
allowed branch (`main`) and tag (`server-v*`) before the first run.

## Container logs

Policy: [Server Container Log Retention](../policy/server-log-retention.md)
(180 days, nothing dropped, `/data/logs/digitva`, `root:adm` 2750
directory, `root:adm` 0640 files; the setgid directory gives new files the
`adm` group without a `chown`, which neither the unit nor Ubuntu's rsyslogd
AppArmor profile allows).

How it is wired:

- Containers keep Docker's `json-file` driver. `docker-compose.images.yml`
  (servers only; dev never lists it) gives every service the same
  `x-server-logging` options: `tag` = the compose service name, written into
  each JSON line as `attrs.tag`, and `max-size: 50m`, `max-file: "5"` per
  container. Nothing about how containers start depends on the shipping.
  The app image sets `PYTHONUNBUFFERED=1` (print output is not held in a
  block buffer that a crash loses) and `PYTHONFAULTHANDLER=1` (a segfault
  or abort writes the Python traceback to stderr). Gunicorn's access and
  error logs go to stdout/stderr (`boot.sh`, `boot-public-doris.sh`).
- `digitva-logship.service` runs a second `rsyslogd` with
  `deploy/host/rsyslog-digitva.conf` (installed as
  `/etc/rsyslog.d/digitva/rsyslog.conf`, outside the system rsyslog's
  `*.conf` include). It is separate because Ubuntu's own rsyslogd drops to
  the `syslog` user, and Docker's container directories are root-only
  (0710). It runs as root but with no capability at all
  (`CapabilityBoundingSet=`): root owns everything it touches. The unit
  also sets `ProtectSystem=strict` with write access only to
  `/data/logs/digitva` and `/var/lib/digitva-logship`, read-only
  `/data/docker/containers`, `ProtectHome`, `PrivateTmp`, `PrivateNetwork`
  and `NoNewPrivileges`. Ubuntu's rsyslogd AppArmor profile confines it too
  (the installer prints its label from `/proc/<pid>/attr/current`).
- What it does: `imfile` follows `/data/docker/containers/*/*-json.log`
  (new containers are picked up on their own), `mmjsonparse` reads `log`,
  `stream`, `time` and `attrs.tag`, and each line is written as
  `<time> <stream> <message>` to `/data/logs/digitva/<tag>.log`. Control
  characters are written as `#nnn`. Docker splits an entry longer than
  16 KB; each part is its own line, and a part that does not end the entry
  ends in ` [cont]`. A tag that is not a plain name (letters, digits, `_`,
  `-`) or a line that is not JSON goes to `other.log`, with the source file
  (container id) in the line, so a tag can never name a path.
- Public demo: containers with no tag (the demo stack,
  `docker-compose.demo.yml`) go to `demo.log`, each line with its source
  file. This includes the demo ingress access log with visitor IP addresses
  (owner decision 2026-12-10). One marked line in the config, `# DEMO
  SWITCH`, decides it; replacing it with `stop  # DEMO SWITCH` drops them.
- Nothing buffered or dropped: the main queue is `Direct`, so imfile hands
  each line to the file before it reads the next, and it saves its offset
  after every line (`persistStateAfterSubmission`) in
  `/var/lib/digitva-logship`. There is no rate limit and no sampling. A
  `kill -9` or power cut therefore repeats lines, never skips them; when
  the kill lands while the offset file is being rewritten, imfile cannot
  read it ("error reading state file" in the journal) and re-reads that
  container's current file from its start (up to 50 MB of repeats).
  rsyslogd's own messages go to the journal (`journalctl -u
  digitva-logship`); nothing goes to `/var/log/syslog`.
- Gaps (lines lost, not repeated):
  - a deploy removes a container and Docker deletes its log file; lines
    written in the final moment and not yet read are lost (in the
    container test, lines written and removed within the same second were
    all shipped, but this is not guaranteed);
  - if Docker rotates a file while digitva-logship is down, the unread end
    of the renamed `<id>-json.log.1` is not shipped: on restart imfile
    follows the new `<id>-json.log`. The pattern is not widened to the
    renamed files, which would ship every line twice;
  - rsyslog 8.2312 keys its saved offset by inode plus a hash of the
    file's first 512 bytes, but a file still shorter than that is keyed by
    inode alone, and the offset file is not deleted when Docker removes the
    container (seen in the container test both with digitva-logship
    running and stopped). If a new container's log then reuses that inode,
    imfile starts it at the old offset and skips up to its first 511 bytes.
    `sweep-logship-state.sh` (`/usr/local/lib/digitva-logship/sweep-state.sh`,
    `ExecStartPre` of the unit, same sandbox) deletes every offset file
    whose recorded path is gone or now has another inode, and never one of
    a live file, so a start or restart never applies an orphan.
    The deploy path has no such gap. Old containers are removed (step 5 of
    `deploy-server.sh`, and inside `up -d` for every recreated service)
    while digitva-logship runs, so their last lines are read. After
    `up -d`, `make prod-pull` runs the installer with `--reread-since
    <time just before up -d>`: it stops digitva-logship, deletes the
    offsets of every container created since then plus all orphans, and
    starts it again, so each new log is read from byte 0. A new log opened
    at an orphan's offset during `up -d` is thus read again in full: its
    first lines may appear twice, none is missing. The stop lasts a second
    or two, with no container removed meanwhile; lines written then are
    read on start. Left: a manual `docker compose up -d` that recreates a
    container outside a deploy. Stop digitva-logship before such a manual
    recreate and start it after (`sudo systemctl stop digitva-logship`,
    the `up -d`, `sudo systemctl start digitva-logship`). The harness
    reproduces the orphan and checks the sweep and the deploy's re-read.
- Install: `make prod-pull` runs `sudo -n scripts/install-host-logging.sh
  --reread-since <time>` after `up -d` (`make host-logging` runs it without
  the option); a failure prints a warning and does not fail the deploy. The script is idempotent. It checks
  that Docker's root is `/data/docker`, then installs `deploy/host/`: the
  two logrotate files (checked with `logrotate -d` from a copy outside
  `/etc/logrotate.d`), the hourly cron job, the state sweep,
  the AppArmor addition `/etc/apparmor.d/rsyslog.d/digitva` (read-only on
  the container logs, write on `/data/logs/digitva` and the state
  directory; restored on a reload failure), the rsyslog config (checked
  with `rsyslogd -N1` before it replaces the installed one) and the
  systemd unit. A rejected file is not installed and the previous one keeps
  running. The service restarts only when one of them changed. It then
  fails (exit 1, a deploy warning) unless a file in `/data/logs/digitva`
  was written in the last 2 minutes and imfile state files exist.
  `scripts/deploy-staging.sh` prints `logship=<active|inactive|failed>` on
  its `DEPLOY_STAGING_OK` line.
- First rollout: the first deploy with the logging options recreates every
  service, the ingress, both Redis instances and the bundled database
  included. Recreating Redis loses Celery tasks waiting in its queues, so
  check the Celery queues are empty first. Docker's copy of the old logs
  goes with the old containers. That deploy runs the previous
  `deploy-server.sh` (the wrapper starts it before the checkout), but
  `make prod-pull` already comes from the new commit, so the install
  happens in that deploy. Rolling back to a commit before this recreates
  the containers without the tag, so their lines go to `demo.log` until the
  next deploy with it.

Read the logs on the host:

```bash
sudo ls -l /data/logs/digitva/
sudo tail -f /data/logs/digitva/minerva_app_service.log
sudo zgrep -h "Traceback" /data/logs/digitva/minerva_celery_worker.log-*.gz
systemctl status digitva-logship      # is the shipping running
sudo grep -i "killed process" /var/log/kern.log*   # kernel OOM kills (zgrep for .gz)
```

`docker logs` / `$DC logs` work as before, on Docker's copy, until the
container is recreated.

Rotation: `/etc/logrotate.d/digitva`, run daily by Ubuntu's
`logrotate.timer` and hourly by `/etc/cron.hourly/digitva-logrotate`.
Daily, or on the hourly run once a file passes 50 MB (`maxsize`), so a
crash loop's output is rotated and gzipped within the hour. Suffix
`-YYYYMMDD-<epoch>`; gzip from the second rotation on (`delaycompress`, so
lines rsyslog writes before the HUP reaches it are not lost). Deletion is by
age only: `maxage 180`, with `rotate 10000` above the most rotations 180
days can produce, so there is no count or size cap. Empty files rotate too,
so a service that stopped logging still ages out without a separate sweep.
After rotating, logrotate sends `digitva-logship` a HUP so it reopens its
files. The installer also puts `deploy/host/logrotate-rsyslog` in place
of Ubuntu's `/etc/logrotate.d/rsyslog`: `/var/log/syslog` and
`/var/log/kern.log` are kept 26 weeks (180 days), so OOM-kill records are
kept; the other system logs keep Ubuntu's 4 weeks. Ubuntu's file is
diverted, not overwritten: `dpkg-divert --local --rename --divert
/etc/logrotate.d/rsyslog.disabled --add /etc/logrotate.d/rsyslog`, so a
rsyslog package upgrade writes its copy to `rsyslog.disabled` (which
logrotate skips) and raises no conffile prompt that would hold back
unattended upgrades. The divert target is not `rsyslog.distrib`: logrotate
reads that name and fails with duplicate entries.

Before the first install on a host, compare the host's stock file with
ours and carry over anything the host added:

```bash
diff /etc/logrotate.d/rsyslog deploy/host/logrotate-rsyslog
```

Roll back to Ubuntu's file:

```bash
sudo rm /etc/logrotate.d/rsyslog
sudo dpkg-divert --rename --remove /etc/logrotate.d/rsyslog   # puts rsyslog.disabled back
```

The next `make host-logging` installs ours again; to keep Ubuntu's, remove
that block from `scripts/install-host-logging.sh` in a commit.

Disk budget: `/data` holds Docker's root and these logs; 11 GB free on
2026-12-10. All containers together log about 14 MB/day, so 180 days is
about 2.5 GB uncompressed and a few hundred MB gzipped. Docker's own copies
are capped at 5 x 50 MB per server container (before this change they were
unbounded until a recreate). Nothing caps the shipped files: a long crash
loop grows `/data/logs/digitva` until someone acts, which is the owner's
choice ("need to have all logs"). `/data` free space is in the deploy's
disk report.

Turn the shipping off (containers are unaffected either way):

```bash
sudo systemctl disable --now digitva-logship
```

The next deploy's `make host-logging` enables and starts it again; to keep
it off, remove the `@$(MAKE) --no-print-directory host-logging` line from
`prod-pull` in a commit. Files already in `/data/logs/digitva` stay until
logrotate ages them out.

Testing a change to `deploy/host/`: rsyslogd is not in the app image, so
`tests/test_server_container_logs.py` checks only the structure. Run
`bash deploy/host/tests/rsyslog-harness.sh` (needs Docker): it installs the
real rsyslog in a throwaway `ubuntu:24.04` container, runs rsyslogd with
no capabilities and checks validation, rotation, new and removed
containers, path traversal, the demo switch both ways, split entries, a
clean restart, `kill -9` mid-stream, a 100k-line burst, logrotate with
HUP, and the inode-reuse orphan with and without the state sweep; exit 0
means all PASS. AppArmor and the systemd sandbox are not
enforced inside a container, so after the first install check
`sudo journalctl -k | grep DENIED` and `journalctl -u digitva-logship` on
the host.

## Notes

- `.env` on each host carries `DIGITVA_IMAGE_TAG=<sha>` (written by the
  script; optional `DIGITVA_IMAGE_REGISTRY`, default `ghcr.io/drguptavivek`).
  The repo pins no sha.

- AI questions need a one-time superuser step when the app database user is
  not a superuser (migration `a9e4c7f2b3d6` warns and skips it, so the deploy
  still boots): `psql -v app_user=<app user> -d <app database> -f deploy/sql/ai_reader_setup.sql`.
  Until it runs the feature answers "not configured" (503). See
  [AI Analytics Questions Policy](../policy/ai-analytics-questions.md#database-privileges-digitva-weiq).
- One deploy at a time; nobody runs `docker compose` on the app host with a
  different file set during a deploy (a bare `docker compose up` would start
  the dev override).
- Certificate renewal is its own procedure: [Split Production TLS](split-production-tls.md#renewal).
- Proxy changes (for example `client_max_body_size`) are applied on the proxy
  host with `sudo nginx -t && sudo systemctl reload nginx`, before the app
  deploy that needs them.
- A changed `deploy/ingress-routes.conf` needs `docker restart digitva-digitva_ingress-1`
  on the host: the single-file bind mount keeps the old inode, so the running
  ingress serves the old config until restarted.
- On staging run app commands as `docker exec minerva_app ...`; `docker compose exec`
  there needs the deploy's env files.
- Rebuilding `doris_public_service` costs several GB of build cache; run
  `docker builder prune -f` afterwards.
- Never re-run the ICD-10 CSV or policy import on staging: it re-enables the
  withdrawn R00-R94 codes (migration `1f037b4717e4`).
