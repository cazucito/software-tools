#!/usr/bin/env python3
"""Build the upload manifest for the Java batch.

Reads `ops/reports/dev-java-inventory.json` (the read-only inventory of the
`_dev` tree), assigns each asset to a catalog ficha (`java-se`, `java-ee`,
`javafx`), derives the display version/variant/year, and maps directories to
the ZIP packages built in `_dev-stage/02-java/_packages/`.

Output: ops/reports/java-upload-manifest.json — one row per uploadable file.
Nothing in `_dev` is modified.
"""

from __future__ import annotations

import json
import os
import zipfile
from datetime import datetime, timezone

REPO = "/mnt/thoth/projects/software-tools"
INVENTORY = os.path.join(REPO, "ops/reports/dev-java-inventory.json")
OUT = os.path.join(REPO, "ops/reports/java-upload-manifest.json")
STAGE = "/mnt/thoth/incoming/_dev-stage/02-java/_packages"

# Directory assets -> deterministic ZIP package (name, source subdir inside zip).
ZIP_MAP = {
    "_java/jdk-11.0.12.7-hotspot": "jdk-11.0.12.7-hotspot-windows-x64-tree.zip",
    "_java/javafx-samples-2.2.21": "javafx-samples-2.2.21-tree.zip",
    "_java/javaee-5_0-fr-spec": "javaee-5_0-fr-spec.zip",
    "_Servers/jee/GlassFishV41/jdk1.8.0_77": "jdk-8u77-windows-amd64-glassfish-tree.zip",
}

YEAR = {
    "1.4.1_02": 2002, "1.4.2_04": 2003, "1.4.2_05": 2004,
    "1.5.0": 2004, "1.5.0_05": 2005, "1.5.0_06": 2005, "1.5.0_07": 2006,
    "1.5.0_10": 2006, "1.5.0_16": 2008,
    "6": 2006, "6u3": 2007, "6u7": 2008, "6u10": 2008, "6u12": 2009,
    "6u13": 2009, "6u14": 2009, "6u17": 2009,
    "7ga-b147": 2011, "7u2": 2011, "7u4": 2012, "7u5": 2012, "7u11": 2013,
    "7u21": 2013, "7u45": 2013, "7u67": 2014, "7u75": 2015, "7u80": 2015,
    "8ga-b0": 2014, "8u20": 2014, "8u25": 2014, "8u31": 2015, "8u40": 2015,
    "8u60": 2015, "8u72": 2016, "8u77": 2016, "8u111": 2016, "8u144": 2017,
    "8u221": 2019, "8u222b10": 2019, "8u261": 2020, "8u291": 2021,
    "8u402b06": 2024,
    "10.0.2": 2018, "11.0.12+7": 2021, "11.0.22+7": 2024,
    "17.0.10+7": 2024, "21.0.2+13": 2024,
    "1.0.1_02": 2002,
    "1.4 (2005Q1)": 2005, "5.0": 2006, "5": 2005, "5u1": 2006, "5.08": 2006,
    "7": 2013,
    "2.1.1": 2012, "2.2.21": 2014, "0": 2013,
}

LICENSE = {
    "java-se": "Sun/Oracle: licencia original de la época (software propietario). Archivo personal.",
    "openjdk": "OpenJDK: GPLv2 con Classpath Exception.",
    "java-ee": "Sun/Oracle: licencia original de la época (software propietario). Archivo personal.",
    "javafx": "Sun/Oracle: licencia original; la línea moderna es OpenJFX (GPLv2+CE).",
}


def load(path: str):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def year_of(raw: str) -> int:
    return YEAR.get(raw, 0)


def display_version(a: dict) -> tuple[str, str]:
    """Return (version label for the site, product note variant suffix)."""
    raw = a["version"]
    product = a["product"]
    family = a["family"]
    kind = a["kind"]

    if family == "Java Web Start":
        return f"Java Web Start {raw}", ""

    if family == "Java EE":
        if product == "J2EE SDK":
            return f"J2EE {raw}", ""
        if product == "Java Application Platform SDK":
            return "Java EE 5 SDK", ""
        if product == "Java EE SDK":
            return f"Java EE {raw}", ""
        if product == "Java Enterprise System":
            return f"Java ES {raw}", ""
        if product == "Java EE 5 spec":
            return "Java EE 5", ""
        return f"Java EE {raw}", ""

    if family == "JavaFX":
        if raw == "0":
            return "JavaFX (sin versión)", ""
        return f"JavaFX {raw}", ""

    # Java SE
    if product == "JDK docs":
        base = raw
        if base == "1.5.0":
            base = "5"
        return f"JDK {base} docs", ""
    if kind == "demos":
        if raw == "8ga-b0":
            return "JDK 8 GA", ""
        if raw == "8u72":
            return "JDK 8u72", ""
        return f"JDK {raw}", ""
    if product.startswith("OpenJDK"):
        clean = raw
        if "ga-b" in clean:
            clean = clean.split("ga-b")[0] + " GA"
        if "b" in clean and "u" in clean:
            clean = clean.split("b")[0]
        clean = clean.split("+")[0]
        return f"OpenJDK {clean}", ""
    # Sun/Oracle JDK line
    if raw == "7ga-b147":
        return "JDK 7 GA", ""
    if raw == "8ga-b0":
        return "JDK 8 GA", ""
    if raw.startswith("1.5.0_"):
        return f"JDK 5u{int(raw.split('_')[1])}", ""
    if raw == "1.5.0":
        return "JDK 5", ""
    return f"JDK {raw}", ""


def variant_of(a: dict) -> str:
    kind = a["kind"]
    osname, arch = a["os"], a["arch"]
    product, notes = a["product"], a["notes"]
    path = a["path"]

    if kind == "docs":
        return "Documentación"
    if kind == "spec":
        return "Especificación (XSD + PDF)"

    # --- Java EE ---------------------------------------------------------
    if product == "J2EE SDK":
        return "Windows x86 (2005Q1)"
    if product == "Java Application Platform SDK":
        return "Windows x86 (5.08, sin JDK)"
    if product == "Java EE 5 spec":
        return "Especificación (XSD + PDF)"
    if product == "Java EE SDK":
        return "Windows x64 (con JDK 7)" if "jdk7" in path else "Windows x86 (sin JDK)"
    if product == "Java Enterprise System":
        if a["version"] == "5u1":
            return "Solaris x86 (5u1)"
        return "Windows x86 (GA)"

    # --- JavaFX ----------------------------------------------------------
    if product == "JavaFX Runtime":
        return "Runtime Windows x64"
    if product == "JavaFX SDK":
        return "SDK Windows x64"
    if product == "JavaFX Samples":
        if a["is_dir"]:
            return "Samples (árbol multiplataforma)"
        if osname == "macOS":
            return "Samples macOS universal"
        return "Samples Windows"
    if product == "JavaFX App Dev Solutions":
        return "Samples (App Dev Solutions)"

    base = f"{osname} {arch}".strip()
    if osname == "—":
        base = ""

    if path.startswith("_ide/Sun ONE Studio"):
        return "Windows i586 (Sun ONE Studio 5)"
    if path.startswith("_Servers/weblogic/WL/jdk-8u72-linux-x64-demos"):
        return "Demos — Linux x64 (rpm)"
    if path.startswith("_Servers/weblogic/WL/jdk-8u72-linux-x64"):
        return "Linux x64 (rpm)"
    if path.startswith("_Servers/jee/GlassFishV41/jdk1.8.0_77"):
        return "Windows amd64 (árbol, GlassFish 4.1)"

    if kind == "demos":
        return f"Demos — {base}"
    if kind == "tree":
        if "jdk-11" in path:
            return "Windows x64 (árbol)"
        if "javafx-samples" in path:
            return "Samples (árbol multiplataforma)"
        return f"{base} (árbol)"

    suffix = ""
    if "NetBeans" in product:
        nb = notes.split("incluye ")[-1] if "incluye " in notes else ""
        suffix = f" (con {nb})" if nb else " (con NetBeans)"
    if product.startswith("Sun JDK + JavaFX"):
        jfx = notes.split("incluye ")[-1] if "incluye " in notes else ""
        suffix = f" (con {jfx})" if jfx else " (con JavaFX)"
    if "glassfish" in notes.lower():
        suffix = " (árbol, GlassFish 4.1)"

    if "OpenJDK" in product:
        if a["version"].startswith("11.0.12"):
            return "Windows x64 (MSI)" if a["kind"] == "installer" else "Windows x64 (árbol)"
        part = "JRE" if "jre" in os.path.basename(path).lower() else "JDK"
        return f"{part} Windows x64 (ZIP)"

    if product == "Oracle/Sun JRE":
        return f"JRE {base}" if base else "JRE"
    if product == "Oracle/Sun JDK" and "jre-" in os.path.basename(path).lower():
        return f"JRE {base}" if base else "JRE"

    return f"{base}{suffix}" if base else suffix.strip(" ()")


def main() -> int:
    inv = load(INVENTORY)
    os.makedirs(STAGE, exist_ok=True)

    items = []
    for a in inv["assets"]:
        slug = {"Java SE": "java-se", "Java EE": "java-ee", "JavaFX": "javafx",
                "Java Web Start": "java-se"}[a["family"]]
        src = os.path.join("/mnt/thoth/incoming/_dev", a["path"])
        if a["is_dir"]:
            zip_name = ZIP_MAP[a["path"]]
            zip_path = os.path.join(STAGE, zip_name)
            if not os.path.exists(zip_path):
                with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED,
                                     compresslevel=1) as zf:
                    root_name = os.path.basename(a["path"])
                    for base, _dirs, files in os.walk(src):
                        for name in files:
                            fp = os.path.join(base, name)
                            rel = os.path.relpath(fp, src)
                            zf.write(fp, os.path.join(root_name, rel))
            upload_path = zip_path
            upload_name = zip_name
            upload_bytes = os.path.getsize(zip_path)
            upload_sha = file_sha(zip_path)
            source_note = f"árbol comprimido desde {a['path']}"
        else:
            upload_path = src
            upload_name = os.path.basename(src)
            upload_bytes = a["bytes"]
            upload_sha = a["sha256"]
            source_note = a["path"]

        version, vsuffix = display_version(a)
        variant = variant_of(a)
        if vsuffix:
            variant = variant + vsuffix
        lic = LICENSE["openjdk"] if "OpenJDK" in a["product"] else (
            LICENSE["javafx"] if a["family"] == "JavaFX" else
            (LICENSE["java-ee"] if a["family"] == "Java EE" else LICENSE["java-se"]))
        items.append({
            "slug": slug,
            "filename": upload_name,
            "source": source_note,
            "source_sha256": a["sha256"],
            "bytes": upload_bytes,
            "sha256": upload_sha,
            "version": version,
            "variant": variant,
            "year": year_of(a["version"]),
            "license": lic,
            "visibility": "clave",
            "inventory_path": a["path"],
        })

    items.sort(key=lambda x: (x["slug"], x["version"], x["filename"]))
    total = sum(i["bytes"] for i in items)
    out = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "count": len(items),
        "total_bytes": total,
        "total_human": f"{total / 1_000_000_000:.2f} GB",
        "items": items,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)
    print(f"items: {len(items)}  total: {out['total_human']}")
    for i in items:
        print(f"{i['slug']:<8} {i['version']:<22} {i['variant']:<48} {i['bytes']/1e6:>8.1f} MB  {i['filename']}")
    return 0


def file_sha(path: str) -> str:
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(8 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


if __name__ == "__main__":
    raise SystemExit(main())
