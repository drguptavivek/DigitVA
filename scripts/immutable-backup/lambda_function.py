"""Verify replicated database dumps and pin one monthly recovery copy."""

from __future__ import annotations

import base64
import hashlib
import os
import re
from datetime import datetime, timedelta, timezone
import boto3


SOURCE_BUCKET = os.environ["SOURCE_BUCKET"]
DESTINATION_BUCKET = os.environ["DESTINATION_BUCKET"]
BACKUP_PREFIXES = {
    "staging": "digitvav3/db-backups/minerva/",
    "demo": "demo/db-backups/minerva_demo/",
}
if os.environ.get("LEGACY_V2_PREFIX"):
    BACKUP_PREFIXES["legacy-v2"] = os.environ["LEGACY_V2_PREFIX"]

s3 = boto3.client("s3")
_SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")
_DUMP_TIMESTAMP = re.compile(r"_(\d{8}T\d{6}Z)\.dump$")


def _list_objects(bucket: str, prefix: str) -> list[dict]:
    objects = []
    token = None
    while True:
        request = {"Bucket": bucket, "Prefix": prefix}
        if token:
            request["ContinuationToken"] = token
        page = s3.list_objects_v2(**request)
        objects.extend(page.get("Contents", []))
        token = page.get("NextContinuationToken")
        if not token:
            return objects


def _checksum(bucket: str, key: str) -> str:
    response = s3.get_object(Bucket=bucket, Key=key)
    body = response["Body"]
    try:
        value = body.read(1024).decode("ascii").strip().split()[0]
    except (IndexError, UnicodeDecodeError) as exc:
        raise ValueError("Invalid SHA-256 sidecar") from exc
    finally:
        body.close()
    if not _SHA256.fullmatch(value):
        raise ValueError("Invalid SHA-256 sidecar")
    return value.lower()


def _object_sha256(bucket: str, key: str) -> str:
    response = s3.get_object(Bucket=bucket, Key=key)
    digest = hashlib.sha256()
    body = response["Body"]
    try:
        for chunk in body.iter_chunks(chunk_size=8 * 1024 * 1024):
            digest.update(chunk)
    finally:
        body.close()
    return digest.hexdigest()


def _dump_timestamp(key: str) -> datetime:
    match = _DUMP_TIMESTAMP.search(key)
    if not match:
        raise ValueError("Database dump name lacks a UTC timestamp")
    return datetime.strptime(match.group(1), "%Y%m%dT%H%M%SZ").replace(
        tzinfo=timezone.utc
    )


def _verify_dump(environment: str, key: str, expected_size: int, now: datetime) -> None:
    source = s3.head_object(Bucket=SOURCE_BUCKET, Key=key)
    destination = s3.head_object(Bucket=DESTINATION_BUCKET, Key=key)
    if destination["ContentLength"] != expected_size:
        raise ValueError(f"Replicated dump size mismatch for {environment}")
    sidecar_key = f"{key}.sha256"
    expected_hash = _checksum(SOURCE_BUCKET, sidecar_key)
    if _checksum(DESTINATION_BUCKET, sidecar_key) != expected_hash:
        raise ValueError(f"Replicated checksum mismatch for {environment}")
    if _object_sha256(SOURCE_BUCKET, key) != expected_hash:
        raise ValueError(f"Source dump checksum mismatch for {environment}")
    if _object_sha256(DESTINATION_BUCKET, key) != expected_hash:
        raise ValueError(f"Replicated dump checksum mismatch for {environment}")
    if source.get("ReplicationStatus") == "FAILED":
        raise ValueError(f"Replication failed for {environment}")

    retention_args = {"Bucket": DESTINATION_BUCKET, "Key": key}
    if destination.get("VersionId"):
        retention_args["VersionId"] = destination["VersionId"]
    _check_retention(
        environment,
        retention_args,
        destination["LastModified"],
        30,
        now,
    )

    sidecar = s3.head_object(Bucket=DESTINATION_BUCKET, Key=sidecar_key)
    sidecar_retention_args = {"Bucket": DESTINATION_BUCKET, "Key": sidecar_key}
    if sidecar.get("VersionId"):
        sidecar_retention_args["VersionId"] = sidecar["VersionId"]
    _check_retention(
        environment,
        sidecar_retention_args,
        sidecar["LastModified"],
        30,
        now,
    )


def _latest_fresh_dump(prefix: str, now: datetime) -> dict:
    dumps = [
        item
        for item in _list_objects(SOURCE_BUCKET, prefix)
        if item["Key"].endswith(".dump") and item["Size"] > 0
    ]
    if not dumps:
        raise ValueError("No database dumps found")
    latest = max(dumps, key=lambda item: _dump_timestamp(item["Key"]))
    timestamp = _dump_timestamp(latest["Key"])
    if timestamp > now + timedelta(minutes=5):
        raise ValueError("Latest database dump timestamp is in the future")
    if timestamp < now - timedelta(hours=25):
        raise ValueError("Latest database dump is more than 25 hours old")
    if latest["LastModified"] < now - timedelta(hours=25):
        raise ValueError("Latest database dump upload is more than 25 hours old")
    return latest


def _monthly_dump(prefix: str, month: str, now: datetime) -> dict | None:
    candidates = [
        item
        for item in _list_objects(SOURCE_BUCKET, prefix)
        if item["Key"].endswith(".dump")
        and item["Size"] > 0
        and _dump_timestamp(item["Key"]).strftime("%Y-%m") == month
        and _dump_timestamp(item["Key"]) <= now
    ]
    return max(candidates, key=lambda item: _dump_timestamp(item["Key"])) if candidates else None


def _pin_monthly_copy(environment: str, dump: dict, month: str) -> None:
    folder = f"monthly/{environment}/{month}/"
    destination_key = f"{folder}database.dump"
    monthly_sidecar = f"{destination_key}.sha256"
    listed = {item["Key"] for item in _list_objects(DESTINATION_BUCKET, folder)}
    dump_metadata = (
        s3.head_object(
            Bucket=DESTINATION_BUCKET,
            Key=destination_key,
            ChecksumMode="ENABLED",
        )
        if destination_key in listed
        else None
    )
    sidecar_metadata = (
        s3.head_object(
            Bucket=DESTINATION_BUCKET,
            Key=monthly_sidecar,
            ChecksumMode="ENABLED",
        )
        if monthly_sidecar in listed
        else None
    )

    for key, metadata in (
        (destination_key, dump_metadata),
        (monthly_sidecar, sidecar_metadata),
    ):
        if metadata:
            _check_monthly_retention(environment, key, metadata, _utcnow())

    dump_hash = _metadata_hash(dump_metadata, environment) if dump_metadata else None
    sidecar_hash = (
        _metadata_hash(sidecar_metadata, environment) if sidecar_metadata else None
    )
    if dump_hash and sidecar_hash and dump_hash != sidecar_hash:
        raise ValueError(f"Monthly dump and sidecar differ for {environment}")

    monthly_hash = dump_hash or sidecar_hash
    source_key = (
        _metadata_source_key(dump_metadata, environment, month)
        if dump_metadata
        else _metadata_source_key(sidecar_metadata, environment, month)
        if sidecar_metadata
        else dump["Key"]
    )
    if not monthly_hash:
        monthly_hash = _verify_monthly_source(
            environment,
            source_key,
            dump["Size"],
        )
    elif not dump_metadata:
        replica = s3.head_object(Bucket=DESTINATION_BUCKET, Key=source_key)
        verified_hash = _verify_monthly_source(
            environment,
            source_key,
            replica["ContentLength"],
        )
        if verified_hash != monthly_hash:
            raise ValueError(f"Monthly retry source checksum mismatch for {environment}")

    if dump_metadata and dump_metadata.get("ChecksumSHA256") != _digest_b64(
        _metadata_hash(dump_metadata, environment)
    ):
        raise ValueError(f"Monthly dump checksum differs from metadata for {environment}")
    if sidecar_metadata and sidecar_metadata.get("ChecksumSHA256") != _sha256_b64(
        _metadata_hash(sidecar_metadata, environment).encode("ascii")
    ):
        raise ValueError(f"Monthly sidecar checksum differs from metadata for {environment}")

    if not dump_metadata:
        source = s3.head_object(Bucket=DESTINATION_BUCKET, Key=source_key)
        copy_source = {"Bucket": DESTINATION_BUCKET, "Key": source_key}
        if source.get("VersionId"):
            copy_source["VersionId"] = source["VersionId"]
        copied = s3.copy_object(
            Bucket=DESTINATION_BUCKET,
            Key=destination_key,
            CopySource=copy_source,
            MetadataDirective="REPLACE",
            Metadata={"sha256": monthly_hash, "source-key": source_key},
            ChecksumAlgorithm="SHA256",
            ServerSideEncryption="AES256",
            ObjectLockMode="COMPLIANCE",
            ObjectLockRetainUntilDate=_utcnow() + timedelta(days=365),
        )
        dump_metadata = s3.head_object(
            Bucket=DESTINATION_BUCKET,
            Key=destination_key,
            ChecksumMode="ENABLED",
        )
        if dump_metadata["ContentLength"] != source["ContentLength"]:
            raise ValueError(f"Monthly dump copy size mismatch for {environment}")
        copied_checksum = copied.get("CopyObjectResult", {}).get("ChecksumSHA256")
        expected_checksum = base64.b64encode(bytes.fromhex(monthly_hash)).decode("ascii")
        if (
            not copied_checksum
            or copied_checksum != expected_checksum
            or copied_checksum != dump_metadata.get("ChecksumSHA256")
        ):
            raise ValueError(f"Monthly dump copy checksum mismatch for {environment}")
        _check_monthly_retention(environment, destination_key, dump_metadata, _utcnow())

    if not sidecar_metadata:
        put_result = s3.put_object(
            Bucket=DESTINATION_BUCKET,
            Key=monthly_sidecar,
            Body=monthly_hash.encode("ascii"),
            ContentType="text/plain",
            Metadata={"sha256": monthly_hash, "source-key": source_key},
            ChecksumAlgorithm="SHA256",
            ServerSideEncryption="AES256",
            ObjectLockMode="COMPLIANCE",
            ObjectLockRetainUntilDate=_utcnow() + timedelta(days=365),
        )
        expected_sidecar_checksum = _sha256_b64(monthly_hash.encode("ascii"))
        if put_result.get("ChecksumSHA256") != expected_sidecar_checksum:
            raise ValueError(f"Monthly sidecar checksum mismatch for {environment}")
        sidecar_metadata = s3.head_object(
            Bucket=DESTINATION_BUCKET,
            Key=monthly_sidecar,
            ChecksumMode="ENABLED",
        )
        if sidecar_metadata["ContentLength"] != 64:
            raise ValueError(f"Monthly sidecar size mismatch for {environment}")
        if sidecar_metadata.get("ChecksumSHA256") != expected_sidecar_checksum:
            raise ValueError(f"Monthly sidecar checksum mismatch for {environment}")
        _check_monthly_retention(environment, monthly_sidecar, sidecar_metadata, _utcnow())

    if _metadata_hash(dump_metadata, environment) != _metadata_hash(
        sidecar_metadata,
        environment,
    ):
        raise ValueError(f"Monthly dump and sidecar differ for {environment}")


def _metadata_hash(metadata: dict, environment: str) -> str:
    checksum = metadata.get("Metadata", {}).get("sha256", "").lower()
    if not _SHA256.fullmatch(checksum):
        raise ValueError(f"Monthly copy lacks a valid checksum for {environment}")
    return checksum


def _sha256_b64(value: bytes) -> str:
    return base64.b64encode(hashlib.sha256(value).digest()).decode("ascii")


def _digest_b64(checksum: str) -> str:
    return base64.b64encode(bytes.fromhex(checksum)).decode("ascii")


def _metadata_source_key(metadata: dict, environment: str, month: str) -> str:
    key = metadata.get("Metadata", {}).get("source-key", "")
    if (
        not key.startswith(BACKUP_PREFIXES[environment])
        or not key.endswith(".dump")
        or _dump_timestamp(key).strftime("%Y-%m") != month
    ):
        raise ValueError(f"Monthly copy lacks its source key for {environment}")
    return key


def _verify_monthly_source(environment: str, key: str, size: int) -> str:
    replica = s3.head_object(Bucket=DESTINATION_BUCKET, Key=key)
    if replica["ContentLength"] != size:
        raise ValueError(f"Monthly source size mismatch for {environment}")
    checksum = _checksum(SOURCE_BUCKET, f"{key}.sha256")
    if _checksum(DESTINATION_BUCKET, f"{key}.sha256") != checksum:
        raise ValueError(f"Monthly source sidecar mismatch for {environment}")
    if _object_sha256(SOURCE_BUCKET, key) != checksum:
        raise ValueError(f"Source dump checksum mismatch for {environment}")
    if _object_sha256(DESTINATION_BUCKET, key) != checksum:
        raise ValueError(f"Monthly source checksum mismatch for {environment}")
    for current_key in (key, f"{key}.sha256"):
        current = s3.head_object(Bucket=DESTINATION_BUCKET, Key=current_key)
        arguments = {"Bucket": DESTINATION_BUCKET, "Key": current_key}
        if current.get("VersionId"):
            arguments["VersionId"] = current["VersionId"]
        _check_retention(
            environment,
            arguments,
            current["LastModified"],
            30,
            _utcnow(),
        )
    return checksum


def _check_monthly_retention(
    environment: str,
    key: str,
    metadata: dict,
    now: datetime,
) -> None:
    arguments = {"Bucket": DESTINATION_BUCKET, "Key": key}
    if metadata.get("VersionId"):
        arguments["VersionId"] = metadata["VersionId"]
    _check_retention(environment, arguments, metadata["LastModified"], 365, now)


def _check_retention(
    environment: str,
    arguments: dict,
    last_modified: datetime,
    retention_days: int,
    now: datetime,
) -> None:
    retention = s3.get_object_retention(**arguments)["Retention"]
    if retention.get("Mode") != "COMPLIANCE":
        raise ValueError(f"Object lacks Compliance retention for {environment}")
    expected_minimum = last_modified + timedelta(days=retention_days, minutes=-1)
    if retention["RetainUntilDate"] < expected_minimum or retention["RetainUntilDate"] <= now:
        raise ValueError(f"Object retention is too short for {environment}")


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


def lambda_handler(event, _context):
    now = _utcnow()
    month = now.strftime("%Y-%m")
    results = {}
    for environment, prefix in BACKUP_PREFIXES.items():
        dump = _latest_fresh_dump(prefix, now)
        _verify_dump(environment, dump["Key"], dump["Size"], now)
        monthly = _monthly_dump(prefix, month, now)
        if monthly:
            _pin_monthly_copy(environment, monthly, month)
        results[environment] = {
            "verified": True,
            "monthly_pinned": bool(monthly),
        }
    return results
