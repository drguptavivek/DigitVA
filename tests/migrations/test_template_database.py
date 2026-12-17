"""Template selection and launcher behavior without a live migration run."""

import unittest
from types import SimpleNamespace
from unittest.mock import Mock, call, patch

import pytest

from tests.migrations import template_database as template

_SCRATCH = "minerva_test_pilot_migration"
_TEMPLATE = "minerva_test_tpl_" + "a" * 32


class MigrationTemplateTest(unittest.TestCase):
    def test_only_eligible_revisions_use_the_template(self):
        empty = f'CREATE DATABASE "{_SCRATCH}"'
        clone = f'{empty} TEMPLATE "{_TEMPLATE}"'
        with patch.object(template, "_template_name", None):
            self.assertEqual(template.create_migration_database_sql(_SCRATCH, "6c11b620f48f"), empty)
        with patch.object(template, "_template_name", _TEMPLATE):
            self.assertEqual(template.create_migration_database_sql(_SCRATCH, "62a637f5c38a"), empty)
            self.assertEqual(template.create_migration_database_sql(_SCRATCH, "6c11b620f48f"), clone)
            self.assertEqual(template.create_migration_database_sql(_SCRATCH, "e3b9d1a7c5f2"), clone)
            self.assertEqual(
                template.create_migration_database_sql(_SCRATCH, "6c11b620f48f", before_upgrade=True),
                empty,
            )
            self.assertEqual(
                template.create_migration_database_sql(_SCRATCH, "e3b9d1a7c5f2", before_upgrade=True),
                clone,
            )

    def test_refuses_using_unsafe_names_in_ddl(self):
        for name in (_TEMPLATE, 'minerva_test_"bad', "minerva_test_" + "a" * 51):
            with self.subTest(name=name), self.assertRaises(ValueError):
                template.create_migration_database_sql(name, "6c11b620f48f")

    def test_unsupported_scheduler_cannot_provision_a_template(self):
        for workers, dist in ((2, "each"), (None, "each"), (None, "load")):
            config = SimpleNamespace(
                option=SimpleNamespace(collectonly=False, numprocesses=workers, dist=dist),
            )
            with self.subTest(workers=workers, dist=dist), patch.object(template, "_run_builder") as builder:
                with self.assertRaises(pytest.UsageError):
                    template.pytest_configure(config)
                builder.assert_not_called()

    def test_failed_build_leaves_cleanup_registered(self):
        config = SimpleNamespace(
            option=SimpleNamespace(collectonly=False, numprocesses=2, dist="loadfile"),
            add_cleanup=Mock(),
        )
        failure = RuntimeError("build failed")
        with (
            patch.object(template, "_template_name", None),
            patch.object(template, "_base_url"),
            patch.object(template, "_run_builder", side_effect=[failure, None]) as builder,
        ):
            with self.assertRaisesRegex(RuntimeError, "build failed"):
                template.pytest_configure(config)
            name = builder.call_args.args[1]
            config.add_cleanup.call_args.args[0]()
            self.assertEqual(builder.call_args_list, [call("create", name), call("drop", name)])
