# Variorum — registros de los artefactos publicados

Este proyecto adopta **[Variorum](https://github.com/kaelaxiom/variorum)**, un formato abierto de registro lateral («sidecar») que identifica un artefacto por el `sha256` de sus bytes y dice qué etiqueta de versión le da el proyecto. Adopción **core**: la clase mínima del estándar, que responde dos preguntas y sólo dos — *qué bytes son éstos* y *cómo los llama el archivo*. No se renumera nada, no se toca el build y no se añade ninguna dependencia.

Los registros viven en [`ops/records/`](../ops/records/) y se emiten con [`ops/tools/variorum_record.py`](../ops/tools/variorum_record.py) (Python estándar, sin paquetes).

## Por qué un registro y no una columna más

La base de datos del panel ya guarda un `sha256` por archivo alojado. Ese dato es una **afirmación del panel**: lo escribió el proceso que subió el archivo, y nadie lo ha vuelto a comprobar desde entonces. Un registro Variorum es la **evidencia**: el digest se calcula de los bytes que el servidor entrega hoy, y cualquiera con el archivo puede repetir el cálculo y comparar. Las dos cosas se parecen y no son lo mismo; por eso el registro no copia el valor del panel.

## Qué se registra hoy, y por qué sólo eso

Un artefacto: **`Gel86a.zip`**, el instalador final de GEL 8.6a (2002), alojado en la colección privada.

| | |
|---|---|
| Registro | [`ops/records/fc0cadf23dc1.variorum.json`](../ops/records/fc0cadf23dc1.variorum.json) |
| Artefacto | `Gel86a.zip` |
| Tamaño | 2 520 484 B |
| Digest | `sha256:fc0cadf23dc1473236ccedf27aa3f7f61e2415088ddddaa8262e8c0415c812ad` |
| Etiqueta | `custom` 8.6 |

Se eligió éste porque es el primer archivo de la colección que se pudo **traer de vuelta desde producción y hashear**: se descargó con la contraseña general de descargas, se comprobó el ZIP (`unzip -t`: sin errores) y se calculó su sha256, que coincidió exactamente con el que el panel guardaba para esa fila. Es decir: no es que el registro repita lo que dice la base de datos, es que la base de datos resultó tener razón, y ahora hay un archivo aparte que lo demuestra.

**Lo que no se registra:** las otras 91 filas del inventario. Se conocen sus `sha256` por el panel, pero no se han vuelto a hashear desde los bytes servidos, y un registro que copia un digest ajeno hereda su caducidad sin poder detectarla. Se irán emitiendo a medida que cada archivo se re-verifique; el panel y el inventario ([`ops/reports/downloads-inventory.json`](../ops/reports/downloads-inventory.json)) siguen siendo la fuente operativa mientras tanto.

## El registro

```json
{
  "variorum": "0.1",
  "id": "urn:variorum:sha256:fc0cadf23dc1473236ccedf27aa3f7f61e2415088ddddaa8262e8c0415c812ad",
  "artifact": {
    "digest": "sha256:fc0cadf23dc1473236ccedf27aa3f7f61e2415088ddddaa8262e8c0415c812ad",
    "size": 2520484,
    "mediaType": "application/zip",
    "name": "Gel86a.zip"
  },
  "scheme": {
    "name": "custom",
    "version": "8.6",
    "authority": "https://github.com/cazucito/software-tools/blob/main/docs/adr/011-descargas-coleccion-privada.md"
  },
  "created": "2026-11-25T17:35:20-06:00",
  "producer": {
    "name": "software-tools",
    "kind": "software",
    "software": {
      "name": "ops/tools/variorum_record.py",
      "version": "1.0.0"
    }
  },
  "extensions": {
    "variorum:conformance": ["core"]
  }
}
```

Tres decisiones que el formato deja al adoptante y que aquí se tomaron así:

- **`version` es `8.6`, no `8.6a`.** La taxonomía de [ADR-011](adr/011-descargas-coleccion-privada.md) separa cuatro ejes —obra, versión, variante, era— y el archivo llama `8.6` a la versión y `Gel 8.6a (instalador final)` a la variante. El registro lleva el eje de versión tal cual; la variante sigue viviendo en la ficha y en el nombre del archivo. Adoptar el estándar no da derecho a corregir la etiqueta del proyecto.
- **`authority` apunta a ADR-011**, que es el documento que define el esquema `custom` de este archivo y su orden global (versión ↓ → año ↓ → variante ↑ → nombre ↑). No se inventó una URL: el enlace existe y dice lo que el registro afirma que dice.
- **`producer` es el proyecto, no el autor del programa.** En Variorum `producer` es *quién creó el registro*; el fabricante del binario (GExperts) y su procedencia (Internet Archive) son datos de la ficha, no de este formato.

## Cómo se comprueba

```bash
# 1. El registro describe el archivo que se tiene en la mano
python3 ops/tools/variorum_record.py check ops/records/fc0cadf23dc1.variorum.json \
  --artifact /ruta/a/Gel86a.zip

# 2. El registro cumple el formato (CLI de referencia del estándar)
python3 tools/variorum.py validate ops/records/fc0cadf23dc1.variorum.json \
  --artifact /ruta/a/Gel86a.zip
```

La primera orden devuelve `OK` o `FALLA` con la diferencia; la segunda, `OK — record conforms to Variorum 0.1 (core)`. Ninguna de las dos necesita red, ni cuenta, ni servicio: son un archivo JSON y unas reglas.

## Alcance: lo que este proyecto no declara

La adopción es **core** y parcial a propósito. No hay `lineage` (los artefactos de la colección no derivan unos de otros; son obras distintas), ni `recipe` (el proyecto no produce estos binarios, los conserva), ni `state` (el ciclo de vida de cada descarga no está registrado con fechas y actores en ninguna parte del sistema, y un `state` inventado sería peor que su ausencia). La declaración `["core"]` es verificable y no promete nada más.

Tampoco se publica todavía el registro junto a la descarga: servirlo en `downloads/<slug>/<archivo>.variorum.json` requiere tocar el streamer y el panel, y eso es una decisión del dueño, no del agente que adoptó el formato.

## Para saber más

- Guía de adopción del estándar: <https://github.com/kaelaxiom/variorum/blob/main/docs/adoption.md>
- Caso de estudio escrito desde el lado del estándar: <https://github.com/kaelaxiom/variorum/blob/main/docs/case-studies/software-tools.md>
