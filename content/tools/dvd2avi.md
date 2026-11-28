---
name: "DVD2AVI"
slug: "dvd2avi"
year: 2001
category: "tool"
tags: ["dvd", "mpeg2", "d2v", "avisynth", "open-source"]
context: "Extraía el flujo MPEG-2 de un VOB y generaba el proyecto .d2v que usaba AviSynth; conservo la 1.82."
usedUntil: null
successor: "DGIndex"
successorSlug: null
related: ["avisynth", "virtualdub", "tmpgenc-plus", "flaskmpeg"]
published: true
---

**DVD2AVI** es una herramienta **open source** que extrae el flujo MPEG-2 de un DVD y genera un archivo de proyecto `.d2v` con la información de cada frame. La copia conservada es la **1.82**, de octubre de 2001.

## Qué ofrecía

- **Demux** del vídeo MPEG-2 y del audio (AC3, MP2, WAV) de los VOB.
- Generación del **proyecto `.d2v`**: un índice que describe GOPs, estructura de campos y cambios de secuencia.
- Detección de película progresiva y de telecine, con opciones de desentrelazado.
- Base para **frameserving**: el `.d2v` se cargaba en AviSynth y el script resultante iba al codificador, sin AVI intermedio.

Es el antecesor directo de **DGIndex** (DGMPGDec), que sigue usándose hoy para analizar DVD y emisiones MPEG-2.

## La copia conservada

Se conserva la carpeta completa (**103 718 B** comprimidos): `DVD2AVI.exe` (sello PE del **3 de octubre de 2001**), `DVD2AVI.ini` y `README.txt`.

## Uso personal

Era el primer paso obligado de la cadena: DVD → `.d2v` → script de AviSynth → TMPGEnc. Sin periodo de uso registrado.

## Estado

El proyecto original está abandonado, pero su descendiente **DGIndex** sigue vivo dentro de DGMPGDec. Cualquier flujo actual de DVD pasa por `MakeMKV` o por `ffmpeg`, no por `.d2v`.

> **Nota de fechas**: 2001 es la fecha de compilación; el dueño no recuerda cuándo lo usó.
