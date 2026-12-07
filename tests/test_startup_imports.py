"""Process startup must not import the heavy data libraries.

pandas, numpy, pyodk and openpyxl cost tens of MB per process. Every web and
Celery process runs ``create_app()`` at startup (gunicorn through ``run``,
Celery through ``make_celery``), so they must be imported only by the code
paths that use them. Runs in a subprocess because this process has
long since imported them.
"""

import json
import os
import subprocess
import sys
from pathlib import Path
from unittest import TestCase

REPO_ROOT = Path(__file__).resolve().parents[1]
HEAVY = ("pandas", "numpy", "pyodk", "openpyxl")

# Each entry point runs in its own process: create_app() cannot run twice.
ENTRY_POINTS = {
    "make_celery": "import make_celery; assert make_celery.flask_app is not None",
    "run": "import run; assert run.app is not None",
}
CODE = """
import json, sys
{entry}
print("APP_CREATED")
print(json.dumps([m for m in {heavy!r} if m in sys.modules]))
"""


class StartupImportTests(TestCase):
    def test_create_app_does_not_import_heavy_libraries(self):
        for name, entry in ENTRY_POINTS.items():
            with self.subTest(entry_point=name):
                done = subprocess.run(
                    [sys.executable, "-c", CODE.format(entry=entry, heavy=HEAVY)],
                    env=os.environ.copy(),
                    cwd=REPO_ROOT,
                    capture_output=True,
                    text=True,
                    timeout=180,
                )
                self.assertEqual(done.returncode, 0, done.stderr)
                lines = done.stdout.strip().splitlines()
                self.assertIn("APP_CREATED", lines, done.stdout + done.stderr)
                self.assertEqual(json.loads(lines[-1]), [])


class TaskModuleImportTests(TestCase):
    """Celery beat imports task modules before the app's routes; each must load alone."""

    def test_each_task_module_imports_first(self):
        modules = sorted(p.stem for p in (REPO_ROOT / "app" / "tasks").glob("*.py") if p.stem != "__init__")
        self.assertIn("ui_string_tasks", modules)
        code = "import importlib, sys\nfor m in sys.argv[1:]:\n    importlib.import_module('app.tasks.' + m)"
        for module in modules:
            with self.subTest(module=module):
                done = subprocess.run(
                    [sys.executable, "-c", code, module],
                    env=os.environ.copy(),
                    cwd=REPO_ROOT,
                    capture_output=True,
                    text=True,
                    timeout=180,
                )
                self.assertEqual(done.returncode, 0, done.stderr)


class BeatEntryPointTests(TestCase):
    """Beat starts from make_beat.py without the Flask app, with the same
    Celery settings, and on a public demo with the demo's queue and prefix."""

    CODE = (
        "import json, sys, make_beat\n"
        "c = make_beat.celery_app.conf\n"
        "print(json.dumps([c.task_default_queue, c.broker_transport_options.get('global_keyprefix'),"
        " c.beat_dburi is not None, 'app' in sys.modules, 'flask' in sys.modules]))\n"
    )

    def _run(self, demo):
        env = {**os.environ, "PUBLIC_DEMO_ENABLED": "true" if demo else "false"}
        done = subprocess.run([sys.executable, "-c", self.CODE], env=env, cwd=REPO_ROOT,
                              capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout.strip().splitlines()[-1])

    def test_main_beat_uses_default_queue_without_the_app(self):
        self.assertEqual(self._run(demo=False), ["celery", None, True, False, False])

    def test_demo_beat_uses_demo_queue_and_prefix(self):
        self.assertEqual(self._run(demo=True), ["demo", "demo:", True, False, False])
