"""Gunicorn settings for the main app only (boot.sh passes -c).

Not named gunicorn.conf.py on purpose: gunicorn would then load it for the
public DORIS service too, which shares this image and working directory
and has a 192 MB memory limit.
"""

import gc
import logging
import threading
import time

log = logging.getLogger("gunicorn.error")

# Workers are recycled on memory, not on a request count: they grow slowly
# (~190 MB fresh to ~450 MB over 4 days and ~30,000 requests on staging),
# while a count limit of 1000 would restart them every few minutes at a
# training-day peak (870 requests a minute, 2026-12-03). Memory is RAM plus
# swap, so pages the kernel swapped out still count.
#   - above SOFT_LIMIT_MB a worker restarts once it has had no request in
#     flight for IDLE_SECONDS, which in practice lands at night or between
#     sessions;
#   - above HARD_LIMIT_MB it restarts after the request that took it there,
#     whatever the traffic.
# A restart takes ~0.1 s (a fork of the preloaded master) and the other
# worker keeps serving meanwhile.
SOFT_LIMIT_MB = 300
HARD_LIMIT_MB = 450
IDLE_SECONDS = 30
# A fresh worker starts at ~140-190 MB, well under SOFT_LIMIT_MB. If it ever
# started above it, the idle rule would restart it every quiet 30 s; this
# floor caps that at one idle restart per worker per 10 minutes.
MIN_WORKER_AGE_SECONDS = 600
IDLE_CHECK_SECONDS = 10

# Backstop for growth the memory check might miss, about once a day per
# worker at training-day load. The jitter keeps workers from restarting together.
max_requests = 20000
max_requests_jitter = 2000

# A recycling worker stops accepting and waits this long for its in-flight
# requests (exports, imports) before exiting; gunicorn's default is 30 s.
graceful_timeout = 120


def _memory_mb():
    """This process's resident plus swapped memory in MB (0 off Linux)."""
    rss = swap = 0
    try:
        with open("/proc/self/status") as status:
            for line in status:
                if line.startswith("VmRSS:"):
                    rss = int(line.split()[1])
                elif line.startswith("VmSwap:"):
                    swap = int(line.split()[1])
    except OSError:
        return 0
    return (rss + swap) // 1024


def _recycle(worker, reason, memory_mb):
    if worker.alive:
        log.info("Recycling worker %s at %d MB: %s", worker.pid, memory_mb, reason)
        worker.alive = False


def _idle_check(worker):
    """Recycle an idle worker that is over the soft limit; True if it did."""
    with worker._requests_lock:
        now = time.monotonic()
        idle = (
            worker._in_flight == 0
            and now - worker._last_request >= IDLE_SECONDS
            and now - worker._started >= MIN_WORKER_AGE_SECONDS
        )
    if not idle:
        return False
    memory_mb = _memory_mb()
    if memory_mb <= SOFT_LIMIT_MB:
        return False
    _recycle(worker, f"over {SOFT_LIMIT_MB} MB and idle {IDLE_SECONDS} s", memory_mb)
    return True


def _watch_idle(worker):
    while worker.alive:
        time.sleep(IDLE_CHECK_SECONDS)
        if _idle_check(worker):
            return


def post_worker_init(worker):
    worker._requests_lock = threading.Lock()
    worker._in_flight = 0
    worker._started = worker._last_request = time.monotonic()
    threading.Thread(target=_watch_idle, args=(worker,), name="idle-recycle", daemon=True).start()


def pre_request(worker, req):
    with worker._requests_lock:
        worker._in_flight += 1


def post_request(worker, req, environ, resp):
    with worker._requests_lock:
        worker._in_flight -= 1
        worker._last_request = time.monotonic()
    memory_mb = _memory_mb()
    if memory_mb > HARD_LIMIT_MB:
        _recycle(worker, f"over {HARD_LIMIT_MB} MB", memory_mb)


def on_starting(server):
    """Runs in the master after --preload has imported the app, before workers fork.

    Moves everything loaded so far out of the collector's reach, so its scans
    do not write to those pages and force each forked worker to copy them.

    The reference XLSForm is no longer parsed here: only the admin translation
    pages use it, and parsing it pulled pandas into every process (+67 MB per
    gunicorn stack, 2026-12-07). Those pages parse it on first use per worker
    (~1 s, memoised).
    """
    gc.freeze()
