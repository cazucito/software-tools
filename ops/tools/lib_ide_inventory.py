#!/usr/bin/env python3
"""Read-only inventory of the _lib and _ide folders of /mnt/thoth/incoming/_dev.

Emits ops/reports/lib-ide-assets.json: one row per file with size and sha256,
plus a `sensitive` list (educationz folders, release DIZ/NFO) and `notes` for
entries that are not publishable artifacts as-is (macOS alias, personal
settings, zip that must be rebuilt without a keygen).
"""
import hashlib
import json
import os
import zipfile

DEV = "/mnt/thoth/incoming/_dev"
OUT = "/mnt/thoth/projects/software-tools/ops/reports/lib-ide-assets.json"

# Paths (relative to the batch root) that never leave the originals.
SENSITIVE_DIRS = [
    "_ide/Borland Together Architect v1.0/educationz",
    "_ide/Enterprise.Architect.v6.1.791/educationz",
]
SENSITIVE_FILES = [
    "_ide/Sun ONE Studio 5/file_id.diz",
    "_ide/Sun ONE Studio 5/s1s5u1se-win-en.exe.info",
]
# Zip that embeds a keygen + release DIZ; a cleaned copy is published instead.
REPACK = {"_ide/JCreator/JCreatorPro25.zip": ["KEY.exe", "file_id.diz"]}


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    rows = []
    sensitive = []
    notes = []
    for top, items in (("_lib", sorted(os.listdir(f"{DEV}/_lib"))),
                       ("_ide", sorted(os.listdir(f"{DEV}/_ide")))):
        for name in items:
            rel = f"{top}/{name}"
            path = f"{DEV}/{rel}"
            if os.path.isfile(path):
                rows.append({"path": rel, "kind": "file", "bytes": os.path.getsize(path),
                             "sha256": sha256(path)})
            else:
                for dp, dn, fn in os.walk(path):
                    for f in sorted(fn):
                        p = os.path.join(dp, f)
                        r = os.path.relpath(p, DEV)
                        entry = {"path": r, "kind": "file", "bytes": os.path.getsize(p),
                                 "sha256": sha256(p)}
                        if any(r.startswith(d + "/") or r == d for d in SENSITIVE_DIRS):
                            entry["sensitive"] = "educationz"
                            sensitive.append(r)
                            continue
                        if r in SENSITIVE_FILES:
                            entry["sensitive"] = "diz-nfo"
                            sensitive.append(r)
                            continue
                        if r in REPACK:
                            try:
                                with zipfile.ZipFile(p) as z:
                                    names = z.namelist()
                            except zipfile.BadZipFile:
                                names = []
                            if any(n in REPACK[r] for n in names):
                                entry["needs_repack"] = True
                                notes.append({"path": r, "note": "zip con KEY.exe/file_id.diz: se publica una copia limpia"})
                        rows.append(entry)
    data = {"root": DEV, "scope": ["_lib", "_ide"], "assets": rows,
            "sensitive": sensitive, "notes": notes,
            "total_bytes": sum(r["bytes"] for r in rows)}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    print("assets:", len(rows), "bytes:", data["total_bytes"],
          "sensitive:", len(sensitive), "notes:", len(notes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
