"""Server container logs: json-file, tagged per service, tailed by the host's
rsyslog into /data/logs/digitva for 180 days (digitva-uxpuj,
docs/policy/server-log-retention.md).

rsyslogd is not in the app image, so the rsyslog config is checked by
`rsyslogd -N1` and an end-to-end run in an ubuntu:24.04 container (runbook,
docs/current-state/split-production-deploy.md#container-logs), not here.
"""
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent


class _ComposeLoader(yaml.SafeLoader):
    """Reads compose's ``!override`` / ``!reset`` tags as plain values."""


def _untagged(loader, _suffix, node):
    if isinstance(node, yaml.MappingNode):
        return loader.construct_mapping(node)
    if isinstance(node, yaml.SequenceNode):
        return loader.construct_sequence(node)
    return loader.construct_scalar(node)


_ComposeLoader.add_multi_constructor("!", _untagged)


def _compose(name):
    return yaml.load((ROOT / name).read_text(), Loader=_ComposeLoader)


def test_every_server_service_logs_json_file_tagged_with_its_service():
    base = set(_compose("docker-compose.yml")["services"])
    images = _compose("docker-compose.images.yml")
    expected = images["x-server-logging"]
    assert expected["driver"] == "json-file"
    assert expected["options"]["tag"] == '{{index .ContainerLabels "com.docker.compose.service"}}'
    assert expected["options"]["max-size"] == "50m"
    assert "minerva_app_service" in base
    assert set(images["services"]) == base
    for name, service in images["services"].items():
        assert service["logging"] == expected, name


def test_dev_compose_files_set_no_logging():
    """Dev keeps Docker's defaults: only the server overlay sets logging."""
    for name in ("docker-compose.yml", "docker-compose.override.yml"):
        services = _compose(name)["services"]
        assert services
        for service, spec in services.items():
            assert "logging" not in (spec or {}), f"{name}: {service}"


def test_rsyslog_names_files_only_from_a_plain_service_tag():
    conf = (ROOT / "deploy/host/rsyslog-digitva.conf").read_text()
    assert 'file="/data/docker/containers/*/*-json.log"' in conf
    assert 'string="/data/logs/digitva/%$.svc%.log"' in conf
    assert "set $.svc = $!attrs!tag;" in conf
    # No "." or "/" can reach the file name.
    assert "re_match($.svc, '^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$')" in conf
    assert 'set $.svc = "other";' in conf


def test_rsyslog_buffers_nothing_and_saves_its_offset_after_every_line():
    """A crash may repeat lines but never skip one (owner: "need all logs")."""
    conf = (ROOT / "deploy/host/rsyslog-digitva.conf").read_text()
    assert 'main_queue(queue.type="Direct")' in conf
    assert 'persistStateAfterSubmission="on"' in conf
    assert "queue.type=" not in conf.replace('main_queue(queue.type="Direct")', "")


def test_demo_switch_keeps_untagged_lines_in_demo_log():
    """Owner 2026-12-10: the public demo's lines, visitor IPs included, are
    kept 180 days. One marked line; flipping it to `stop` drops them."""
    conf = (ROOT / "deploy/host/rsyslog-digitva.conf").read_text()
    switch = [line.strip() for line in conf.splitlines() if line.rstrip().endswith("# DEMO SWITCH") and not line.lstrip().startswith("#")]
    assert switch == ['set $.svc = "demo";  # DEMO SWITCH']


def test_logrotate_keeps_180_days():
    conf = (ROOT / "deploy/host/logrotate-digitva").read_text()
    for directive in ("daily", "maxsize 50M", "maxage 180", "compress",
                      "delaycompress", "create 0640 root adm"):
        assert re.search(rf"^\s*{directive}\s*$", conf, re.M), directive
    # Deleted by age only: the count is above 24 hourly rotations x 180 days.
    rotate = int(re.search(r"^\s*rotate (\d+)\s*$", conf, re.M).group(1))
    assert rotate > 24 * 180
    # Empty files must rotate, or a quiet service's old files never age out.
    assert not re.search(r"^\s*notifempty\s*$", conf, re.M)
    cron = (ROOT / "deploy/host/cron-hourly-digitva-logrotate").read_text()
    assert "logrotate /etc/logrotate.d/digitva" in cron


def test_host_syslog_and_kern_log_kept_180_days():
    conf = (ROOT / "deploy/host/logrotate-rsyslog").read_text()
    first, rest = conf.split("}", 1)
    assert "/var/log/syslog" in first and "/var/log/kern.log" in first
    assert re.search(r"^\s*rotate 26\s*$", first, re.M)
    assert re.search(r"^\s*weekly\s*$", first, re.M)
    assert "/var/log/auth.log" in rest and "rotate 4" in rest


def test_log_shipping_runs_after_the_containers_and_never_fails_the_deploy():
    makefile = (ROOT / "Makefile").read_text()
    recipe = makefile.split("\nprod-pull: ensure-secrets-prod\n", 1)[1].split("\n\n", 1)[0]
    # The re-read time is taken before `up -d`, the install runs only after
    # it succeeded, and its own failure is only a warning.
    since = recipe.index("since=$$(date -u -d '-5 sec' +%Y-%m-%dT%H:%M:%S) && \\")
    up = recipe.index("$(COMPOSE_PROD_IMAGES) up -d --no-build && \\")
    install = recipe.index('{ $(HOST_LOGGING) --reread-since "$$since" || echo "$(HOST_LOGGING_WARNING)" >&2; }')
    assert since < up < install
    assert "HOST_LOGGING = sudo -n bash scripts/install-host-logging.sh" in makefile
    host_logging = makefile.split("\nhost-logging:\n", 1)[1].splitlines()[0]
    assert "$(HOST_LOGGING) ||" in host_logging
    assert "docker-compose.syslog.yml" not in makefile


def test_deploy_rereads_new_containers_after_restarting_the_shipping():
    """Orphaned offsets cannot shift a new container's log: after `up -d`
    the installer stops logship, forgets the new logs' offsets, starts it."""
    installer = (ROOT / "scripts/install-host-logging.sh").read_text()
    block = installer.split('if [ -n "$reread_since" ]; then', 1)[1].split("elif", 1)[0]
    stop = block.index("systemctl stop digitva-logship.service")
    sweep = block.index('"$SWEEP" "$STATE_DIR" "${new_logs[@]}"')
    start = block.index("systemctl start digitva-logship.service")
    assert stop < sweep < start
    sweep_script = (ROOT / "deploy/host/sweep-logship-state.sh").read_text()
    assert '[ -n "${forget[$path]:-}" ]' in sweep_script


def test_deploy_prune_keeps_every_tag_but_this_and_the_previous_one():
    """The prune as it was before digitva-uxpuj: only the app image's own
    tags, so another stack's images (the demo's rollback image) stay."""
    script = (ROOT / "scripts/deploy-server.sh").read_text()
    prune = '''docker images "$IMAGE" --format '{{.Tag}}' | while read -r t; do
  [ "$t" = "$TAG" ] || [ "$t" = "$PREV_TAG" ] || docker rmi "$IMAGE:$t" || true
done
docker image prune -f >/dev/null
'''
    assert prune in script
    assert "prune -a" not in script


def test_gunicorn_logs_to_stdout_and_stderr():
    """Access and error logs reach docker logs, so the shipping keeps them."""
    for name in ("boot.sh", "boot-public-doris.sh"):
        script = (ROOT / name).read_text()
        assert "exec gunicorn" in script, name
        assert "--access-logfile -" in script, name
        assert "--error-logfile -" in script, name
    conf = (ROOT / "gunicorn_app.conf.py").read_text()
    assert not re.search(r"^(accesslog|errorlog)\s*=", conf, re.M)


def test_no_server_service_logs_to_a_file_inside_its_container():
    """A file inside the container is lost on recreate and never shipped."""
    commands = []
    for name in ("docker-compose.yml", "docker-compose.external-db.yml", "docker-compose.images.yml"):
        for service in (_compose(name).get("services") or {}).values():
            command = (service or {}).get("command")
            if command:
                commands.append(command if isinstance(command, str) else " ".join(map(str, command)))
    assert any("celery" in command for command in commands)
    for command in commands:
        for flag in ("--logfile", "--log-file", "-f /", "logging_collector=on", "--access-logfile /"):
            assert flag not in command, command


def test_app_image_flushes_output_and_dumps_crash_tracebacks():
    dockerfile = (ROOT / "Dockerfile").read_text()
    assert re.search(r"^ENV .*\bPYTHONUNBUFFERED=1\b", dockerfile, re.M)
    assert re.search(r"^ENV .*\bPYTHONFAULTHANDLER=1\b", dockerfile, re.M)


def test_orphan_offsets_are_swept_before_rsyslogd_starts():
    unit = (ROOT / "deploy/host/digitva-logship.service").read_text()
    assert "ExecStartPre=-/usr/local/lib/digitva-logship/sweep-state.sh" in unit
    assert unit.index("ExecStartPre=") < unit.index("ExecStart=/usr/sbin/rsyslogd")
    installer = (ROOT / "scripts/install-host-logging.sh").read_text()
    assert '"$SRC/sweep-logship-state.sh" "$SWEEP"' in installer


def test_ubuntu_rsyslog_logrotate_is_diverted_not_overwritten():
    """A *.distrib divert target would be read by logrotate (duplicate
    entries); *.disabled is skipped."""
    installer = (ROOT / "scripts/install-host-logging.sh").read_text()
    assert "RSYSLOG_DISTRIB=/etc/logrotate.d/rsyslog.disabled" in installer
    assert 'dpkg-divert --local --rename --divert "$RSYSLOG_DISTRIB" --add /etc/logrotate.d/rsyslog' in installer
    assert installer.index("dpkg-divert --local") < installer.index(
        'install -o root -g root -m 0644 "$SRC/logrotate-rsyslog" /etc/logrotate.d/rsyslog')
