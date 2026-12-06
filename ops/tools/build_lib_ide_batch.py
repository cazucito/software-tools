#!/usr/bin/env python3
"""Build the _lib/_ide batch: fichas, taxonomy and upload manifest.

- writes one ficha per new product (refuses to overwrite an existing file);
- appends a "La copia conservada" section to the existing fichas that receive
  artifacts (atom, eclipse, visual-studio);
- adds the new families and tools to content/taxonomy.json with textual,
  format-preserving edits;
- emits ops/reports/lib-ide-upload-manifest.json with one row per artifact,
  including size and sha256 of the exact bytes to publish.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_ide_products import NEW, EXISTING  # noqa: E402

REPO = "/mnt/thoth/projects/software-tools"
DEV = "/mnt/thoth/incoming/_dev"
STAGE = "/mnt/thoth/incoming/_dev-stage/03-lib-ide"
TOOLS = os.path.join(REPO, "content/tools")
MANIFEST = os.path.join(REPO, "ops/reports/lib-ide-upload-manifest.json")

MEDIA = {".zip": "application/zip", ".exe": "application/x-msdownload",
         ".msi": "application/x-msi", ".iso": "application/x-iso9660-image",
         ".sh": "application/x-sh", ".bin": "application/octet-stream"}


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_ficha(p: dict) -> None:
    path = os.path.join(TOOLS, p["slug"] + ".md")
    if os.path.exists(path):
        raise SystemExit(f"ficha exists, refusing to overwrite: {path}")
    related = p.get("related") or []
    fm = [
        "---",
        f'name: "{p["name"]}"',
        f'slug: "{p["slug"]}"',
        f'year: {p["year"]}',
        f'category: "{p["category"]}"',
        "tags: [" + ", ".join(f'"{t}"' for t in p["tags"]) + "]",
        'context: "' + p["context"].replace('"', '\\"') + '"',
        "usedUntil: null",
        "successor: null",
        "successorSlug: null",
        "related: [" + ", ".join(f'"{r}"' for r in related) + "]",
        "published: true",
        "---",
        "",
        p["body"],
        "",
    ]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(fm))
    print("ficha", p["slug"])


def patch_existing() -> None:
    notes = {
        "atom": ("AtomSetup-x64.exe", "1.29.0", 2018),
        "visual-studio": ("VS2012_ULT_esn.iso", "2012 Ultimate (español)", 2012),
        "eclipse": ("eclipse-inst-jre-win64.exe y eclipse-jee-galileo-win32.zip",
                     "Installer 2021-06 y Galileo 3.5", 2009),
    }
    for slug, (name, version, year) in notes.items():
        path = os.path.join(TOOLS, slug + ".md")
        text = open(path, encoding="utf-8").read()
        if "## La copia conservada" in text:
            continue
        if not text.endswith("\n"):
            text += "\n"
        text += ("\n## La copia conservada\n\n"
                 f"Se conserva **{name}** ({version}, {year}) — disponible en las descargas de esta ficha.\n")
        open(path, "w", encoding="utf-8").write(text)
        print("patched", slug)


def patch_taxonomy() -> None:
    path = os.path.join(REPO, "content/taxonomy.json")
    text = open(path, encoding="utf-8").read()
    edits = [
        ('"slug": "diseno-web", "label": "Diseño web", "tools": ["xara-webstyle"]',
         '"slug": "diseno-web", "label": "Diseño web", "tools": ["xara-webstyle", "nvu"]'),
        ('"slug": "java", "label": "Java", "tools": ["jd-gui"]',
         '"slug": "java", "label": "Java", "tools": ["jd-gui", "jakarta-struts"]'),
        ('      {"slug": "documentacion", "label": "Documentación", "tools": ["helpy"]}\n    ],',
         '      {"slug": "documentacion", "label": "Documentación", "tools": ["helpy"]},\n'
         '      {"slug": "modelado-uml", "label": "Modelado UML",\n'
         '       "tools": ["magicdraw", "enterprise-architect", "together-architect", "fujaba", "poseidon", "visual-paradigm"]},\n'
         '      {"slug": "pruebas-de-software", "label": "Pruebas de software", "tools": ["soapui"]},\n'
         '      {"slug": "procesos", "label": "Procesos (BPM)", "tools": ["savvion-process-modeler"]},\n'
         '      {"slug": "controladores", "label": "Controladores", "tools": ["bluetooth-suite"]},\n'
         '      {"slug": "interfaces-graficas", "label": "Interfaces gráficas", "tools": ["scene-builder", "abagui-builder"]}\n'
         '    ],'),
        ('      {"slug": "escritura-cientifica", "label": "Escritura científica", "tools": ["chi-writer", "latex"]}\n    ],',
         '      {"slug": "escritura-cientifica", "label": "Escritura científica", "tools": ["chi-writer", "latex"]},\n'
         '      {"slug": "ides-java", "label": "IDEs Java",\n'
         '       "tools": ["bluej", "jcreator", "jdeveloper", "sun-one-studio", "forte-for-java", "sun-java-studio-creator", "oepe", "spring-tool-suite"]}\n'
         '    ],'),
    ]
    for old, new in edits:
        if text.count(old) != 1:
            raise SystemExit(f"taxonomy anchor not unique/found: {old[:60]}... ({text.count(old)})")
        text = text.replace(old, new)
    open(path, "w", encoding="utf-8").write(text)
    print("taxonomy patched")


def reciprocal() -> None:
    """Make every `related` edge bidirectional (verify_parity requires it)."""
    import re
    edges = []
    for p in NEW:
        for r in p.get("related") or []:
            edges.append((p["slug"], r))
    for src, dst in edges:
        path = os.path.join(TOOLS, dst + ".md")
        if not os.path.exists(path):
            raise SystemExit(f"related target has no ficha: {dst}")
        text = open(path, encoding="utf-8").read()
        m = re.search(r"^related: \[([^\]]*)\]$", text, re.M)
        if not m:
            raise SystemExit(f"{dst}: no related field")
        current = [x.strip().strip('"') for x in m.group(1).split(",") if x.strip()]
        if src in current:
            continue
        current.append(src)
        new_line = "related: [" + ", ".join(f'"{x}"' for x in current) + "]"
        text = text[:m.start()] + new_line + text[m.end():]
        open(path, "w", encoding="utf-8").write(text)
        print("back-link", dst, "->", src)


def build_manifest() -> None:
    items = []
    for p in NEW:
        for local_rel, remote, version, variant, year, lic in p["assets"]:
            local = local_rel if local_rel.startswith("/") else os.path.join(DEV, local_rel)
            if local_rel.startswith("_ide/Fujaba"):
                local = os.path.join(STAGE, "fujaba-toolsuite-4.3.1-tree.zip")
            if local_rel.startswith("_ide/JCreator/JCreatorPro25.zip"):
                local = os.path.join(STAGE, "jcreator-pro-2.5.zip")
            if not os.path.isfile(local):
                raise SystemExit(f"missing local: {local}")
            items.append({
                "slug": p["slug"], "filename": remote, "source": local_rel, "local": local,
                "bytes": os.path.getsize(local), "sha256": sha256(local),
                "version": version, "variant": variant, "year": year,
                "license": lic, "visibility": "clave",
                "media_type": MEDIA.get(os.path.splitext(remote)[1].lower(), "application/octet-stream"),
            })
    for slug, assets in EXISTING.items():
        for local_rel, remote, version, variant, year, lic in assets:
            local = os.path.join(DEV, local_rel)
            if not os.path.isfile(local):
                raise SystemExit(f"missing local: {local}")
            items.append({
                "slug": slug, "filename": remote, "source": local_rel, "local": local,
                "bytes": os.path.getsize(local), "sha256": sha256(local),
                "version": version, "variant": variant, "year": year,
                "license": lic, "visibility": "clave",
                "media_type": MEDIA.get(os.path.splitext(remote)[1].lower(), "application/octet-stream"),
            })
    data = {"generated": "2026-12-06", "items": items}
    with open(MANIFEST, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    print("manifest:", len(items), "files", sum(i["bytes"] for i in items), "bytes")


def main() -> int:
    for p in NEW:
        write_ficha(p)
    patch_existing()
    reciprocal()
    patch_taxonomy()
    build_manifest()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
