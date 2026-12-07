"""Export and import jobs run on their own worker and queue (digitva-wa14),
so an ODK sync or SmartVA backlog on the main worker never delays them."""
import pathlib

import yaml

from config import JOBS_QUEUE, Config, demo_celery_settings

ROOT = pathlib.Path(__file__).resolve().parent.parent
TASK = "app.tasks.background_job_tasks.run_background_job"


class _ComposeLoader(yaml.SafeLoader):
    """Reads compose's ``!override`` / ``!reset`` tags as plain values."""


def _untagged(loader, _suffix, node):
    if isinstance(node, yaml.MappingNode):
        return loader.construct_mapping(node)
    if isinstance(node, yaml.SequenceNode):
        return loader.construct_sequence(node)
    return loader.construct_scalar(node)


_ComposeLoader.add_multi_constructor("!", _untagged)


def _services(name):
    return yaml.load((ROOT / name).read_text(), Loader=_ComposeLoader)["services"]


def _route(settings, task=TASK):
    from celery import Celery

    app = Celery("route-check")
    app.config_from_object(settings)
    return app.amqp.router.route({}, task)["queue"].name


def test_jobs_route_to_the_jobs_queue_and_other_tasks_stay_on_the_default():
    assert JOBS_QUEUE == "jobs"
    assert _route(Config.CELERY) == "jobs"
    assert _route(Config.CELERY, "app.tasks.sync_tasks.run_odk_sync") == "celery"


def test_the_demo_keeps_its_jobs_on_its_one_queue():
    assert _route(demo_celery_settings(Config.CELERY)) == "demo"


def test_compose_runs_a_jobs_worker_and_the_main_worker_never_takes_jobs():
    services = _services("docker-compose.yml")
    jobs, main = services["minerva_jobs_worker"], services["minerva_celery_worker"]
    assert "-Q jobs " in jobs["command"]
    assert "--concurrency=1" in jobs["command"]
    assert "--max-memory-per-child=300000" in jobs["command"]
    assert jobs["deploy"]["resources"]["limits"]["memory"] == "768m"
    # Same image, environment, secret and waits as the main worker.
    for key in ("build", "environment", "secrets", "depends_on", "volumes", "cpu_shares"):
        assert jobs[key] == main[key], key
    # No -Q: the main worker consumes the default queue only.
    assert " -Q " not in main["command"]
    assert "minerva_jobs_worker" not in _services("docker-compose.demo.yml")


def test_production_overlays_and_deploy_cover_the_jobs_worker():
    external = _services("docker-compose.external-db.yml")["minerva_jobs_worker"]
    assert "DATABASE_URL" in external["environment"]
    assert "minerva_jobs_worker" in _services("docker-compose.images.yml")


def test_deploy_removes_the_jobs_worker_by_name_before_dropping_the_venv():
    """A rollback checks out a compose file without the jobs worker: compose
    cannot name it, so the container goes by name, before the volume rm it
    would otherwise block."""
    lines = (ROOT / "scripts/deploy-server.sh").read_text().splitlines()
    removal = lines.index("docker rm -f minerva_jobs_worker >/dev/null 2>&1 || true")
    volume_rm = next(i for i, line in enumerate(lines) if line.startswith("docker volume rm"))
    compose_rm = next(i for i, line in enumerate(lines) if line.startswith("$DC rm -sf"))
    assert compose_rm < removal < volume_rm
    assert "minerva_jobs_worker" not in lines[compose_rm]
    assert _services("docker-compose.yml")["minerva_jobs_worker"]["container_name"] == "minerva_jobs_worker"
