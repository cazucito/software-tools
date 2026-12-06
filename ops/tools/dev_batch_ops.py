#!/usr/bin/env python3
"""Generic operations for a software-tools batch manifest.

A manifest row: {"slug","filename","local","bytes","sha256","version","variant",
"year","license","visibility","media_type"}.

Subcommands::

    dev_batch_ops.py upload   --manifest ops/reports/lib-ide-upload-manifest.json
    dev_batch_ops.py register --manifest ...
    dev_batch_ops.py verify   --manifest ...   # read-back + Variorum record

Upload and verification are resumable (state JSON next to the manifest);
registration asks the panel to hash the file, so the row records the bytes
that are really on disk.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import java_register as reg  # noqa: E402
import java_serve_verify as ver  # noqa: E402
from java_upload import Uploader, error_perm  # noqa: E402

REPO = "/mnt/thoth/projects/software-tools"
RECORDS = os.path.join(REPO, "ops/records")


def load(path: str, default):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    return default


def save(path: str, data) -> None:
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def log(msg: str) -> None:
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


def cmd_upload(args) -> int:
    manifest = json.load(open(args.manifest, encoding="utf-8"))["items"]
    if args.only:
        manifest = [i for i in manifest if i["slug"] == args.only]
    state_path = args.manifest.replace(".json", "-state.json")
    state = load(state_path, {"items": {}})
    up = Uploader(pause=args.pause)
    ok = skip = fail = 0
    try:
        for n, item in enumerate(manifest, 1):
            key = f"{item['slug']}/{item['filename']}"
            rec = state["items"].get(key, {})
            if rec.get("status") == "uploaded" and rec.get("remote_size") == item["bytes"]:
                skip += 1
                continue
            local = item["local"]
            if not os.path.isfile(local):
                log(f"MISSING {local}")
                fail += 1
                continue
            if os.path.getsize(local) != item["bytes"]:
                log(f"SIZE {local}")
                fail += 1
                continue
            remote = f"/downloads/{item['slug']}/{item['filename']}"
            up.ensure_dir(f"/downloads/{item['slug']}")
            if up.remote_size(remote) == item["bytes"]:
                state["items"][key] = {"status": "uploaded", "remote_size": item["bytes"]}
                save(state_path, state)
                skip += 1
                continue
            done = False
            for attempt in range(1, 4):
                part = remote + ".part"
                t0 = time.time()
                try:
                    with open(local, "rb") as fh:
                        up.conn.storbinary(f"STOR {part}", fh, blocksize=1024 * 1024)
                    if up.remote_size(part) != item["bytes"]:
                        raise IOError("size mismatch after STOR")
                    try:
                        up.conn.delete(remote)
                    except error_perm:
                        pass
                    up.conn.rename(part, remote)
                    secs = time.time() - t0
                    log(f"[{n}/{len(manifest)}] OK {key} {item['bytes']/1e6:.1f} MB "
                        f"{item['bytes']/secs/1e6:.2f} MB/s")
                    state["items"][key] = {"status": "uploaded", "remote_size": item["bytes"],
                                           "seconds": round(secs, 1)}
                    save(state_path, state)
                    done = True
                    ok += 1
                    time.sleep(args.pause)
                    break
                except Exception as exc:
                    log(f"fail {key} attempt {attempt}: {type(exc).__name__}: {exc}")
                    try:
                        up.reconnect()
                    except Exception as exc2:
                        log(f"reconnect failed: {exc2}")
                        time.sleep(10)
            if not done:
                state["items"][key] = {"status": "failed", "bytes": item["bytes"]}
                save(state_path, state)
                fail += 1
                try:
                    up.reconnect()
                except Exception:
                    pass
    finally:
        up.close()
    log(f"done: ok={ok} skipped={skip} failed={fail}")
    return 0 if fail == 0 else 2


def cmd_register(args) -> int:
    items = json.load(open(args.manifest, encoding="utf-8"))["items"]
    report_path = args.manifest.replace(".json", "-register.json")
    report = load(report_path, {"items": {}})
    session = reg.requests.Session()
    session.headers["User-Agent"] = "hermes-dev-batch/1.0"
    reg.login(session, reg.bws_secret("H_SOFTWARE_TOOLS_ADMIN_PASS"))
    ok = fail = 0
    for n, item in enumerate(items, 1):
        success, message = reg.register_one(session, item)
        report["items"][item["filename"]] = {"slug": item["slug"], "ok": success,
                                             "message": message}
        save(report_path, report)
        if success:
            ok += 1
            log(f"[{n}/{len(items)}] OK {item['slug']}/{item['filename']}")
        else:
            fail += 1
            log(f"[{n}/{len(items)}] FAIL {item['slug']}/{item['filename']}: {message}")
        time.sleep(args.pause)
    log(f"done: ok={ok} fail={fail}")
    return 0 if fail == 0 else 2


def cmd_verify(args) -> int:
    items = json.load(open(args.manifest, encoding="utf-8"))["items"]
    report_path = args.manifest.replace(".json", "-verify.json")
    report = load(report_path, {"items": {}})
    up = Uploader(pause=0.3)
    work = "/home/kaelaxiom/.hermes/cache/scratch/dev-served"
    os.makedirs(work, exist_ok=True)
    ok = fail = 0
    try:
        for n, item in enumerate(items, 1):
            key = f"{item['slug']}/{item['filename']}"
            local = os.path.join(work, item["filename"])
            try:
                with open(local, "wb") as fh:
                    up.conn.retrbinary(f"RETR /downloads/{key}", fh.write, blocksize=1 << 20)
                size = os.path.getsize(local)
                digest = ver.sha256_file(local)
                good = size == item["bytes"] and digest == item["sha256"]
                record = ""
                if good:
                    stamped, record = ver.stamp(local, item, digest)
                    good = stamped
                report["items"][key] = {"bytes": size, "sha256": digest,
                                        "ok": good, "record": record}
                if good:
                    ok += 1
                    log(f"[{n}/{len(items)}] OK {key} {record}")
                else:
                    fail += 1
                    log(f"[{n}/{len(items)}] FAIL {key} {record}")
            except Exception as exc:
                fail += 1
                report["items"][key] = {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
                log(f"[{n}/{len(items)}] FAIL {key}: {exc}")
            finally:
                if os.path.exists(local):
                    os.remove(local)
                save(report_path, report)
    finally:
        up.close()
    log(f"done: ok={ok} fail={fail}")
    return 0 if fail == 0 else 2


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["upload", "register", "verify"])
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--only", default="")
    ap.add_argument("--pause", type=float, default=1.0)
    args = ap.parse_args()
    return {"upload": cmd_upload, "register": cmd_register, "verify": cmd_verify}[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
