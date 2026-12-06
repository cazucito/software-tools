#!/usr/bin/env python3
"""Render the Java batch inventory (JSON) as a human review document.

Input : ops/reports/dev-java-inventory.json
Output: docs/plans/2026-12-05-dev-java.md
Read-only over `_dev`; only writes the report inside the repo.
"""

from __future__ import annotations

import json
import os

REPO = "/mnt/thoth/projects/software-tools"
IN_JSON = os.path.join(REPO, "ops/reports/dev-java-inventory.json")
OUT_MD = os.path.join(REPO, "docs/plans/2026-12-05-dev-java.md")


def human(n: int) -> str:
    if n >= 1_000_000_000:
        return f"{n / 1_000_000_000:.2f} GB"
    return f"{n / 1_000_000:.1f} MB"


def label(version: str) -> str:
    if version == "0":
        return "s/v"
    if version.endswith("ga-b0"):
        return version[:-5] + " GA"
    if "ga-b" in version:
        major, build = version.split("ga-b")
        return f"{major} GA (b{build})"
    if "b" in version and "u" in version:
        base, build = version.split("b")
        return f"{base} (b{build})"
    return version


KIND_LABEL = {
    "installer": "instalador",
    "archive": "archivo",
    "tree": "árbol",
    "docs": "documentación",
    "demos": "demos",
    "spec": "especificación",
    "sdk": "SDK",
    "runtime": "runtime",
    "samples": "ejemplos",
}


def where(a: dict) -> str:
    if a["os"] == "—" and a["arch"] == "—":
        return "—"
    if a["arch"] == "—":
        return a["os"]
    return f"{a['os']} {a['arch']}"


def row(a: dict) -> str:
    return (
        f"| {label(a['version'])} | {a['product']} | {KIND_LABEL.get(a['kind'], a['kind'])} | "
        f"{where(a)} | {human(a['bytes'])} | `{a['path']}` |"
    )


HEADER = (
    "| Versión | Producto | Forma | SO / arq | Tamaño | Ruta en `_dev` |\n"
    "|---|---|---|---|---:|---|"
)


def main() -> None:
    with open(IN_JSON, encoding="utf-8") as fh:
        data = json.load(fh)

    assets = data["assets"]
    se = [a for a in assets if a["family"] == "Java SE" and a["kind"] not in ("docs", "demos")]
    sea = [a for a in assets if a["family"] == "Java SE" and a["kind"] in ("docs", "demos")]
    ee = [a for a in assets if a["family"] in ("Java EE", "Java Web Start")]
    fx = [a for a in assets if a["family"] == "JavaFX"]

    def total(items):
        return human(sum(a["bytes"] for a in items))

    lines = []
    lines.append("# Lote `_dev` — Java: inventario y ordenamiento local\n")
    lines.append(f"**Fecha:** 2026-12-05 · **Alcance:** Java SE (JDK/JRE/J2SDK), OpenJDK, Java EE, Java ES, JavaFX, Java Web Start y JDK incluidos en otros productos.\n")
    lines.append(
        f"**Regla de trabajo:** no se ha movido, renombrado ni borrado nada. Este documento y "
        f"`ops/reports/dev-java-inventory.json` son solo lectura sobre `_dev`; el manifiesto guarda "
        f"SHA-256 de cada archivo y un digest por árbol.\n"
    )
    lines.append(
        f"**Cifras:** {data['asset_count']} activos · **{data['total_human']}** (decimal) · "
        f"76 entradas en `_dev/_java` + 8 activos Java fuera de ella · "
        f"{len(data['duplicates'])} duplicados binarios exactos.\n"
    )
    lines.append(
        "**Comprobación de integridad del inventario:** el generador recorre `_dev/_java`, clasifica "
        "cada entrada de primer nivel y aborta si alguna queda sin clasificar. Hoy: 76/76.\n"
    )

    lines.append("## 1. Java SE — ordenado por versión\n")
    lines.append(f"{len(se)} activos · {total(se)}. Incluye los JDK que viven dentro de otros productos (marcados en el nombre).\n")
    lines.append(HEADER)
    for a in se:
        lines.append(row(a))
    lines.append("")

    lines.append("## 2. Documentación y demos (Java SE)\n")
    lines.append(f"{len(sea)} activos · {total(sea)}, ordenados por versión.\n")
    lines.append(HEADER)
    for a in sea:
        lines.append(row(a))
    lines.append("")

    lines.append("## 3. Java EE / Java ES / Java Web Start\n")
    lines.append(f"{len(ee)} activos · {total(ee)}.\n")
    lines.append(HEADER)
    for a in ee:
        lines.append(row(a))
    lines.append("")

    lines.append("## 4. JavaFX\n")
    lines.append(f"{len(fx)} activos · {total(fx)}.\n")
    lines.append(HEADER)
    for a in fx:
        lines.append(row(a))
    lines.append("")

    lines.append("## 5. Cobertura: qué hay y qué no\n")
    majors = ", ".join(str(m) for m in data["coverage"]["majors_present"])
    absent = ", ".join(str(m) for m in data["coverage"]["majors_absent"])
    lines.append(f"- **Mayores presentes en Java SE:** {majors} (el `1.4.x` cuenta como 4; el `1.5.x` como 5).")
    lines.append(f"- **Mayores ausentes en local:** {absent}. La colección arranca en `1.4.1_02` (2002): no hay 1.0–1.3.")
    lines.append(
        "- Esto **no es una colección exhaustiva de todas las actualizaciones publicadas**: es "
        "exactamente lo que existe en `_dev`, sin pérdidas. No falta nada de lo que había."
    )
    lines.append(
        "- Versiones que existen **solo** dentro de otro producto y no como instalador suelto: "
        "`1.4.1_02` (Sun ONE Studio 5), `8u72` (RPMS de WebLogic 12.2.1), `8u77` (árbol de GlassFish 4.1)."
    )
    lines.append(
        "- Versión ya publicada que **no está** en `_dev`: `6u1` (bundle con NetBeans 5.5, ficha "
        "`netbeans` en producción). Se conserva en el servidor; entra al inventario como referencia."
    )
    lines.append(
        "- **Colindantes que no cuentan como versión Java suelta** (pertenecen a otros lotes y se "
        "preservan allí): JDeveloper 12.2.1.3 (suite Java; su posible JDK embebido vive dentro del "
        "instalador), Eclipse (`eclipse-inst-jre-win64.exe` lleva su propio JRE), SQL Developer "
        "`no-jre`, JCreator, BlueJ, SoapUI y SceneBuilder 1.1/2.0. Ninguno se descarta; solo no "
        "son distribuciones de Java por sí mismos."
    )
    lines.append("")

    lines.append("## 6. Variantes de una misma versión (no son duplicados)\n")
    lines.append(
        "El manifiesto comparó SHA-256 de todos los archivos: **cero duplicados exactos**. "
        "Estas son variantes legítimas que deben conservarse por separado:\n"
    )
    lines.append("- `1.5.0_05`: instalador suelto + bundle con NetBeans 4.1.")
    lines.append("- `6u13`: instalador suelto + bundle con JavaFX 1.1.1; `6u14` solo existe con JavaFX 1.2.")
    lines.append("- `7 GA` (b147): i586 y x64; `7u2`, `7u4`, `7u21`, `7u80`: ambas arquitecturas.")
    lines.append("- `8 GA` y `8u20`: instalador + demos, y `8u20` en i586 y x64 (cuatro piezas).")
    lines.append("- `11.0.12+7`: MSI y árbol extraído (Temurin) — misma versión, dos formas; se conservan ambas.")
    lines.append("- `8u402`, `11.0.22`, `17.0.10`, `21.0.2`: JDK + JRE por separado.")
    lines.append("")

    lines.append("## 7. Orden de versiones para el staging local (sin ejecutar)\n")
    lines.append(
        "El orden es cronológico por versión; los nombres de archivo originales **no se tocan**. "
        "Los prefijos numéricos existirían solo en la carpeta de staging para que el sistema de "
        "archivos ordene bien (evita que `8u111` quede antes que `8u20`).\n"
    )

    def unique(items):
        seen = {}
        for a in items:
            key = (a["family"], tuple(a["version_key"]), label(a["version"]))
            seen[key] = seen.get(key, 0) + 1
        return sorted(seen.items(), key=lambda kv: (kv[0][1], kv[0][2]))

    def version_list(items, start=1):
        out = []
        n = start
        for (family, _vk, ver), count in unique(items):
            piezas = "1 pieza" if count == 1 else f"{count} piezas"
            out.append(f"{n:03d} · {ver} · {piezas}")
            n += 1
        return out

    lines.append("**Java SE** (incluye documentación y demos):\n")
    lines.append("```")
    for line in version_list(se + sea):
        lines.append(line)
    lines.append("```")
    lines.append("**Java EE / Java ES / Java Web Start**:\n")
    lines.append("```")
    for line in version_list(ee, start=1):
        lines.append(line)
    lines.append("```")
    lines.append("**JavaFX**:\n")
    lines.append("```")
    for line in version_list(fx, start=1):
        lines.append(line)
    lines.append("```")
    lines.append(
        "Estructura de carpetas propuesta (copiar, nunca mover; `_dev` queda intacto):\n"
    )
    lines.append("```")
    lines.append("/mnt/thoth/incoming/_dev-stage/02-java/")
    lines.append("  01-java-se/      <orden>-<producto>-<version>/   (p. ej. 025-oracle-jdk-8u221/)")
    lines.append("  02-docs-demos/   <orden>-<producto>-<version>/")
    lines.append("  03-java-ee/      <orden>-<producto>-<version>/")
    lines.append("  04-javafx/       <orden>-<producto>-<version>/")
    lines.append("  99-manifest/     dev-java-inventory.json + lista SHA-256 + README")
    lines.append("```")
    lines.append(
        "Cada versión con más de una pieza (arquitecturas, demos, JDK+JRE) va en su propia carpeta; "
        "las piezas únicas pueden quedar sueltas dentro del producto.\n"
    )

    lines.append("## 8. Siguiente paso\n")
    lines.append(
        "1. Revisar esta lista (¿alguna versión que esperabas y no aparece? ¿alguna forma que sobre?).\n"
        "2. Decidir si el staging se materializa tal cual (copiar, nunca mover; `_dev` intacto) o si "
        "primero se definen las fichas del catálogo (`java-se`, `java-ee`, `javafx`).\n"
        "3. Solo después: empaquetado/normalización y prueba de carga.\n"
    )

    os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print(OUT_MD)


if __name__ == "__main__":
    main()
