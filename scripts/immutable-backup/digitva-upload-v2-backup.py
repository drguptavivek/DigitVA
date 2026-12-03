#!/usr/bin/env python3
"""Copy the latest finished legacy dump to the scoped Mumbai S3 prefix."""

import argparse
import base64
import fcntl
import hashlib
import json
import os
import re
import stat
import time
from pathlib import Path

SOURCE_BUCKET = os.environ["SOURCE_BUCKET"]
PREFIX = "legacy-v2/db-backups/minerva_v2/"
LEGACY_BACKUP_DIR = Path(os.environ["LEGACY_BACKUP_DIR"])
DUMP_NAME = re.compile(r"minerva_[0-9]{8}T[0-9]{6}Z\.dump\Z")
MIN_AGE = 120
MAX_AGE = 26 * 60 * 60
BACKFILL_AGE = 30 * 24 * 60 * 60


def fingerprint(info):
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns]


def save_state(path, source, digest, complete):
    draft = path.with_suffix(".tmp")
    draft.write_text(json.dumps({"source": source, "digest": digest, "complete": complete}))
    draft.replace(path)


def select_dumps(source_dir, now, backfill):
    candidates = []
    for entry in source_dir.iterdir():
        if DUMP_NAME.fullmatch(entry.name):
            info = entry.lstat()
            if stat.S_ISREG(info.st_mode):
                candidates.append((entry.name, info))
    if not candidates:
        raise RuntimeError("No legacy v2 database dump found")
    if not backfill:
        return [max(name for name, _ in candidates)]
    by_day = {}
    for name, info in sorted(candidates, reverse=True):
        if info.st_size and MIN_AGE <= now - info.st_mtime <= BACKFILL_AGE:
            by_day.setdefault(name[8:16], name)
    if not by_day:
        raise RuntimeError("No completed legacy v2 database dump found in the last 30 days")
    return list(by_day.values())


def upload_dump(s3, source_dir, state_dir, filename, now, max_age):
    state_path = state_dir / (filename + ".json")
    key = PREFIX + filename
    with os.fdopen(os.open(source_dir / filename, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as dump:
        info = os.fstat(dump.fileno())
        if not stat.S_ISREG(info.st_mode) or not info.st_size:
            raise RuntimeError("Latest legacy v2 dump is empty or is not a regular file")
        if not MIN_AGE <= now - info.st_mtime <= max_age:
            raise RuntimeError("Latest legacy v2 dump is still changing or missed the backup window")
        source = [filename, *fingerprint(info)]
        try:
            saved = json.loads(state_path.read_text())
        except FileNotFoundError:
            saved = {}
        if saved.get("source") == source:
            if saved["complete"]:
                return False
            digest = saved["digest"]
        else:
            checksum = hashlib.file_digest(dump, "sha256")
            if fingerprint(os.fstat(dump.fileno())) != source[1:]:
                raise RuntimeError("Legacy v2 dump changed while hashing")
            digest = checksum.hexdigest()
            dump.seek(0)
            # shortcut: S3 accepts a single PUT up to 5 GB, use multipart uploads if dumps grow past that limit.
            s3.put_object(
                Bucket=SOURCE_BUCKET,
                Key=key,
                Body=dump,
                ContentLength=info.st_size,
                ChecksumSHA256=base64.b64encode(checksum.digest()).decode("ascii"),
            )
            save_state(state_path, source, digest, complete=False)
        sidecar = digest.encode("ascii")
        s3.put_object(
            Bucket=SOURCE_BUCKET,
            Key=key + ".sha256",
            Body=sidecar,
            ContentType="text/plain",
            ChecksumSHA256=base64.b64encode(hashlib.sha256(sidecar).digest()).decode("ascii"),
        )
        save_state(state_path, source, digest, complete=True)
    return True


def main():
    import boto3

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backfill", action="store_true", help="copy one dump per UTC day for the last 30 days")
    args = parser.parse_args()
    state = Path(os.environ["STATE_DIRECTORY"])
    s3 = boto3.client("s3", region_name="ap-south-1")
    with (state / "upload.lock").open("ab") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        now = time.time()
        files = select_dumps(LEGACY_BACKUP_DIR, now, args.backfill)
        max_age = BACKFILL_AGE if args.backfill else MAX_AGE
        copied = sum(
            upload_dump(s3, LEGACY_BACKUP_DIR, state, file, now, max_age)
            for file in files
        )
    print(f"Legacy v2 backups verified on upload, copied={copied}, already_uploaded={len(files) - copied}")


if __name__ == "__main__":
    main()
