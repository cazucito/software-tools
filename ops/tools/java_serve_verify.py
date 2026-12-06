#!/usr/bin/env python3
"""Verify the uploaded Java artifacts and stamp their Variorum records.

For every row of ``ops/reports/java-upload-manifest.json``:

1. read the remote file back over FTP (the bytes the site serves);
2. compute its sha256 and compare it with the manifest digest;
3. if it matches, stamp a Variorum record with ``variorum_record.py stamp``
   from **those** bytes (never from the panel hash) and run ``check``.

The read-back copy is deleted after each file; peak scratch usage stays below
800 MB. Sequential single connection, same anti-WAF rules as the upload.

Usage::

    python3 ops/tools/java_serve_verify.py --all
    python3 ops/tools/java_serve_verify.py --only java-ee
    python3 ops/tools/java_serve_verify.py --all --skip-stamp
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from java_upload import Uploader  # noqa: E402  (reuses the FTPS session helper)

REPO = "/mnt/thoth/projects/software-tools"
MANIFEST = os.path.join(REPO, "ops/reports/java-upload-manifest.json")
REPORT = os.path.join(REPO, "ops/reports/java-serve-verify.json")
RECORDS = os.path.join(REPO, "ops/records")
WORK = "/home/kaelaxiom/.hermes/cache/scratch/java-served"

MEDIA_TYPES = {
    ".zip": "application/zip",
    ".exe": "application/x-msdownload",
    ".msi": "application/x-msi",
    ".bin": "application/octet-stream",
    ".rpm": "application/x-rpm",
    ".jar": "application/java-archive",
}


def sha256_file(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def media_type(name: str) -> str:
    _, ext = os.path.splitext(name.lower())
    return MEDIA_TYPES.get(ext, "application/octet-stream")


def stamp(path: str, item: dict, digest: str) -> tuple[bool, str]:
    cmd = [
        sys.executable,
        os.path.join(REPO, "ops/tools/variorum_record.py"),
        "stamp",
        path,
        "--scheme-name",
        "custom",
        "--version",
        item.get("version") or "sin versión",
        "--conformance",
        "core",
        "--name",
        item["filename"],
        "--media-type",
        media_type(item["filename"]),
        "--out-dir",
        RECORDS,
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        return False, f"stamp failed: {result.stderr.strip()[:200]}"
    record = os.path.join(RECORDS, f"{digest[:12]}.variorum.json")
    check = subprocess.run(
        [sys.executable, os.path.join(REPO, "ops/tools/variorum_record.py"),
         "check", record, "--artifact", path],
        capture_output=True,
        text=True,
    )
    if check.returncode != 0:
        return False, f"check failed: {(check.stdout + check.stderr).strip()[:200]}"
    return True, os.path.basename(record)


def load_report() -> dict:
    if os.path.exists(REPORT):
        with open(REPORT, encoding="utf-8") as fh:
            return json.load(fh)
    return {"items": {}}


def save_report(report: dict) -> None:
    tmp = REPORT + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, REPORT)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--only", default="")
    parser.add_argument("--skip-stamp", action="store_true")
    args = parser.parse_args()

    with open(MANIFEST, encoding="utf-8") as fh:
        items = json.load(fh)["items"]
    if args.only:
        items = [i for i in items if i["slug"] == args.only]

    os.makedirs(WORK, exist_ok=True)
    report = load_report()
    uploader = Uploader(pause=0.5)
    ok = fail = 0
    try:
        for index, item in enumerate(items, 1):
            name = item["filename"]
            remote = f"/downloads/{item['slug']}/{name}"
            local = os.path.join(WORK, name)
            started = time.time()
            try:
                with open(local, "wb") as fh:
                    uploader.conn.retrbinary(f"RETR {remote}", fh.write,
                                             blocksize=1024 * 1024)
                size = os.path.getsize(local)
                digest = sha256_file(local)
                size_ok = size == item["bytes"]
                hash_ok = digest == item["sha256"]
                record = ""
                if size_ok and hash_ok and not args.skip_stamp:
                    stamped, record = stamp(local, item, digest)
                    if not stamped:
                        hash_ok = False
                        record = record  # error text
                report["items"][name] = {
                    "slug": item["slug"],
                    "bytes": size,
                    "sha256": digest,
                    "size_ok": size_ok,
                    "hash_ok": hash_ok,
                    "record": record,
                    "seconds": round(time.time() - started, 1),
                }
                if size_ok and hash_ok:
                    ok += 1
                    print(f"[{index}/{len(items)}] OK   {item['slug']}/{name} {record}", flush=True)
                else:
                    fail += 1
                    print(f"[{index}/{len(items)}] FAIL {item['slug']}/{name} "
                          f"(size_ok={size_ok} hash_ok={hash_ok}) {record}", flush=True)
            except Exception as exc:  # keep going: report every mismatch
                fail += 1
                report["items"][name] = {
                    "slug": item["slug"],
                    "error": f"{type(exc).__name__}: {exc}",
                }
                print(f"[{index}/{len(items)}] FAIL {item['slug']}/{name}: {exc}", flush=True)
            finally:
                if os.path.exists(local):
                    os.remove(local)
                save_report(report)
    finally:
        uploader.close()

    print(f"done: ok={ok} fail={fail}", flush=True)
    return 0 if fail == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
