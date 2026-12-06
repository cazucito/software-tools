#!/usr/bin/env python3
"""Upload the Java batch to the hosting over FTPS.

Reads ``ops/reports/java-upload-manifest.json`` (one row per remote file) and
uploads each artifact to ``downloads/<slug>/<filename>`` keeping the original
file name (trees were zipped beforehand into ``_dev-stage/02-java/_packages``).

Design notes
------------
* Sequential, single connection (anti-WAF): one file at a time, pause between
  uploads, no parallelism.
* Each transfer goes to ``<name>.part`` and is renamed to the final name only
  after the remote size matches the local size, so a half-written file never
  looks complete.
* Resumable: ``ops/reports/java-upload-state.json`` records the status of every
  file (atomic writes). Re-running skips files whose remote size already
  matches the manifest.
* Reconnects once per transient failure (3 attempts per file) and keeps the
  session usable for the rest of the batch.

Usage::

    python3 ops/tools/java_upload.py --pilot
    python3 ops/tools/java_upload.py --all
    python3 ops/tools/java_upload.py --only java-ee
"""

from __future__ import annotations

import argparse
import json
import os
import ssl
import subprocess
import sys
import time
from datetime import datetime, timezone
from ftplib import FTP, FTP_TLS, error_perm, error_temp

REPO = "/mnt/thoth/projects/software-tools"
DEV = "/mnt/thoth/incoming/_dev"
STAGE = "/mnt/thoth/incoming/_dev-stage/02-java/_packages"
MANIFEST = os.path.join(REPO, "ops/reports/java-upload-manifest.json")
STATE = os.path.join(REPO, "ops/reports/java-upload-state.json")
LOG = os.path.join(REPO, "ops/reports/java-upload.log")

PILOT = [
    "javafx-app-dev-solutions_13702747371436231.zip",  # 0.1 MB
    "OpenJDK21U-jre_x64_windows_hotspot_21.0.2_13.zip",  # 48.8 MB
    "jdk-10.0.2_windows-x64_bin.exe",  # 409 MB
]

TRANSIENT = (error_temp, error_perm, OSError, EOFError, TimeoutError)


def log(msg: str) -> None:
    line = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    print(line, flush=True)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def bws_secret(key: str) -> str:
    listing = json.loads(
        subprocess.run(
            ["bws", "secret", "list", "-o", "json"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    )
    sid = next(s["id"] for s in listing if s["key"] == key)
    out = subprocess.run(
        ["bws", "secret", "get", sid, "-o", "json"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return json.loads(out)["value"]


def load_state() -> dict:
    if os.path.exists(STATE):
        with open(STATE, encoding="utf-8") as fh:
            return json.load(fh)
    return {"items": {}}


def save_state(state: dict) -> None:
    tmp = STATE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(state, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, STATE)


class Uploader:
    """One FTPS session with reconnection and per-file verification."""

    def __init__(self, pause: float = 2.0) -> None:
        self.pause = pause
        self.ftp: FTP | FTP_TLS | None = None
        self._connect()

    # -- connection ---------------------------------------------------------
    def _connect(self) -> None:
        host = bws_secret("software-tools_FTP_SERVER")
        port = int(bws_secret("software-tools_FTP_PORT"))
        user = bws_secret("software-tools_FTP_USERNAME")
        password = bws_secret("software-tools_FTP_PASSWORD")

        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        try:
            ftp: FTP | FTP_TLS = FTP_TLS(context=ctx)
            ftp.connect(host, port, timeout=90)
            ftp.login(user, password)
            ftp.prot_p()
        except Exception as exc:  # explicit FTPS refused -> plain FTP
            log(f"TLS failed ({type(exc).__name__}); trying plain FTP")
            ftp = FTP()
            ftp.connect(host, port, timeout=90)
            ftp.login(user, password)
        ftp.sock.settimeout(900)
        self.ftp = ftp
        log(f"connected to {host}:{port}")

    def reconnect(self) -> None:
        self.close()
        time.sleep(5)
        self._connect()

    @property
    def conn(self) -> FTP | FTP_TLS:
        if self.ftp is None:
            raise RuntimeError("FTP session is not connected")
        return self.ftp

    def close(self) -> None:
        if not self.ftp:
            return
        try:
            self.ftp.quit()
        except Exception:
            try:
                self.ftp.close()
            except Exception:
                pass
        self.ftp = None

    # -- FTP helpers --------------------------------------------------------
    def ensure_dir(self, path: str) -> None:
        current = ""
        for part in path.strip("/").split("/"):
            current = f"{current}/{part}" if current else part
            try:
                self.conn.mkd(current)
            except error_perm:
                pass

    def remote_size(self, path: str) -> int | None:
        try:
            return int(self.conn.size(path))
        except Exception:
            return None

    # -- one file -----------------------------------------------------------
    def resolve_local(self, item: dict) -> str:
        if item["source"].startswith("árbol comprimido"):
            return os.path.join(STAGE, item["filename"])
        return os.path.join(DEV, item["source"])

    def upload_one(self, item: dict, state: dict) -> bool:
        slug, name = item["slug"], item["filename"]
        local = self.resolve_local(item)
        if not os.path.isfile(local):
            log(f"ERROR local file missing: {local}")
            return False

        local_size = os.path.getsize(local)
        if local_size != item["bytes"]:
            log(f"ERROR local size {local_size} != manifest {item['bytes']}: {local}")
            return False

        remote = f"/downloads/{slug}/{name}"
        rec = state["items"].setdefault(
            name, {"slug": slug, "bytes": item["bytes"], "attempts": 0}
        )

        self.ensure_dir(f"/downloads/{slug}")
        existing = self.remote_size(remote)
        if existing == item["bytes"]:
            rec.update(status="uploaded", remote_size=existing)
            save_state(state)
            log(f"already OK: {slug}/{name} ({existing} B)")
            return True

        for attempt in range(1, 4):
            rec["attempts"] = int(rec.get("attempts", 0)) + 1
            rec["updated"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            save_state(state)
            part = remote + ".part"
            started = time.time()
            try:
                with open(local, "rb") as fh:
                    self.conn.storbinary(f"STOR {part}", fh, blocksize=1024 * 1024)
                got = self.remote_size(part)
                if got != item["bytes"]:
                    raise IOError(f"size mismatch after STOR: {got} != {item['bytes']}")
                try:
                    self.conn.delete(remote)  # replace a truncated leftover, if any
                except error_perm:
                    pass
                self.conn.rename(part, remote)
                elapsed = time.time() - started
                rec.update(
                    status="uploaded",
                    remote_size=item["bytes"],
                    seconds=round(elapsed, 1),
                    speed_mbps=round(item["bytes"] / elapsed / 1e6, 2),
                    error=None,
                )
                save_state(state)
                log(
                    f"OK {slug}/{name} {item['bytes'] / 1e6:.1f} MB in {elapsed:.0f}s "
                    f"({item['bytes'] / elapsed / 1e6:.2f} MB/s)"
                )
                time.sleep(self.pause)
                return True
            except TRANSIENT as exc:
                rec["error"] = f"{type(exc).__name__}: {str(exc)[:160]}"
                log(f"fail {slug}/{name} attempt {attempt}: {rec['error']}")
                try:
                    self.reconnect()
                except Exception as exc2:
                    log(f"reconnect failed: {type(exc2).__name__}: {exc2}")
                    time.sleep(10)
                save_state(state)

        rec["status"] = "failed"
        save_state(state)
        log(f"FAILED permanently: {slug}/{name}")
        return False


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", action="store_true")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--pause", type=float, default=2.0)
    args = ap.parse_args()

    with open(MANIFEST, encoding="utf-8") as fh:
        manifest = json.load(fh)
    items = manifest["items"]

    if args.pilot:
        selected = [i for i in items if i["filename"] in PILOT]
        if len(selected) != len(PILOT):
            log(f"pilot: expected {len(PILOT)}, found {len(selected)}")
            return 1
        selected.sort(key=lambda i: i["bytes"])  # small -> large
    elif args.only:
        selected = [i for i in items if i["slug"] == args.only]
    else:
        selected = items

    state = load_state()
    total = sum(i["bytes"] for i in selected)
    log(f"start: {len(selected)} files, {total / 1e9:.2f} GB")

    uploader = Uploader(pause=args.pause)
    ok = fail = skipped = 0
    try:
        for item in selected:
            rec = state["items"].get(item["filename"], {})
            if rec.get("status") == "uploaded" and rec.get("remote_size") == item["bytes"]:
                skipped += 1
                continue
            if uploader.upload_one(item, state):
                ok += 1
            else:
                fail += 1
                try:
                    uploader.reconnect()
                except Exception as exc:
                    log(f"reconnect failed after hard fail: {exc}")
    finally:
        uploader.close()

    log(f"done: ok={ok} failed={fail} already={skipped}")
    return 0 if fail == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
