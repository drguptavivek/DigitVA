import base64
import hashlib
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("uploader", Path(__file__).with_name("digitva-upload-v2-backup.py"))
uploader = importlib.util.module_from_spec(spec)
with patch.dict(
    os.environ,
    {
        "SOURCE_BUCKET": "unit-test-source",
        "LEGACY_BACKUP_DIR": "/tmp/digitva-unit-test-backups",
    },
):
    spec.loader.exec_module(uploader)


class S3:
    def __init__(self):
        self.calls = []
        self.fail_sidecar = False

    def put_object(self, **object):
        key = object["Key"]
        self.calls.append(key)
        data = object["Body"]
        if hasattr(data, "read"):
            data = data.read()
            assert len(data) == object["ContentLength"]
        digest = base64.b64encode(hashlib.sha256(data).digest()).decode()
        assert digest == object["ChecksumSHA256"], key
        if key.endswith(".sha256"):
            assert data == hashlib.sha256(b"test dump bytes").hexdigest().encode()
            if self.fail_sidecar:
                raise RuntimeError("simulated failed sidecar")


class UploadBackup(unittest.TestCase):
    now = 2_000_000_000
    name = "minerva_20261202T120001Z.dump"

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.source = Path(temp.name) / "source"
        self.source.mkdir()
        self.state = Path(temp.name) / "state"
        self.state.mkdir()
        self.s3 = S3()

    def add_dump(self, name, age=180):
        path = self.source / name
        path.write_bytes(b"test dump bytes")
        os.utime(path, (self.now - age, self.now - age))

    def upload(self):
        files = uploader.select_dumps(self.source, self.now, backfill=False)
        return uploader.upload_dump(self.s3, self.source, self.state, files[0], self.now, uploader.MAX_AGE)

    def test_retries_only_missing_sidecar_then_skips_completed_copy(self):
        self.add_dump(self.name)
        self.s3.fail_sidecar = True
        with self.assertRaisesRegex(RuntimeError, "failed sidecar"):
            self.upload()
        self.s3.fail_sidecar = False
        self.assertTrue(self.upload())
        self.assertFalse(self.upload())
        key = uploader.PREFIX + self.name
        self.assertEqual(self.s3.calls, [key, key + ".sha256", key + ".sha256"])

    def test_unstable_newest_or_stale_dump_cannot_upload(self):
        self.add_dump(self.name, age=5)
        with self.assertRaisesRegex(RuntimeError, "still changing"):
            self.upload()
        self.add_dump(self.name, age=uploader.MAX_AGE + 1)
        with self.assertRaisesRegex(RuntimeError, "missed"):
            self.upload()
        self.assertEqual(self.s3.calls, [])

    def test_backfill_selects_newest_completed_per_day_and_ignores_unsafe_or_old(self):
        self.add_dump(self.name)
        self.add_dump("minerva_20261202T000001Z.dump", age=72000)
        older = "minerva_20261201T120001Z.dump"
        self.add_dump(older, age=176000)
        self.add_dump("minerva_20261101T120001Z.dump", age=uploader.BACKFILL_AGE + 1)
        self.add_dump("minerva_20261203T000001Z.dump", age=5)
        (self.source / "minerva_20261203T120001Z.dump").symlink_to(self.source / self.name)
        self.assertEqual(uploader.select_dumps(self.source, self.now, backfill=True), [self.name, older])


if __name__ == "__main__":
    unittest.main()
