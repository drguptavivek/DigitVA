---
title: Server Container Log Retention
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-10
---

# Server Container Log Retention

Owner decision, 2026-12-10 (bead `digitva-uxpuj`): container logs on the
staging and production app hosts are kept on the host, outside Docker, for
180 days, so they survive deploys. Before this, Docker's default `json-file`
logs were deleted whenever a deploy recreated the app and worker containers.
Owner choice of mechanism, same day: "a simple log shipping with rsyslog",
with the containers left on `json-file`.

## Rules

- **What**: the stdout and stderr of every server container (app, workers,
  beat, public DORIS, ICD API, ingress, both Redis instances, Typesense, and
  the bundled database where one runs). This changes only where existing log
  lines go. No new log content is added, and nothing may be added to these
  streams because they are now retained.
- **How**: containers keep Docker's default `json-file` driver; logging
  never decides whether a container starts. A separate rsyslog on the host
  (`digitva-logship.service`) reads Docker's log files and copies each line
  to `/data/logs/digitva/<compose service>.log`. The lines do not go to
  `/var/log/syslog`. If the shipping stops, the containers carry on and
  Docker's own copy remains until the container is next recreated.
- **Public demo**: lines from containers without a compose service tag (on
  these hosts, the public demo stack) go to `/data/logs/digitva/demo.log`,
  each naming its source container. The demo ingress access log includes
  visitor IP addresses; they are kept 180 days, like every other line, for
  security and abuse investigation (owner decision 2026-12-10). Lines with
  a tag that is not a plain name go to `other.log`.
- **Nothing dropped**: no line is buffered in memory, sampled or
  rate-limited, and there is no size cap. A crash or restart of the
  shipping can repeat lines; it does not skip them.
- **Retention**: 180 days, by age only. Files rotate daily, and within the
  hour once a file passes 50 MB (a crash loop); rotated files are gzipped.
  A rotated file is deleted after 180 days.
- **Known gaps**:
  - lines a container writes in the last moment before it is removed (a
    deploy recreating it) can be missed, if the container's log file is
    deleted before rsyslog has read them;
  - if Docker rotates a container's log file while the shipping is down,
    the unread end of the renamed file is not shipped;
  - when a container is recreated by hand outside a deploy while the
    shipping runs, up to the new log's first 511 bytes can be skipped if
    it reuses the inode of a removed log under 512 bytes (an rsyslog
    8.2312 limitation). Deploys and restarts of the shipping re-read new
    logs from the start, so they have no such gap (runbook).
- **Host system logs**: `/var/log/syslog` and `/var/log/kern.log` (kernel
  OOM-kill records) are kept 180 days; the host's other logs keep Ubuntu's
  4 weeks.
- **Access**: directory `root:adm` mode 2750, files `root:adm` mode 0640.
  This includes `demo.log` and the visitor IP addresses in it.
  Only root and members of `adm` can read them. Logs are read on the
  host over SSM and are not copied off the host, into tickets, or into chat
  beyond the lines needed for a diagnosis.
- **PII minimisation**: the existing logging rules apply unchanged (no
  secrets, tokens or raw sensitive payloads; counts and ids, not content).
  Longer retention raises the cost of a leak, so a log line found carrying
  PII is a bug to fix in the code, and the affected files are deleted on the
  host once it is fixed.
- **Database host**: PostgreSQL runs on its own host and its logs are not
  covered here; the repository does not manage that host's configuration.

The app's own file logs under `logs/` in the checkout keep their separate
210-day rotation ([Runtime And Operations](../current-state/runtime-and-operations.md#logging)).

How to read the logs, rotation, turning the shipping off and the disk budget:
[Split Production Deploy Runbook](../current-state/split-production-deploy.md#container-logs).
