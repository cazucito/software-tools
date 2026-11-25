#!/usr/bin/env python3
"""Emite y verifica registros Variorum para los artefactos que publica este archivo.

Un registro Variorum es un sidecar JSON que identifica un artefacto por el
sha256 de sus bytes. La especificación vive en https://github.com/kaelaxiom/variorum;
este script es la implementación del proyecto y no depende de nada fuera de la
biblioteca estándar.

Regla que el script hace imposible de romper: el digest SIEMPRE se calcula del
archivo. No existe ninguna opción para pasar un digest, porque copiar el sha256
que ya guarda el panel de descargas convertiría una afirmación en una repetidera.

Uso:
  python3 ops/tools/variorum_record.py stamp <archivo> [opciones]
  python3 ops/tools/variorum_record.py check <registro.json> [--artifact <archivo>]

Opciones de stamp:
  --scheme-name NOMBRE     nombre del esquema (por defecto: custom)
  --version ETIQUETA       etiqueta de versión tal cual la usa el archivo;
                           sin esta opción el registro declara {"name": "none"}
  --authority URI          URI que define el esquema
  --name NOMBRE            nombre del artefacto (por defecto: el del archivo)
  --media-type TIPO        media type (por defecto: deducido de la extensión)
  --producer-name NOMBRE   quién creó el registro (por defecto: software-tools)
  --producer-kind TIPO     human | organization | software (por defecto: software)
  --software-name NOMBRE   software que emitió el registro (por defecto: este script)
  --software-version VER   versión de ese software
  --conformance LISTA      clases declaradas, separadas por comas (p. ej. core)
  --out-dir DIR            directorio de salida (por defecto: ops/records)
  --force                  sobrescribe un registro existente distinto

Salidas: 0 correcto · 1 discrepancia · 2 error de uso.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

SPEC_VERSION = "0.1"
TOOL_VERSION = "1.0.0"
DEFAULT_OUT_DIR = Path(__file__).resolve().parent.parent / "records"
CLASSES = ("core", "lineage", "recipe", "attestation")


def file_digest(path: Path) -> str:
    """sha256 del archivo, en hex, leído por bloques."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def record_id(digest: str) -> str:
    """El id se deriva del digest (ID-7, ID-8): nunca se elige."""
    return f"urn:variorum:sha256:{digest}"


def now_timestamp() -> str:
    """Hora local en RFC 3339 con offset explícito (CORE-5, CORE-6)."""
    return datetime.now().astimezone().isoformat(timespec="seconds")


def backed_classes(record: dict[str, Any]) -> list[str]:
    """Clases que el registro emitido realmente respalda (CON-6)."""
    supported = ["core"]
    for name in ("lineage", "recipe", "attestation"):
        if name in record:
            supported.append(name)
    return supported


def build_record(arguments: argparse.Namespace, artifact: Path) -> dict[str, Any]:
    digest = file_digest(artifact)
    media_type = arguments.media_type or mimetypes.guess_type(artifact.name)[0] \
        or "application/octet-stream"

    scheme: dict[str, Any] = {"name": arguments.scheme_name}
    if arguments.version:
        scheme["version"] = arguments.version
    else:
        scheme["name"] = "none"
    if arguments.authority:
        scheme["authority"] = arguments.authority

    record: dict[str, Any] = {
        "variorum": SPEC_VERSION,
        "id": record_id(digest),
        "artifact": {
            "digest": f"sha256:{digest}",
            "size": artifact.stat().st_size,
            "mediaType": media_type,
            "name": arguments.name or artifact.name,
        },
        "scheme": scheme,
        "created": now_timestamp(),
        "producer": {
            "name": arguments.producer_name,
            "kind": arguments.producer_kind,
        },
    }
    if arguments.producer_kind == "software":
        record["producer"]["software"] = {
            "name": arguments.software_name,
            "version": arguments.software_version,
        }

    if arguments.conformance:
        declared = [name.strip() for name in arguments.conformance.split(",") if name.strip()]
        unknown = [name for name in declared if name not in CLASSES]
        if unknown:
            raise SystemExit(f"clase desconocida en --conformance: {', '.join(unknown)}")
        unbacked = [name for name in declared if name not in backed_classes(record)]
        if unbacked:
            raise SystemExit(
                "el registro no lleva el miembro de la clase declarada: "
                + ", ".join(unbacked)
                + " (una declaración que no se puede comprobar no se escribe)"
            )
        record["extensions"] = {"variorum:conformance": declared}
    return record


def command_stamp(arguments: argparse.Namespace) -> int:
    artifact = Path(arguments.artifact)
    if not artifact.is_file():
        raise SystemExit(f"{artifact}: no es un archivo")

    record = build_record(arguments, artifact)
    out_dir = Path(arguments.out_dir) if arguments.out_dir else DEFAULT_OUT_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{record['artifact']['digest'][7:19]}.variorum.json"

    payload = json.dumps(record, indent=2, ensure_ascii=False) + "\n"
    if target.exists() and target.read_text(encoding="utf-8") != payload and not arguments.force:
        raise SystemExit(
            f"{target}: ya existe un registro distinto para estos bytes "
            "(¿created o producer cambiaron? usa --force para reemplazarlo)"
        )
    target.write_text(payload, encoding="utf-8")
    print(target)
    print(f"id      {record['id']}")
    print(f"tamaño  {record['artifact']['size']} B · {record['artifact']['mediaType']}")
    return 0


def command_check(arguments: argparse.Namespace) -> int:
    record_path = Path(arguments.record)
    record = json.loads(record_path.read_text(encoding="utf-8"))

    problems: list[str] = []
    digest = str(record.get("artifact", {}).get("digest", ""))
    expected_id = record_id(digest[7:]) if digest.startswith("sha256:") else ""
    if record.get("id") != expected_id:
        problems.append(f"id no derivado del digest: {record.get('id')!r} != {expected_id!r}")

    if arguments.artifact:
        artifact = Path(arguments.artifact)
        if not artifact.is_file():
            raise SystemExit(f"{artifact}: no es un archivo")
        actual = f"sha256:{file_digest(artifact)}"
        if actual != digest:
            problems.append(f"digest distinto: el registro dice {digest}, el archivo da {actual}")
        size = record.get("artifact", {}).get("size")
        if size != artifact.stat().st_size:
            problems.append(
                f"tamaño distinto: el registro dice {size}, el archivo tiene {artifact.stat().st_size}"
            )

    if problems:
        for problem in problems:
            print(f"FALLA {record_path}: {problem}", file=sys.stderr)
        return 1

    scope = "digest y tamaño del archivo" if arguments.artifact else "coherencia interna del registro"
    print(f"OK    {record_path}: {scope}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Emite y verifica registros Variorum (artefacto → sidecar JSON).")
    subparsers = parser.add_subparsers(dest="command", required=True)

    stamp = subparsers.add_parser("stamp", help="crea el registro de un archivo")
    stamp.add_argument("artifact")
    stamp.add_argument("--scheme-name", default="custom")
    stamp.add_argument("--version")
    stamp.add_argument("--authority")
    stamp.add_argument("--name")
    stamp.add_argument("--media-type")
    stamp.add_argument("--producer-name", default="software-tools")
    stamp.add_argument("--producer-kind", default="software",
                       choices=("human", "organization", "software"))
    stamp.add_argument("--software-name", default="ops/tools/variorum_record.py")
    stamp.add_argument("--software-version", default=TOOL_VERSION)
    stamp.add_argument("--conformance")
    stamp.add_argument("--out-dir")
    stamp.add_argument("--force", action="store_true")
    stamp.set_defaults(handler=command_stamp)

    check = subparsers.add_parser("check", help="comprueba que un registro sigue describiendo su archivo")
    check.add_argument("record")
    check.add_argument("--artifact")
    check.set_defaults(handler=command_check)

    arguments = parser.parse_args()
    return arguments.handler(arguments)


if __name__ == "__main__":
    sys.exit(main())
