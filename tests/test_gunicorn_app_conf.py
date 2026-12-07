"""gunicorn_app.conf.py: worker recycling, and no XLSForm parse at startup."""

import importlib.util
from pathlib import Path

from app.services import instrument_translation_service as svc

ROOT = Path(__file__).resolve().parents[1]


def _load_conf():
    spec = importlib.util.spec_from_file_location("gunicorn_conf", ROOT / "gunicorn_app.conf.py")
    conf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(conf)
    return conf


def test_on_starting_does_not_parse_the_reference_form():
    # Only the admin translation pages need it; parsing it in the master
    # pulled pandas into every process (+67 MB per gunicorn stack).
    conf = _load_conf()
    svc._reference_items_cached.cache_clear()
    svc._reference_notes_cached.cache_clear()
    conf.on_starting(server=None)
    assert svc._reference_items_cached.cache_info().currsize == 0
    assert svc._reference_notes_cached.cache_info().currsize == 0


class FakeWorker:
    pid = 1234

    def __init__(self, conf):
        self.alive = True
        conf.post_worker_init(self)


def _worker(conf, monkeypatch, memory_mb):
    monkeypatch.setattr(conf.threading, "Thread", lambda **kwargs: type("T", (), {"start": lambda self: None})())
    monkeypatch.setattr(conf, "_memory_mb", lambda: memory_mb)
    return FakeWorker(conf)


def test_backstop_request_limit_has_jitter():
    conf = _load_conf()
    assert conf.max_requests >= 10000
    assert conf.max_requests_jitter > 0
    assert conf.SOFT_LIMIT_MB < conf.HARD_LIMIT_MB


def test_over_hard_limit_recycles_after_the_request(monkeypatch):
    conf = _load_conf()
    worker = _worker(conf, monkeypatch, conf.HARD_LIMIT_MB + 1)
    conf.pre_request(worker, None)
    assert worker.alive
    conf.post_request(worker, None, {}, None)
    assert not worker.alive


def test_between_limits_a_busy_worker_keeps_serving(monkeypatch):
    conf = _load_conf()
    worker = _worker(conf, monkeypatch, conf.SOFT_LIMIT_MB + 1)
    conf.pre_request(worker, None)
    conf.post_request(worker, None, {}, None)
    assert worker.alive
    # Just served a request: not idle yet.
    assert not conf._idle_check(worker)
    assert worker.alive


def test_between_limits_an_idle_worker_recycles(monkeypatch):
    conf = _load_conf()
    worker = _worker(conf, monkeypatch, conf.SOFT_LIMIT_MB + 1)
    worker._started -= conf.MIN_WORKER_AGE_SECONDS
    worker._last_request -= conf.IDLE_SECONDS
    assert conf._idle_check(worker)
    assert not worker.alive


def test_a_young_worker_is_not_idle_recycled(monkeypatch):
    # A worker that starts above the soft limit must not restart every quiet 30 s.
    conf = _load_conf()
    worker = _worker(conf, monkeypatch, conf.SOFT_LIMIT_MB + 1)
    worker._last_request -= conf.IDLE_SECONDS
    assert not conf._idle_check(worker)
    assert worker.alive


def test_a_long_request_in_flight_is_not_idle(monkeypatch):
    # An export running past IDLE_SECONDS with no other traffic must not be cut off.
    conf = _load_conf()
    worker = _worker(conf, monkeypatch, conf.SOFT_LIMIT_MB + 1)
    conf.pre_request(worker, None)
    worker._started -= conf.MIN_WORKER_AGE_SECONDS
    worker._last_request -= conf.IDLE_SECONDS * 10
    assert not conf._idle_check(worker)
    assert worker.alive


def test_under_soft_limit_an_idle_worker_stays(monkeypatch):
    conf = _load_conf()
    worker = _worker(conf, monkeypatch, conf.SOFT_LIMIT_MB)
    worker._started -= conf.MIN_WORKER_AGE_SECONDS
    worker._last_request -= conf.IDLE_SECONDS
    assert not conf._idle_check(worker)
    assert worker.alive


def test_memory_reading_is_positive_on_linux():
    assert _load_conf()._memory_mb() > 0


def test_conf_is_scoped_to_the_main_app():
    # The public DORIS service shares the image and working directory; an
    # auto-loaded gunicorn.conf.py would apply there too (192 MB box).
    assert (ROOT / "gunicorn_app.conf.py").is_file()
    assert not (ROOT / "gunicorn.conf.py").exists()
    assert "-c gunicorn_app.conf.py" in (ROOT / "boot.sh").read_text()
    assert "gunicorn_app.conf.py" not in (ROOT / "boot-public-doris.sh").read_text()
