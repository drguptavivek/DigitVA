#!/usr/bin/env bash
# End-to-end test of the host log shipping (deploy/host/rsyslog-digitva.conf,
# logrotate-digitva) in a throwaway ubuntu:24.04 container, with the real
# rsyslog package. rsyslogd is not in the app image, so pytest cannot run
# this (docs/current-state/split-production-deploy.md#container-logs).
#
#   bash deploy/host/tests/rsyslog-harness.sh      # from the checkout; needs docker
#
# Fakes Docker's json-file layout under /data/docker/containers, runs
# rsyslogd as root with every capability dropped (as
# digitva-logship.service's CapabilityBoundingSet= does) and checks: config
# validation, rotation, new and removed containers, path traversal, the demo
# switch both ways, split entries, restart without repeats, kill -9 without
# gaps, a 100k-line burst, logrotate with HUP, and inode reuse with the
# start-up state sweep (sweep-logship-state.sh). Exit 0 = all PASS.
# Not covered: AppArmor and the systemd sandbox (not enforceable here).
set -uo pipefail

if [ "${HARNESS_IN_CONTAINER:-}" != 1 ]; then
  here="$(cd "$(dirname "$0")/.." && pwd)"
  exec docker run --rm -e HARNESS_IN_CONTAINER=1 -v "$here":/host:ro ubuntu:24.04 \
    bash /host/tests/rsyslog-harness.sh
fi

if ! { apt-get update -qq >/dev/null && apt-get install -y -qq rsyslog logrotate >/dev/null 2>&1; }; then
  echo "apt-get failed"; exit 1
fi

C=/data/docker/containers
D=/data/logs/digitva
CONF=/etc/rsyslog.d/digitva/rsyslog.conf
fails=0
checks=0
check() { # check NAME EXPECTED ACTUAL
  checks=$((checks + 1))
  if [ "$2" = "$3" ]; then echo "PASS $1 ($3)"; else echo "FAIL $1: expected $2, got $3"; fails=$((fails + 1)); fi
}

install -d -m 0710 /data/docker "$C"
install -d -o root -g adm -m 2750 "$D"
install -d -o root -g root -m 0700 /var/lib/digitva-logship
install -D -m 0644 /host/rsyslog-digitva.conf "$CONF"
install -m 0644 /host/logrotate-digitva /etc/logrotate.d/digitva

rsyslogd -N1 -f "$CONF" >/dev/null 2>&1; check "rsyslogd -N1" 0 $?

PID=
start() { # rsyslogd as root without any capability
  setpriv --inh-caps -all --bounding-set -all \
    rsyslogd -n -iNONE -f "${1:-$CONF}" 2>>/tmp/rsyslogd.err &
  PID=$!
  sleep 1
}
stop() { kill "$PID"; wait "$PID" 2>/dev/null; }
mkc() { install -d -m 0710 "$C/$1"; : >"$C/$1/$1-json.log"; chmod 0640 "$C/$1/$1-json.log"; }
line() { # line FILE TAG MESSAGE
  printf '{"log":"%s\\n","stream":"stdout","attrs":{"tag":"%s"},"time":"2026-12-10T00:00:00Z"}\n' "$3" "$2" >>"$1"
}
settle() { # wait until FILE has N lines matching PATTERN, at most 60 s
  local i
  for i in $(seq 120); do
    [ "$(grep -c "$2" "$1" 2>/dev/null || echo 0)" -ge "$3" ] && return 0
    sleep 0.5
  done
}
count() { grep -c "$2" "$1" 2>/dev/null || echo 0; }

# --- container present before the first start
mkc aaa; A=$C/aaa/aaa-json.log
for i in 1 2 3; do line $A minerva_app_service "before-start $i"; done
start
check "no capabilities" 0000000000000000 "$(awk '/CapEff/{print $2}' /proc/$PID/status)"
settle $D/minerva_app_service.log before-start 3
check "first start reads existing lines" 3 "$(count $D/minerva_app_service.log before-start)"

# --- 3000 lines, Docker-style rotation (rename, shift, new file) every 500
for i in $(seq 3000); do
  line $A minerva_app_service "rot $i"
  if [ $((i % 500)) = 0 ]; then
    for k in 4 3 2 1; do [ -e $A.$k ] && mv $A.$k $A.$((k + 1)); done
    mv $A $A.1; : >$A; chmod 0640 $A
  fi
done
settle $D/minerva_app_service.log ' rot ' 3000
check "rotation: unique lines" 3000 "$(grep -o ' rot [0-9]*$' $D/minerva_app_service.log | sort -u | wc -l)"

# --- new container: odd tags, non-JSON, split entry, control characters
mkc bbb; B=$C/bbb/bbb-json.log
line $B minerva_celery_worker "worker line"
line $B "../../etc/evil" "traversal 1"
line $B "a/b" "traversal 2"
line $B "" "untagged demo line"
printf '{"log":"no attrs\\n","stream":"stdout","time":"t"}\n' >>$B
echo 'this is not json' >>$B
printf '{"log":"split part one","stream":"stdout","attrs":{"tag":"minerva_celery_worker"},"time":"t"}\n' >>$B
printf '{"log":"ansi \\u001b[31mred\\u001b[0m\\n","stream":"stdout","attrs":{"tag":"minerva_celery_worker"},"time":"t"}\n' >>$B
settle $D/minerva_celery_worker.log ansi 1
settle $D/other.log 'not json' 1
check "new container picked up" 1 "$(count $D/minerva_celery_worker.log 'worker line')"
check "traversal tags go to other.log" 2 "$(count $D/other.log traversal)"
check "other.log names the source file" 3 "$(count $D/other.log "$C/bbb/bbb-json.log")"
check "no file escapes $D" "" "$(find / -xdev -newer "$CONF" -name '*evil*' 2>/dev/null)"
settle $D/demo.log 'no attrs' 1
check "demo switch default keeps untagged in demo.log, with source" 2 "$(grep -c "^[^ ]* stdout $C/bbb/bbb-json.log \(untagged demo line\|no attrs\)$" $D/demo.log)"
check "split entry marked" 1 "$(count $D/minerva_celery_worker.log 'split part one \[cont\]$')"
check "control characters escaped" 1 "$(count $D/minerva_celery_worker.log 'ansi #027\[31mred#027\[0m$')"
check "file mode and owner" "640 root:adm" "$(stat -c '%a %U:%G' $D/minerva_celery_worker.log)"

# --- container removed right after writing (more than 512 bytes, see below)
mkc ccc
for i in $(seq 10); do line $C/ccc/ccc-json.log minerva_jobs_worker "removed $i"; done
rm -rf "$C/ccc"
sleep 2
echo "INFO lines from a removed container: $(count $D/minerva_jobs_worker.log removed) of 10 (best effort)"

# --- clean restart: no repeats
stop
line $A minerva_app_service "after-restart"
start
settle $D/minerva_app_service.log after-restart 1
check "state files kept in /var/lib/digitva-logship" yes "$(compgen -G '/var/lib/digitva-logship/imfile-state:*' >/dev/null && echo yes)"
check "restart repeats nothing" 3 "$(count $D/minerva_app_service.log before-start)"
check "restart resumes" 1 "$(count $D/minerva_app_service.log after-restart)"

# --- (a) kill -9 mid-stream: every number present, repeats allowed
N=150000
mkc kkk; K=$C/kkk/kkk-json.log
( for i in $(seq $N); do line $K minerva_celery_beat "seq $i"; done ) &
WRITER=$!
sleep 1
kill -9 "$PID"; wait "$PID" 2>/dev/null
echo "INFO kill -9 after $(count $D/minerva_celery_beat.log ' seq ') of $N lines shipped"
sleep 1
start
wait "$WRITER"
settle $D/minerva_celery_beat.log ' seq ' $N
uniq_seq() { grep -o ' seq [0-9]*$' $D/minerva_celery_beat.log | awk '{print $2}' | sort -un | wc -l; }
got="$(uniq_seq)"
if [ "$got" != "$N" ]; then
  # imfile (inotify) can leave lines that arrived while it was starting
  # unread until the file's next write. Write once more and see whether
  # they were late or lost.
  echo "INFO $((N - got)) lines not shipped 60 s after restart; writing one more line"
  line $K minerva_celery_beat "nudge"
  sleep 3
  got="$(uniq_seq)"
fi
check "kill -9: no gaps (unique of $N)" $N "$got"
if [ "$got" != "$N" ]; then
  grep -o ' seq [0-9]*$' $D/minerva_celery_beat.log | awk '{print $2}' | sort -un >/tmp/got
  seq $N >/tmp/want
  echo "INFO missing: $(comm -23 <(sort /tmp/want) <(sort /tmp/got) | sort -n | head -10 | tr '\n' ' ')"
  echo "INFO repeated: $(grep -o ' seq [0-9]*$' $D/minerva_celery_beat.log | awk '{print $2}' | sort -n | uniq -d | head -10 | tr '\n' ' ')"
  echo "INFO tail of the shipped file:"; tail -3 $D/minerva_celery_beat.log
  echo "INFO first missing number anywhere:"; grep -rn "seq $(comm -23 <(sort /tmp/want) <(sort /tmp/got) | sort -n | head -1)\b" $D $C/kkk | cut -c1-200 | head -5
  echo "INFO head of the shipped file:"; head -3 $D/minerva_celery_beat.log
  echo "INFO state files:"; cat /var/lib/digitva-logship/imfile-state:* 2>/dev/null; echo
  echo "INFO rsyslogd stderr:"; cat /tmp/rsyslogd.err
fi
echo "INFO kill -9: $(( $(count $D/minerva_celery_beat.log ' seq ') - got )) repeated lines"

# --- (b) 100k-line burst, no restart: nothing dropped (no rate limit)
M=100000
mkc mmm
t0=$(date +%s)
awk -v n=$M 'BEGIN { for (i = 1; i <= n; i++) printf "{\"log\":\"burst %d\\n\",\"stream\":\"stdout\",\"attrs\":{\"tag\":\"minerva_redis_service\"},\"time\":\"t\"}\n", i }' \
  >>$C/mmm/mmm-json.log
settle $D/minerva_redis_service.log burst $M
check "100k burst: unique lines" $M "$(grep -o 'burst [0-9]*$' $D/minerva_redis_service.log | sort -u | wc -l)"
echo "INFO 100k burst shipped in $(( $(date +%s) - t0 )) s"

# --- logrotate with HUP
line $A minerva_app_service "pre-rotate"
settle $D/minerva_app_service.log pre-rotate 1
# No systemd here: the postrotate `systemctl kill` fails quietly; HUP by hand.
logrotate -f /etc/logrotate.d/digitva 2>/tmp/logrotate.err; rc=$?
kill -HUP "$PID"; sleep 1
line $A minerva_app_service "post-rotate"
settle $D/minerva_app_service.log post-rotate 1
check "logrotate -f" 0 "$rc"
check "post-rotate line in the new file" 1 "$(count $D/minerva_app_service.log post-rotate)"
check "pre-rotate line in the rotated file" 1 "$(cat $D/minerva_app_service.log-* | grep -c pre-rotate)"
stop

# --- demo switch flipped: untagged lines dropped
sed 's|^    set $.svc = "demo";  # DEMO SWITCH$|    stop  # DEMO SWITCH|' "$CONF" >/etc/rsyslog.d/digitva/demo-off.conf
check "demo switch is one line" 1 "$(diff "$CONF" /etc/rsyslog.d/digitva/demo-off.conf | grep -c '^>')"
mkc ddd
start /etc/rsyslog.d/digitva/demo-off.conf
printf '{"log":"visitor 1\\n","stream":"stdout","time":"t"}\n' >>$C/ddd/ddd-json.log
line $C/ddd/ddd-json.log minerva_app_service "tagged while demo off"
settle $D/minerva_app_service.log 'tagged while demo off' 1
check "demo switch off drops untagged" 0 "$(cat $D/*.log | grep -c visitor)"
stop

# --- inode reuse. rsyslog 8.2312 keys a log under 512 bytes by inode alone
# and keeps its offset file after Docker removes the container (seen: a
# removed 324-byte log, a new log on its inode, the new log's first 4 lines
# skipped). The filesystem decides when an inode is reused, so the orphan is
# reproduced exactly instead: the offset file a removed 300-byte log leaves,
# named after the inode of the new log, which is moved into place (rename
# keeps its inode). Own config and state directory.
S=/dev/shm/containers; SS=/dev/shm/state; STG=/dev/shm/staging
install -d -m 0710 $S $STG; install -d -m 0700 $SS
sed -e "s|/data/docker/containers/|$S/|" -e "s|/var/lib/digitva-logship|$SS|" "$CONF" >/etc/rsyslog.d/digitva/shm.conf
install -m 0755 /host/sweep-logship-state.sh /usr/local/bin/sweep-state.sh
reuse_round() { # reuse_round NAME SWEEP(yes|no|deploy) RUNNING(yes|no): was the new log's first line shipped?
  local new=$S/n$1/n$1-json.log
  [ "$3" = yes ] && start /etc/rsyslog.d/digitva/shm.conf
  : >$STG/n$1-json.log
  printf '{ "filename": "\\/dev\\/shm\\/containers\\/o%s\\/o%s-json.log", "prev_was_nl": 0, "curr_offs": 300, "strt_offs": 300 }' "$1" "$1" \
    >"$SS/imfile-state:$(stat -c %i $STG/n$1-json.log)"
  install -d -m 0710 $S/n$1; mv $STG/n$1-json.log $new
  if [ "$3" = no ]; then
    [ "$2" = yes ] && /usr/local/bin/sweep-state.sh $SS >/dev/null
    start /etc/rsyslog.d/digitva/shm.conf
  fi
  sleep 1
  for i in $(seq 8); do line $new minerva_icd_cache_redis_service "reused $1 $i"; done
  sleep 2; stop
  if [ "$2" = deploy ]; then
    # What `make prod-pull` does after `up -d` (install-host-logging.sh
    # --reread-since): stop, forget the new containers' offsets, start.
    /usr/local/bin/sweep-state.sh $SS "$new" >/dev/null
    start /etc/rsyslog.d/digitva/shm.conf; sleep 2; stop
  fi
  [ "$(count $D/minerva_icd_cache_redis_service.log "reused $1 1$")" -ge 1 ] && echo yes || echo no
}
check "orphan offset, rsyslog alone: new log's first line skipped (reproduces the gap)" no "$(reuse_round a no no)"
check "orphan offset, sweep at start: new log's first line shipped" yes "$(reuse_round b yes no)"
check "orphan offset while running: still skipped before the deploy step" no "$(reuse_round c no yes)"
check "orphan offset while running, then the deploy's re-read: first line shipped" yes "$(reuse_round d deploy yes)"
check "deploy re-read: all 8 lines present (repeats allowed)" 8 \
  "$(grep -o 'reused d [0-9]*$' $D/minerva_icd_cache_redis_service.log | sort -u | wc -l)"

# The sweep keeps the state of a live file and drops one whose path is gone.
install -d -m 0710 $S/live; : >$S/live/live-json.log
live_ino="$(stat -c %i $S/live/live-json.log)"
live_json="${S//\//\\/}\\/live\\/live-json.log"   # imfile writes "/" as "\/"
printf '{ "filename": "%s", "curr_offs": 0 }' "$live_json" >"$SS/imfile-state:$live_ino:abc"
printf '{ "filename": "\\/gone\\/x-json.log", "curr_offs": 9 }' >"$SS/imfile-state:12345"
printf '{ "filename": "%s", "curr_offs": 9 }' "$live_json" >"$SS/imfile-state:99999999"
/usr/local/bin/sweep-state.sh $SS >/dev/null
check "sweep keeps a live file's state" yes "$([ -e "$SS/imfile-state:$live_ino:abc" ] && echo yes)"
check "sweep drops state of a gone path" no "$([ -e "$SS/imfile-state:12345" ] && echo yes || echo no)"
check "sweep drops state of a reused path with another inode" no "$([ -e "$SS/imfile-state:99999999" ] && echo yes || echo no)"

# A kill -9 can land mid-write of the per-line state file; imfile then
# re-reads that file from its start (repeats, no gap). Reported, not failed.
grep 'error reading state file' /tmp/rsyslogd.err | sed 's/^/INFO torn state after kill -9: /'
check "rsyslogd reported no other errors or warnings" "" "$(grep -v 'error reading state file' /tmp/rsyslogd.err)"
if [ "$fails" = 0 ]; then echo "ALL PASS ($checks checks)"; else echo "$fails of $checks FAILED"; fi
exit "$fails"
