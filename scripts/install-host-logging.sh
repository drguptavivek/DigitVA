#!/usr/bin/env bash
# Install the host side of the server container logs (bead digitva-uxpuj,
# docs/policy/server-log-retention.md): digitva-logship.service, a second
# rsyslogd running as root, tails Docker's json-file logs into
# /data/logs/digitva/<service>.log; logrotate keeps 180 days (hourly
# check). Also keeps the host's syslog and kern.log 180 days.
#
# Run as root from the checkout. `make prod-pull` runs it with `sudo -n`
# AFTER the containers are up and ignores its exit status: containers never
# depend on it. Idempotent. Each config is validated before it replaces the
# installed one; a config that fails is not installed (the previous one
# stays and keeps running), the rest still goes in, and the exit status is 1.
#
#   install-host-logging.sh [--reread-since <UTC YYYY-MM-DDTHH:MM:SS>]
#
# --reread-since (the deploy, with a time just before its `up -d`): restart
# digitva-logship and read every container created since then again from
# byte 0, so none starts at an orphaned offset (sweep-logship-state.sh).
# Containers were removed while it ran, so their last lines were read.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

reread_since=
if [ "${1:-}" = --reread-since ]; then
  reread_since="${2:-}"
  [[ "$reread_since" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}$ ]] \
    || { echo "host-logging: --reread-since needs YYYY-MM-DDTHH:MM:SS (UTC)" >&2; exit 1; }
fi

SRC=deploy/host
LOG_DIR=/data/logs/digitva
DOCKER_ROOT=/data/docker
# Outside rsyslog.conf's /etc/rsyslog.d/*.conf include, inside what Ubuntu's
# AppArmor profile already lets rsyslogd read.
CONF_DIR=/etc/rsyslog.d/digitva
CONF=$CONF_DIR/rsyslog.conf
UNIT=/etc/systemd/system/digitva-logship.service
APPARMOR=/etc/apparmor.d/rsyslog.d/digitva
LOGROTATE=/etc/logrotate.d/digitva
CRON_HOURLY=/etc/cron.hourly/digitva-logrotate
STATE_DIR=/var/lib/digitva-logship
SWEEP=/usr/local/lib/digitva-logship/sweep-state.sh
# Ubuntu's own file moves here (dpkg-divert), so rsyslog upgrades write it
# there instead of raising a conffile prompt. logrotate skips *.disabled.
RSYSLOG_DISTRIB=/etc/logrotate.d/rsyslog.disabled

failed=0
say() { echo "host-logging: $*" >&2; }
fail() { say "FAILED: $*"; failed=1; }

[ "$(id -u)" = 0 ] || { say "run as root"; exit 1; }
for cmd in rsyslogd logrotate systemctl docker dpkg-divert; do
  command -v "$cmd" >/dev/null || { say "$cmd not found"; exit 1; }
done
root_dir="$(docker info -f '{{.DockerRootDir}}' 2>/dev/null)"
[ "$root_dir" = "$DOCKER_ROOT" ] || { say "Docker root is '$root_dir', not $DOCKER_ROOT; deploy/host/ reads $DOCKER_ROOT/containers"; exit 1; }

install -d -o root -g adm -m 2750 "$LOG_DIR"   # setgid: new files get group adm without a chown
install -d -o root -g root -m 0700 "$STATE_DIR"
install -d -o root -g root -m 0755 "$CONF_DIR"

# Each config is checked before it replaces the installed one; a rejected
# one is not installed and the installed one stays as it was.

# logrotate_ok SRC: logrotate -d exits 0 on many config errors, so its
# output is read too. Checked from a copy outside /etc/logrotate.d, which
# logrotate's own runs read whole.
logrotate_ok() {
  local staged out rc
  staged="$(mktemp)" || return 1
  install -m 0644 "$1" "$staged"
  out="$(logrotate -d "$staged" 2>&1)"; rc=$?
  rm -f "$staged"
  [ "$rc" = 0 ] && ! grep -qi 'error' <<<"$out" && return 0
  printf '%s\n' "$out" >&2
  return 1
}
if ! cmp -s "$SRC/logrotate-digitva" "$LOGROTATE"; then
  if logrotate_ok "$SRC/logrotate-digitva"; then
    install -o root -g root -m 0644 "$SRC/logrotate-digitva" "$LOGROTATE"
  else
    fail "logrotate rejects $SRC/logrotate-digitva"
  fi
fi
# syslog and kern.log 180 days (OOM-kill records). Ubuntu's file is diverted,
# not overwritten (idempotent: a second --add leaves the diversion as is).
if ! cmp -s "$SRC/logrotate-rsyslog" /etc/logrotate.d/rsyslog; then
  if ! logrotate_ok "$SRC/logrotate-rsyslog"; then
    fail "logrotate rejects $SRC/logrotate-rsyslog"
  elif dpkg-divert --local --rename --divert "$RSYSLOG_DISTRIB" --add /etc/logrotate.d/rsyslog >/dev/null; then
    install -o root -g root -m 0644 "$SRC/logrotate-rsyslog" /etc/logrotate.d/rsyslog
  else
    fail "dpkg-divert of /etc/logrotate.d/rsyslog failed; Ubuntu's file left in place"
  fi
fi
# Hourly, so a crash loop's file is rotated and gzipped within the hour.
install -o root -g root -m 0755 "$SRC/cron-hourly-digitva-logrotate" "$CRON_HOURLY" \
  || fail "cannot install $CRON_HOURLY"

# AppArmor: Ubuntu's rsyslogd profile allows /var/log only and includes
# /etc/apparmor.d/rsyslog.d/. Reload it when loaded; restore on failure.
apparmor_changed=0
if ! cmp -s "$SRC/apparmor-rsyslog-digitva" "$APPARMOR"; then
  [ -e "$APPARMOR" ] && cp -p "$APPARMOR" "$APPARMOR.prev"
  install -D -o root -g root -m 0644 "$SRC/apparmor-rsyslog-digitva" "$APPARMOR"
  apparmor_changed=1
  if grep -qs '^rsyslogd ' /sys/kernel/security/apparmor/profiles \
      && ! apparmor_parser -r /etc/apparmor.d/usr.sbin.rsyslogd; then
    if [ -e "$APPARMOR.prev" ]; then mv -f "$APPARMOR.prev" "$APPARMOR"; else rm -f "$APPARMOR"; fi
    apparmor_parser -r /etc/apparmor.d/usr.sbin.rsyslogd || true
    apparmor_changed=0
    fail "apparmor_parser rejects $SRC/apparmor-rsyslog-digitva"
  fi
  rm -f "$APPARMOR.prev"
fi

conf_changed=0
if ! cmp -s "$SRC/rsyslog-digitva.conf" "$CONF"; then
  install -o root -g root -m 0644 "$SRC/rsyslog-digitva.conf" "$CONF.new"
  if rsyslogd -N1 -f "$CONF.new" >/dev/null 2>&1; then
    mv -f "$CONF.new" "$CONF"
    conf_changed=1
  else
    rsyslogd -N1 -f "$CONF.new" >&2
    rm -f "$CONF.new"
    fail "rsyslogd -N1 rejects $SRC/rsyslog-digitva.conf"
  fi
fi

# Run as ExecStartPre: drops offsets whose container log is gone.
install -D -o root -g root -m 0755 "$SRC/sweep-logship-state.sh" "$SWEEP" \
  || fail "cannot install $SWEEP"

unit_changed=0
if ! cmp -s "$SRC/digitva-logship.service" "$UNIT"; then
  install -o root -g root -m 0644 "$SRC/digitva-logship.service" "$UNIT"
  systemctl daemon-reload
  unit_changed=1
fi

if [ -e "$CONF" ] && [ -e "$UNIT" ]; then
  systemctl enable --quiet digitva-logship.service || fail "systemctl enable"
  # rsyslogd rereads its config only on restart; imfile resumes each file
  # from its saved offset.
  if [ -n "$reread_since" ]; then
    # Docker's .Created is UTC RFC 3339 with fractions, so a plain string
    # comparison with the prefix-shaped time is chronological.
    mapfile -t new_logs < <(docker ps -aq | xargs -r docker inspect -f '{{.Created}} {{.LogPath}}' \
      | awk -v since="$reread_since" '$1 >= since && $2 != "" {print $2}')
    systemctl stop digitva-logship.service 2>/dev/null || true
    "$SWEEP" "$STATE_DIR" "${new_logs[@]}" >&2
    systemctl start digitva-logship.service || fail "digitva-logship did not start"
    say "read ${#new_logs[@]} container log(s) created since $reread_since again from the start"
  elif [ $((conf_changed + unit_changed + apparmor_changed)) -gt 0 ]; then
    systemctl restart digitva-logship.service || fail "digitva-logship did not restart"
  else
    systemctl start digitva-logship.service || fail "digitva-logship did not start"
  fi
  systemctl is-active --quiet digitva-logship.service || fail "digitva-logship is not running (journalctl -u digitva-logship)"

  # Running is not shipping (an AppArmor denial leaves it up and silent).
  # Called right after `up -d`, so the containers have just written lines.
  fresh() { find "$LOG_DIR" -maxdepth 1 -name '*.log' -mmin -2 | grep -q .; }
  for _ in $(seq 20); do fresh && break; sleep 0.5; done
  fresh || fail "no file in $LOG_DIR written in the last 2 minutes (journalctl -u digitva-logship; journalctl -k | grep DENIED)"
  compgen -G "$STATE_DIR/imfile-state:*" >/dev/null || fail "no imfile state file in $STATE_DIR: a restart would re-read every file"

  pid="$(systemctl show -p MainPID --value digitva-logship.service)"
  if [ -n "$pid" ] && [ "$pid" != 0 ]; then
    say "digitva-logship pid $pid, AppArmor: $(cat "/proc/$pid/attr/current" 2>/dev/null || echo unknown)"
  fi
fi

[ "$failed" = 0 ] && say "ok: $DOCKER_ROOT/containers/*/*-json.log -> $LOG_DIR"
exit "$failed"
