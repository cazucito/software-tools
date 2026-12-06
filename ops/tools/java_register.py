#!/usr/bin/env python3
"""Register the Java batch downloads through the admin panel.

The panel hashes each file on the server (``Downloads::register``), so the row
stores the sha256 of the bytes that are actually on disk — the FTP upload is
verified by the application itself, not by our local copy.

Reads ``ops/reports/java-upload-manifest.json``, logs in with the admin
password from Bitwarden Secrets Manager, and posts ``action=register`` once per
file. Writes ``ops/reports/java-register.json`` with the per-file result.

Usage::

    python3 ops/tools/java_register.py --all
    python3 ops/tools/java_register.py --only java-se
    python3 ops/tools/java_register.py --retry   # only rows still failing
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone

import requests

REPO = "/mnt/thoth/projects/software-tools"
MANIFEST = os.path.join(REPO, "ops/reports/java-upload-manifest.json")
REPORT = os.path.join(REPO, "ops/reports/java-register.json")
BASE = "https://software-tools.pcabrera.com"

CSRF_RE = re.compile(r'name="csrf"\s+value="([0-9a-f]{32})"')
FLASH_RE = re.compile(r'class="ad-flash ad-flash--(\w+)">([^<]*)</div>')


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


def csrf_of(html: str) -> str | None:
    match = CSRF_RE.search(html)
    return match.group(1) if match else None


def flash_of(html: str) -> tuple[str, str] | None:
    match = FLASH_RE.search(html)
    return (match.group(1), match.group(2).strip()) if match else None


def login(session: requests.Session, password: str) -> None:
    page = session.get(f"{BASE}/admin/login", timeout=60)
    token = csrf_of(page.text)
    if not token:
        raise RuntimeError("login: no CSRF token in the page")
    response = session.post(
        f"{BASE}/admin/login",
        data={"csrf": token, "password": password},
        timeout=60,
    )
    if "Acceso — admin" in response.text and "name=\"password\"" in response.text:
        raise RuntimeError("login rejected: wrong password or disabled panel")
    print("login OK", flush=True)


def register_one(session: requests.Session, item: dict) -> tuple[bool, str]:
    slug = item["slug"]
    page = session.get(f"{BASE}/admin/downloads/{slug}", timeout=120)
    if page.status_code != 200:
        return False, f"GET admin/downloads/{slug} -> {page.status_code}"
    token = csrf_of(page.text)
    if not token:
        return False, "no CSRF token on the download page"

    data = {
        "csrf": token,
        "action": "register",
        "filename": item["filename"],
        "visibility": item.get("visibility", "clave"),
        "license": item.get("license") or "",
        "version": item.get("version") or "",
        "variant": item.get("variant") or "",
        "year": str(item.get("year") or ""),
    }
    response = session.post(
        f"{BASE}/admin/downloads/{slug}",
        data=data,
        timeout=900,  # the server hashes the file; 700 MB can take a while
    )
    flash = flash_of(response.text)
    if flash is None:
        return False, f"no flash message (HTTP {response.status_code})"
    kind, message = flash
    return kind == "ok", message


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
    parser.add_argument("--retry", action="store_true")
    parser.add_argument("--sleep", type=float, default=0.3)
    args = parser.parse_args()

    with open(MANIFEST, encoding="utf-8") as fh:
        items = json.load(fh)["items"]
    if args.only:
        items = [i for i in items if i["slug"] == args.only]

    report = load_report()
    if args.retry:
        items = [
            i
            for i in items
            if not report["items"].get(i["filename"], {}).get("ok")
        ]

    session = requests.Session()
    session.headers["User-Agent"] = "hermes-java-register/1.0"
    login(session, bws_secret("H_SOFTWARE_TOOLS_ADMIN_PASS"))

    ok = fail = 0
    for index, item in enumerate(items, 1):
        name = item["filename"]
        try:
            success, message = register_one(session, item)
        except requests.RequestException as exc:
            success, message = False, f"{type(exc).__name__}: {exc}"
        report["items"][name] = {
            "slug": item["slug"],
            "ok": success,
            "message": message,
            "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        save_report(report)
        if success:
            ok += 1
            print(f"[{index}/{len(items)}] OK   {item['slug']}/{name}", flush=True)
        else:
            fail += 1
            print(f"[{index}/{len(items)}] FAIL {item['slug']}/{name}: {message}", flush=True)
        time.sleep(args.sleep)

    print(f"done: ok={ok} fail={fail}", flush=True)
    return 0 if fail == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
