import hashlib
import base64
import os
import sys
import types
import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

os.environ["SOURCE_BUCKET"] = "unit-test-source"
os.environ["DESTINATION_BUCKET"] = "unit-test-destination"
os.environ.pop("LEGACY_V2_PREFIX", None)
sys.modules["boto3"] = types.SimpleNamespace(client=lambda _service: None)
import lambda_function as backup


class ClientError(Exception):
    def __init__(self, status):
        self.response = {"ResponseMetadata": {"HTTPStatusCode": status}}


class Body:
    def __init__(self, value):
        self.value = value

    def read(self, size=-1):
        return self.value[:size]

    def iter_chunks(self, chunk_size):
        for start in range(0, len(self.value), chunk_size):
            yield self.value[start : start + chunk_size]

    def close(self):
        pass


class FakeS3:
    class exceptions:
        ClientError = ClientError

    def __init__(self, data, now):
        self.now = now
        self.objects = {}
        self.copies = 0
        self.key = f"db/pg_dump_minerva_{(now - timedelta(hours=2)).strftime('%Y%m%dT%H%M%SZ')}.dump"
        digest = hashlib.sha256(data).hexdigest().encode("ascii")
        modified = now - timedelta(hours=2)
        self.put("source", self.key, data, modified)
        self.put("source", self.key + ".sha256", digest, modified)
        self.put("destination", self.key, data, modified, 30)
        self.put("destination", self.key + ".sha256", digest, modified, 30)

    def put(self, bucket, key, body, modified, retention_days=None):
        digest = hashlib.sha256(body).digest()
        self.objects[bucket, key] = {
            "Body": body,
            "LastModified": modified,
            "ContentLength": len(body),
            "Size": len(body),
            "VersionId": "version",
            "Metadata": {},
            "ChecksumSHA256": base64.b64encode(digest).decode("ascii"),
            "Retention": {
                "Mode": "COMPLIANCE",
                "RetainUntilDate": modified + timedelta(days=retention_days),
            }
            if retention_days else None,
        }

    def list_objects_v2(self, Bucket, Prefix, **_kwargs):
        return {
            "Contents": [
                {"Key": key, "Size": value["Size"], "LastModified": value["LastModified"]}
                for (bucket, key), value in self.objects.items()
                if bucket == Bucket and key.startswith(Prefix)
            ]
        }

    def head_object(self, Bucket, Key, **_kwargs):
        value = self.objects.get((Bucket, Key))
        if not value:
            raise ClientError(404)
        return {
            key: value[key]
            for key in ("ContentLength", "VersionId", "LastModified", "Metadata", "ChecksumSHA256")
        }

    def get_object(self, Bucket, Key):
        value = self.objects.get((Bucket, Key))
        if not value:
            raise ClientError(404)
        return {"Body": Body(value["Body"])}

    def get_object_retention(self, Bucket, Key, **_kwargs):
        value = self.objects.get((Bucket, Key))
        if not value or not value["Retention"]:
            raise ClientError(404)
        return {"Retention": value["Retention"]}

    def copy_object(
        self,
        Bucket,
        Key,
        CopySource,
        ObjectLockRetainUntilDate,
        Metadata,
        **_kwargs,
    ):
        self.asserted_version = CopySource.get("VersionId")
        source = self.objects[CopySource["Bucket"], CopySource["Key"]]
        self.put(
            Bucket,
            Key,
            source["Body"],
            self.now,
            (ObjectLockRetainUntilDate - self.now).days,
        )
        self.objects[Bucket, Key]["Metadata"] = Metadata
        self.copies += 1
        return {"CopyObjectResult": {"ChecksumSHA256": self.objects[Bucket, Key]["ChecksumSHA256"]}}

    def put_object(self, Bucket, Key, Body, Metadata, ObjectLockRetainUntilDate, **_kwargs):
        if getattr(self, "fail_sidecar_once", False):
            self.fail_sidecar_once = False
            raise RuntimeError("Injected partial-copy failure")
        self.put(Bucket, Key, Body, self.now, (ObjectLockRetainUntilDate - self.now).days)
        self.objects[Bucket, Key]["Metadata"] = Metadata
        return {"ChecksumSHA256": self.objects[Bucket, Key]["ChecksumSHA256"]}

class BackupLambdaTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 3, 14, 15, tzinfo=timezone.utc)
        self.fake = FakeS3(b"verified test dump", self.now)

    def invoke(self):
        with (
            patch.object(backup, "s3", self.fake),
            patch.object(backup, "BACKUP_PREFIXES", {"staging": "db/"}),
            patch.object(backup, "SOURCE_BUCKET", "source"),
            patch.object(backup, "DESTINATION_BUCKET", "destination"),
            patch.object(backup, "_utcnow", return_value=self.now),
        ):
            return backup.lambda_handler({}, None)

    def test_monthly_key_is_stable_on_a_later_run(self):
        first = self.invoke()
        self.assertEqual(first, {"staging": {"verified": True, "monthly_pinned": True}})
        self.assertEqual(self.fake.copies, 1)
        month = self.now.strftime("%Y-%m")
        monthly_key = f"monthly/staging/{month}/database.dump"
        self.assertEqual(
            self.fake.objects["destination", monthly_key]["Metadata"]["sha256"],
            hashlib.sha256(b"verified test dump").hexdigest(),
        )
        retain_until = self.fake.objects["destination", monthly_key]["Retention"]["RetainUntilDate"]
        self.now += timedelta(days=2)
        self.fake.now = self.now
        next_key = f"db/pg_dump_minerva_{(self.now - timedelta(hours=2)).strftime('%Y%m%dT%H%M%SZ')}.dump"
        next_data = b"new daily backup"
        next_checksum = hashlib.sha256(next_data).hexdigest().encode("ascii")
        next_modified = self.now - timedelta(hours=2)
        self.fake.put("source", next_key, next_data, next_modified)
        self.fake.put("source", next_key + ".sha256", next_checksum, next_modified)
        self.fake.put("destination", next_key, next_data, next_modified, 30)
        self.fake.put("destination", next_key + ".sha256", next_checksum, next_modified, 30)
        second = self.invoke()
        self.assertEqual(second["staging"]["monthly_pinned"], True)
        self.assertEqual(self.fake.copies, 1)
        self.assertEqual(self.fake.asserted_version, "version")
        self.assertEqual(
            self.fake.objects["destination", monthly_key]["Retention"]["RetainUntilDate"],
            retain_until,
        )

    def test_partial_monthly_retry_uses_original_hash(self):
        self.fake.fail_sidecar_once = True
        with self.assertRaisesRegex(RuntimeError, "Injected partial-copy failure"):
            self.invoke()

        original_hash = hashlib.sha256(b"verified test dump").hexdigest()
        original_key = self.fake.key
        newer_key = f"db/pg_dump_minerva_{(self.now - timedelta(hours=1)).strftime('%Y%m%dT%H%M%SZ')}.dump"
        newer_data = b"a later daily dump"
        newer_hash = hashlib.sha256(newer_data).hexdigest().encode("ascii")
        modified = self.now - timedelta(hours=1)
        self.fake.put("source", newer_key, newer_data, modified)
        self.fake.put("source", newer_key + ".sha256", newer_hash, modified)
        self.fake.put("destination", newer_key, newer_data, modified, 30)
        self.fake.put("destination", newer_key + ".sha256", newer_hash, modified, 30)
        self.now += timedelta(hours=1)
        self.fake.now = self.now

        self.invoke()
        monthly_key = f"monthly/staging/{self.now.strftime('%Y-%m')}/database.dump"
        monthly_sidecar = monthly_key + ".sha256"
        self.assertEqual(self.fake.objects["destination", monthly_key]["Metadata"]["sha256"], original_hash)
        self.assertEqual(self.fake.objects["destination", monthly_key]["Metadata"]["source-key"], original_key)
        self.assertEqual(self.fake.objects["destination", monthly_sidecar]["Body"].decode(), original_hash)
        self.assertEqual(self.fake.objects["destination", monthly_sidecar]["Metadata"]["sha256"], original_hash)
        self.assertEqual(self.fake.objects["destination", monthly_sidecar]["Metadata"]["source-key"], original_key)

    def test_checksum_mismatch_fails_the_check(self):
        self.fake.objects["destination", self.fake.key]["Body"] = b"changed dump"
        with self.assertRaisesRegex(ValueError, "checksum mismatch"):
            self.invoke()

    def test_stale_dump_fails_the_check(self):
        old_key = f"db/pg_dump_minerva_{(self.now - timedelta(hours=26)).strftime('%Y%m%dT%H%M%SZ')}.dump"
        for bucket in ("source", "destination"):
            self.fake.objects[bucket, old_key] = self.fake.objects.pop((bucket, self.fake.key))
            self.fake.objects[bucket, old_key + ".sha256"] = self.fake.objects.pop(
                (bucket, self.fake.key + ".sha256")
            )
        self.fake.key = old_key
        with self.assertRaisesRegex(ValueError, "25 hours old"):
            self.invoke()

    def test_missing_compliance_retention_fails_the_check(self):
        self.fake.objects["destination", self.fake.key][
            "Retention"
        ]["Mode"] = "GOVERNANCE"
        with self.assertRaisesRegex(ValueError, "Compliance retention"):
            self.invoke()


if __name__ == "__main__":
    unittest.main()
