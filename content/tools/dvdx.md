---
name: "DVDx"
slug: "dvdx"
year: 2001
category: "tool"
tags: ["dvd", "ripping", "vcd", "svcd", "open-source"]
context: "Ripper open source de Jean-Luc Pons que convertía un DVD a VCD o SVCD en un solo paso; conservo la 1.4b."
usedUntil: null
successor: null
successorSlug: null
related: ["dvd-shrink", "flaskmpeg", "smartripper"]
published: true
---

**DVDx** es un **conversor de DVD a VCD/SVCD** open source para Windows, escrito por **Jean-Luc Pons** y distribuido gratuitamente con su código. La versión conservada es la **1.4b**, de 2001.

## Qué ofrecía

- Conversión **en un solo paso** de DVD a MPEG-1 (VCD 2.0) o MPEG-2 (SVCD 1.0), con multiplexado y troceado incluidos.
- No exigía los 5 GB libres que pedían otras cadenas: trabajaba sobre el VOB y generaba los segmentos directamente.
- Soporte de **subtítulos** incrustados y selección de pistas de audio.
- Lectura sin ASPI en Windows 98 y NT4, con `auth.dll` para descifrar el contenido protegido.
- Complemento para exportar desde **Adobe Premiere**.

## La copia conservada

Se conserva la carpeta completa (`DVDx.exe`, `auth.dll` y `Readme_1st.txt`, **780 436 B** comprimidos). El ejecutable tiene sello PE del **21 de septiembre de 2001**; el readme explica que basta copiar `dvdx.exe` y `auth.dll` en la misma carpeta, que el proyecto principal se llama `mpeg_encode` y que para compilarlo hace falta VC++ 6.0 con SP5 y el Processor Pack.

## Uso personal

Forma parte del mismo kit de DVD que DVD Shrink y FlaskMPEG: la vía gratuita para sacar un VCD de una película sin pasar por suites comerciales. Sin fecha de fin registrada.

## Estado

El proyecto quedó abandonado a principios de los 2000; su código sigue disponible y su función la cubren hoy `HandBrake` y `MakeMKV`. El interés de esta copia es histórico: fue uno de los primeros rippers libres con descifrado incluido.

> **Nota de fechas**: 2001 es la fecha de compilación del binario; el dueño no recuerda el periodo exacto de uso.
