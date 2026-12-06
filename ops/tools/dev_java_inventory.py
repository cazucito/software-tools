#!/usr/bin/env python3
"""Inventory of every Java-family asset in the `_dev` batch.

Scope: Java SE (JDK/JRE/J2SDK), OpenJDK, Java EE / platform SDKs, JavaFX,
Java Web Start, plus JDK copies bundled inside other products. The inventory is
read-only over `_dev`; it never moves, renames or deletes anything.

Outputs
-------
- ops/reports/dev-java-inventory.json : machine-readable manifest
- ops/reports/.dev-java-sha256.json   : hash cache (so re-runs are cheap)

Completeness rule: every top-level entry of `_dev/_java` must be classified
exactly once; the script aborts if any entry is left out. External Java assets
outside `_java` are listed explicitly in EXTERNAL_ASSETS.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone

ROOT = "/mnt/thoth/incoming/_dev"
JAVA_DIR = os.path.join(ROOT, "_java")
REPO = "/mnt/thoth/projects/software-tools"
OUT_JSON = os.path.join(REPO, "ops/reports/dev-java-inventory.json")
HASH_CACHE = os.path.join(REPO, "ops/reports/.dev-java-sha256.json")

# Assets that live outside `_dev/_java` but belong to the Java family.
EXTERNAL_ASSETS = [
    "_ide/Sun ONE Studio 5/j2sdk-1_4_1_02-windows-i586.exe",
    "_Servers/jee/j2eesdk-1_4_2005Q1-windows.exe",
    "_Servers/jee/java_es-5-ga-windows-x86.zip",
    "_Servers/jee/java_es-5u1-ga-solaris-x86.zip",
    "_Servers/jee/javaws-1_0_1_02-win-int-rt.exe",
    "_Servers/jee/GlassFishV41/jdk1.8.0_77",
    "_Servers/weblogic/WL/jdk-8u72-linux-x64.rpm",
    "_Servers/weblogic/WL/jdk-8u72-linux-x64-demos.rpm",
]

# Versions already published on the site that do not exist in `_dev`.
HOSTED_ONLY = [
    {
        "id": "hosted-jdk-6u1-nb55",
        "family": "Java SE",
        "product": "Sun JDK + NetBeans",
        "version": "6u1",
        "version_key": [6, 0, 1, 0, 0],
        "kind": "installer",
        "os": "Windows",
        "arch": "i586",
        "path": "(servidor) downloads/netbeans/jdk-6u1-nb-5_5-win-ml.exe",
        "bytes": 147_541_000,
        "sha256": None,
        "status": "ya alojado — ficha netbeans",
        "notes": "Presente solo en producción (lote NetBeans); no está en _dev.",
    }
]


def human_bytes(n: int) -> str:
    if n >= 1_000_000_000:
        return f"{n / 1_000_000_000:.2f} GB"
    return f"{n / 1_000_000:.1f} MB"


def sha256_file(path: str, cache: dict) -> str:
    key = os.path.abspath(path)
    st = os.stat(path)
    ck = f"{st.st_size}:{int(st.st_mtime)}"
    hit = cache.get(key)
    if hit and hit.get("ck") == ck:
        return hit["sha256"]
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    digest = h.hexdigest()
    cache[key] = {"ck": ck, "sha256": digest}
    return digest


def tree_stats(path: str) -> tuple[int, int]:
    total = 0
    count = 0
    for base, _dirs, files in os.walk(path):
        for name in files:
            fp = os.path.join(base, name)
            try:
                total += os.path.getsize(fp)
                count += 1
            except OSError:
                pass
    return total, count


def tree_digest(path: str, cache: dict) -> str:
    """Deterministic digest of a tree: sha256 over sorted (relpath, sha256)."""
    rows = []
    for base, _dirs, files in os.walk(path):
        for name in files:
            fp = os.path.join(base, name)
            rel = os.path.relpath(fp, path)
            rows.append(f"{rel}\0{sha256_file(fp, cache)}")
    rows.sort()
    h = hashlib.sha256()
    for row in rows:
        h.update(row.encode("utf-8") + b"\n")
    return h.hexdigest()


def vkey(version: str) -> list[int]:
    """Numeric sort key for Java versions."""
    v = version.lower().replace(" ", "")
    m = re.match(r"^(\d+)\.(\d+)\.(\d+)_(\d+)$", v)  # 1.4.2_04
    if m:
        return [int(x) for x in m.groups()] + [0]
    m = re.match(r"^(\d+)\.(\d+)\.(\d+)$", v)  # 2.1.1
    if m:
        return [int(x) for x in m.groups()] + [0, 0]
    m = re.match(r"^(\d+)\.(\d+)\((\d{4})q(\d)\)$", v)  # 1.4(2005Q1)
    if m:
        return [int(m.group(1)), int(m.group(2)), int(m.group(3)) * 10 + int(m.group(4)), 0, 0]
    m = re.match(r"^(\d+)\.(\d+)\.(\d+)\.(\d+)$", v)  # 10.0.2.0
    if m:
        return [int(x) for x in m.groups()] + [0]
    m = re.match(r"^(\d+)\.(\d+)\.(\d+)\+(\d+)$", v)  # 11.0.12+7
    if m:
        return [int(x) for x in m.groups()] + [0]
    m = re.match(r"^(\d+)u(\d+)b(\d+)$", v)  # 8u222b10
    if m:
        return [int(m.group(1)), 0, int(m.group(2)), int(m.group(3)), 0]
    m = re.match(r"^(\d+)u(\d+)$", v)  # 8u221
    if m:
        return [int(m.group(1)), 0, int(m.group(2)), 0, 0]
    m = re.match(r"^(\d+)ga-b(\d+)$", v)  # 7ga-b147
    if m:
        return [int(m.group(1)), 0, 0, 0, int(m.group(2))]
    m = re.match(r"^(\d+)\.(\d+)$", v)  # 11.0
    if m:
        return [int(m.group(1)), int(m.group(2)), 0, 0, 0]
    m = re.match(r"^(\d+)$", v)
    if m:
        return [int(m.group(1)), 0, 0, 0, 0]
    raise ValueError(f"cannot parse version: {version!r}")


def classify(relpath: str) -> dict:
    """Classify one asset by filename. Returns metadata without bytes/hash."""
    name = os.path.basename(relpath)
    low = name.lower()
    is_dir = os.path.isdir(os.path.join(ROOT, relpath))

    def rec(family, product, version, kind, osname, arch, notes="", status="nuevo"):
        return {
            "family": family,
            "product": product,
            "version": version,
            "version_key": vkey(version),
            "kind": kind,
            "os": osname,
            "arch": arch,
            "notes": notes,
            "status": status,
            "is_dir": is_dir,
        }

    # --- OpenJDK ---------------------------------------------------------
    if is_dir and low == "jdk1.8.0_77":
        return rec("Java SE", "Oracle/Sun JDK (incluido en GlassFish)", "8u77", "tree",
                   "Windows", "amd64", "árbol incluido en GlassFishV41")
    if low.startswith("openjdk"):
        m = re.match(r"openjdk(\d+)u-(jdk|jre)_x64_windows(?:_hotspot)?_(.+)\.(zip|msi)$", low)
        if not m:
            raise ValueError(f"unclassified OpenJDK: {name}")
        major, part, tail, ext = m.groups()
        tail = tail.removesuffix(".zip").removesuffix(".msi")
        if "hotspot" in low:
            vendor = "OpenJDK (Temurin/Adoptium)"
        else:
            vendor = "OpenJDK (jdk.java.net)"
        if re.match(r"^\d+\.\d+\.\d+_\d+$", tail):
            ver = tail.replace("_", "+")
        elif re.match(r"^\d+u\d+b\d+$", tail):
            ver = tail
        else:
            raise ValueError(f"unparsed OpenJDK version: {name}")
        return rec("Java SE", vendor, ver, "installer" if ext == "msi" else "archive",
                   "Windows", "x64", f"componente: {part.upper()}")

    # --- Oracle/Sun JDK & JRE -------------------------------------------
    m = re.match(r"^jdk-(\d+)\.(\d+)\.(\d+)\.(\d+)-hotspot$", low)
    if m and is_dir:
        ver = ".".join(m.groups()[:3]) + "+" + m.group(4)
        return rec("Java SE", "OpenJDK (Temurin/Adoptium)", ver, "tree", "Windows", "x64",
                   "árbol extraído; release: Temurin-11.0.12+7")
    m = re.match(r"^jdk-(\d+)\.(\d+)\.(\d+)_windows-x64_bin\.exe$", low)
    if m:
        return rec("Java SE", "Oracle JDK", ".".join(m.groups()), "installer", "Windows", "x64")
    m = re.match(r"^j2sdk-(\d+)_(\d+)_(\d+)_(\d+)-nb-(\d)_(\d)-bin-windows\.exe$", low)
    if m:
        ver = f"{m.group(1)}.{m.group(2)}.{m.group(3)}_{m.group(4)}"
        nb = f"{m.group(5)}.{m.group(6)}"
        return rec("Java SE", "Sun J2SDK + NetBeans", ver, "installer", "Windows", "i586",
                   f"incluye NetBeans {nb}")
    m = re.match(r"^j2sdk-(\d+)_(\d+)_(\d+)_(\d+)-windows-i586(?:-p)?\.exe$", low)
    if m:
        ver = f"{m.group(1)}.{m.group(2)}.{m.group(3)}_{m.group(4)}"
        return rec("Java SE", "Sun J2SDK", ver, "installer", "Windows", "i586")
    m = re.match(r"^j2sdk-(\d+)_(\d+)_(\d+)_(\d+)-windows-i586-p\.exe$", low)
    if m:
        ver = f"{m.group(1)}.{m.group(2)}.{m.group(3)}_{m.group(4)}"
        return rec("Java SE", "Sun J2SDK", ver, "installer", "Windows", "i586")
    m = re.match(r"^jdk-(\d+)_(\d+)_(\d+)_(\d+)-nb-(\d)_(\d)-win-ml\.exe$", low)
    if m:
        ver = f"{m.group(1)}.{m.group(2)}.{m.group(3)}_{m.group(4)}"
        nb = f"{m.group(5)}.{m.group(6)}"
        return rec("Java SE", "Sun JDK + NetBeans", ver, "installer", "Windows", "i586",
                   f"incluye NetBeans {nb}")
    m = re.match(r"^jdk-(\d+)_(\d+)_(\d+)_(\d+)-windows-i586-p\.exe$", low)
    if m:
        ver = f"{m.group(1)}.{m.group(2)}.{m.group(3)}_{m.group(4)}"
        return rec("Java SE", "Sun JDK", ver, "installer", "Windows", "i586")
    m = re.match(r"^jdk-(\d+)-fcs-bin-b(\d+)-windows-(i586|x64)-27_jun_2011\.exe$", low)
    if m:
        return rec("Java SE", "Oracle/Sun JDK", f"{m.group(1)}ga-b{m.group(2)}", "installer",
                   "Windows", m.group(3), "FCS/GA build b147")
    m = re.match(r"^jdk-(\d+)u(\d+)-windows-(i586|x64)(?:-p)?(?:-demos)?\.(exe|zip)$", low)
    if m:
        kind = "demos" if "demos" in low else "installer"
        return rec("Java SE", "Oracle/Sun JDK", f"{m.group(1)}u{m.group(2)}", kind,
                   "Windows", m.group(3))
    m = re.match(r"^jdk-(\d+)-windows-x64(?:-demos)?\.(exe|zip)$", low)
    if m:
        kind = "demos" if "demos" in low else "installer"
        return rec("Java SE", "Oracle/Sun JDK", f"{m.group(1)}ga-b0", kind, "Windows", "x64",
                   "GA sin número de update")
    m = re.match(r"^jdk-(\d+)u(\d+)-linux-x64\.(bin|rpm)$", low)
    if m:
        return rec("Java SE", "Oracle/Sun JDK", f"{m.group(1)}u{m.group(2)}", "installer",
                   "Linux", "x64", f"formato: {m.group(3)}")
    m = re.match(r"^jdk-(\d+)u(\d+)-linux-x64-demos\.rpm$", low)
    if m:
        return rec("Java SE", "Oracle/Sun JDK", f"{m.group(1)}u{m.group(2)}", "demos",
                   "Linux", "x64", "formato: rpm")
    m = re.match(r"^jre-(\d+)u(\d+)-windows-x64\.exe$", low)
    if m:
        return rec("Java SE", "Oracle/Sun JRE", f"{m.group(1)}u{m.group(2)}", "installer",
                   "Windows", "x64")
    m = re.match(r"^jre-(\d+)u(\d+)-linux-x64\.bin$", low)
    if m:
        return rec("Java SE", "Oracle/Sun JRE", f"{m.group(1)}u{m.group(2)}", "installer",
                   "Linux", "x64")
    m = re.match(r"^jdk-(\d+)_(\d+)_(\d+)-doc\.zip$", low)
    if m:
        return rec("Java SE", "JDK docs", f"{m.group(1)}.{m.group(2)}.{m.group(3)}", "docs",
                   "—", "—")
    m = re.match(r"^jdk-(\d+)-doc\.zip$", low)
    if m:
        return rec("Java SE", "JDK docs", f"{m.group(1)}", "docs", "—", "—")
    m = re.match(r"^jdk-(\d+)u(\d+)-docs?\.zip$", low)
    if m:
        return rec("Java SE", "JDK docs", f"{m.group(1)}u{m.group(2)}", "docs", "—", "—")
    m = re.match(r"^jdk-(\d+)u(\d+)-apidocs\.zip$", low)
    if m:
        return rec("Java SE", "JDK docs", f"{m.group(1)}u{m.group(2)}", "docs", "—", "—")
    m = re.match(r"^jdk-(\d+)u(\d+)-javafx-(\d+)_(\d+)(?:_(\d+))?-windows-i586\.exe$", low)
    if m:
        jfx = ".".join(g for g in m.groups()[2:] if g)
        return rec("Java SE", "Sun JDK + JavaFX", f"{m.group(1)}u{m.group(2)}", "installer",
                   "Windows", "i586", f"incluye JavaFX {jfx}")

    # --- Java EE / platform ---------------------------------------------
    m = re.match(r"^java_ee_sdk-(\d+)-jdk(\d+)-windows-x64-ml\.exe$", low)
    if m:
        return rec("Java EE", "Java EE SDK", m.group(1), "installer", "Windows", "x64",
                   f"incluye JDK {m.group(2)}")
    m = re.match(r"^java_ee_sdk-(\d+)-windows-ml\.exe$", low)
    if m:
        return rec("Java EE", "Java EE SDK", m.group(1), "installer", "Windows", "x86",
                   "sin JDK")
    m = re.match(r"^java_app_platform_sdk-(\d+)_(\d+)-windows-nojdk\.exe$", low)
    if m:
        return rec("Java EE", "Java Application Platform SDK", f"{m.group(1)}.{m.group(2)}",
                   "installer", "Windows", "x86", "sin JDK (Java EE 5)")
    m = re.match(r"^j2eesdk-(\d+)_(\d+)_(\d{4})q(\d)-windows\.exe$", low)
    if m:
        ver = f"{m.group(1)}.{m.group(2)} ({m.group(3)}Q{m.group(4)})"
        return rec("Java EE", "J2EE SDK", ver, "installer", "Windows", "x86")
    if low.startswith("java_es-"):
        m = re.match(r"^java_es-(\d+)(u\d+)?-ga-(windows|solaris)-x86\.zip$", low)
        if m:
            ver = m.group(1) + (m.group(2) or "")
            return rec("Java EE", "Java Enterprise System", ver, "archive",
                       m.group(3).title(), "x86")
    if is_dir and low == "javaee-5_0-fr-spec":
        return rec("Java EE", "Java EE 5 spec", "5.0", "spec", "—", "—",
                   "XSD + JavaEE_Platform_Spec.pdf")
    if low.startswith("javaws-"):
        m = re.match(r"^javaws-(\d+)_(\d+)_(\d+)_(\d+)-win-int-rt\.exe$", low)
        if m:
            ver = f"{m.group(1)}.{m.group(2)}.{m.group(3)}_{m.group(4)}"
            return rec("Java Web Start", "Java Web Start", ver, "installer", "Windows", "x86")

    # --- JavaFX ----------------------------------------------------------
    if low.startswith("javafx"):
        m = re.match(r"^javafx_sdk-(\d+)_(\d+)_(\d+)-windows-x64\.exe$", low)
        if m:
            return rec("JavaFX", "JavaFX SDK", f"{m.group(1)}.{m.group(2)}.{m.group(3)}",
                       "sdk", "Windows", "x64")
        m = re.match(r"^javafx-(\d+)_(\d+)_(\d+)-windows-x64\.exe$", low)
        if m:
            return rec("JavaFX", "JavaFX Runtime", f"{m.group(1)}.{m.group(2)}.{m.group(3)}",
                       "runtime", "Windows", "x64")
        m = re.match(r"^javafx_samples-(\d+)_(\d+)_(\d+)-windows\.zip$", low)
        if m:
            return rec("JavaFX", "JavaFX Samples", f"{m.group(1)}.{m.group(2)}.{m.group(3)}",
                       "samples", "Windows", "—")
        m = re.match(r"^javafx_samples-(\d+)_(\d+)_(\d+)-macosx-universal\.zip$", low)
        if m:
            return rec("JavaFX", "JavaFX Samples", f"{m.group(1)}.{m.group(2)}.{m.group(3)}",
                       "samples", "macOS", "universal")
        if is_dir and low == "javafx-samples-2.2.21":
            return rec("JavaFX", "JavaFX Samples", "2.2.21", "samples", "multiplataforma", "—",
                       "árbol extraído con demos y fuentes")
        if low.startswith("javafx-app-dev-solutions_"):
            return rec("JavaFX", "JavaFX App Dev Solutions", "0", "samples", "—", "—",
                       "código de ejemplo descargado de OTN; sin número de versión en el nombre")

    raise ValueError(f"unclassified asset: {relpath}")


def main() -> int:
    if not os.path.isdir(JAVA_DIR):
        print(f"missing: {JAVA_DIR}", file=sys.stderr)
        return 1

    cache = {}
    if os.path.exists(HASH_CACHE):
        with open(HASH_CACHE, encoding="utf-8") as fh:
            cache = json.load(fh)

    assets = []
    seen = set()

    for name in sorted(os.listdir(JAVA_DIR)):
        rel = os.path.join("_java", name)
        meta = classify(rel)
        meta["path"] = rel
        assets.append(meta)
        seen.add(rel)

    for rel in EXTERNAL_ASSETS:
        full = os.path.join(ROOT, rel)
        if not os.path.exists(full):
            print(f"missing external asset: {rel}", file=sys.stderr)
            return 1
        meta = classify(rel)
        meta["path"] = rel
        if rel.startswith("_Servers/jee/GlassFishV41/jdk1.8.0_77"):
            meta.update(family="Java SE", product="Oracle/Sun JDK (incluido en GlassFish)",
                        version="8u77", version_key=vkey("8u77"), kind="tree",
                        os="Windows", arch="amd64", notes="árbol incluido en GlassFishV41",
                        status="nuevo")
        elif rel.startswith("_Servers/weblogic/WL/jdk-8u72-linux-x64-demos"):
            meta.update(family="Java SE", product="Oracle/Sun JDK (incluido en WebLogic)",
                        version="8u72", version_key=vkey("8u72"), kind="demos",
                        os="Linux", arch="x64", notes="incluido en WebLogic 12.2.1",
                        status="nuevo")
        elif rel.startswith("_Servers/weblogic/WL/jdk-8u72-linux-x64"):
            meta.update(family="Java SE", product="Oracle/Sun JDK (incluido en WebLogic)",
                        version="8u72", version_key=vkey("8u72"), kind="installer",
                        os="Linux", arch="x64", notes="rpm incluido en WebLogic 12.2.1",
                        status="nuevo")
        elif rel.startswith("_ide/Sun ONE Studio"):
            meta.update(family="Java SE", product="Sun J2SDK (incluido en Sun ONE Studio)",
                        version="1.4.1_02", version_key=vkey("1.4.1_02"), kind="installer",
                        os="Windows", arch="i586", notes="incluido en Sun ONE Studio 5",
                        status="nuevo")
        assets.append(meta)
        seen.add(rel)

    for item in assets:
        full = os.path.join(ROOT, item["path"])
        if item["is_dir"]:
            total, count = tree_stats(full)
            item["bytes"] = total
            item["files"] = count
            item["sha256"] = tree_digest(full, cache)
            item["digest_scope"] = "tree"
        else:
            item["bytes"] = os.path.getsize(full)
            item["files"] = 1
            item["sha256"] = sha256_file(full, cache)
            item["digest_scope"] = "file"

    # Self-check: every top-level entry of _java is present exactly once.
    on_disk = {os.path.join("_java", n) for n in os.listdir(JAVA_DIR)}
    if on_disk != seen & on_disk or len([a for a in assets if a["path"].startswith("_java/")]) != len(on_disk):
        print("COMPLETENESS CHECK FAILED", file=sys.stderr)
        print("unclassified:", sorted(on_disk - seen), file=sys.stderr)
        return 2

    # Duplicate detection by content digest (same digest, different path).
    by_hash: dict[str, list[str]] = {}
    for item in assets:
        by_hash.setdefault(item["sha256"], []).append(item["path"])
    duplicates = {h: ps for h, ps in by_hash.items() if len(ps) > 1}
    for item in assets:
        item["duplicate_of"] = next(
            (p for p in duplicates.get(item["sha256"], []) if p != item["path"]), None
        )

    assets.sort(key=lambda a: (a["version_key"], a["family"], a["product"], a["path"]))
    total_bytes = sum(a["bytes"] for a in assets)

    out = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "root": ROOT,
        "scope": "Java SE, OpenJDK, Java EE/platform, JavaFX, Java Web Start y JDK incluidos en otros productos",
        "asset_count": len(assets),
        "total_bytes": total_bytes,
        "total_human": human_bytes(total_bytes),
        "duplicates": duplicates,
        "assets": assets,
        "hosted_only": HOSTED_ONLY,
        "coverage": {
            "majors_present": sorted({
                (a["version_key"][1] if a["version_key"][0] == 1 else a["version_key"][0])
                for a in assets if a["family"] == "Java SE"
            }),
            "majors_absent": [
                m for m in range(9, 26)
                if m not in {
                    (a["version_key"][1] if a["version_key"][0] == 1 else a["version_key"][0])
                    for a in assets if a["family"] == "Java SE"
                }
            ],
        },
    }

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)
    with open(HASH_CACHE, "w", encoding="utf-8") as fh:
        json.dump(cache, fh, ensure_ascii=False, indent=2)

    print(f"assets: {len(assets)}  total: {human_bytes(total_bytes)}")
    print(f"duplicates: {len(duplicates)}")
    for item in assets:
        print(f"{item['version']:>14} | {item['product']:<42} | {item['kind']:<9} | "
              f"{item['os']:<6} {item['arch']:<9} | {human_bytes(item['bytes']):>9} | {item['path']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
