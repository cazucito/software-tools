---
name: "jlGui"
slug: "jlgui"
year: 2000
category: "tool"
tags: ["reproductor", "audio", "mp3", "java", "multiplataforma", "open-source"]
context: "Reproductor MP3 escrito en Java por JavaZOOM; conservo la versión 1.0 con sus librerías y pieles."
usedUntil: null
successor: null
successorSlug: null
related: []
published: true
---

**jlGui** es un reproductor MP3 escrito en **Java** por el proyecto **JavaZOOM**. Su interés está en que no dependía de las APIs de audio de Windows: corría sobre la máquina virtual de Java y podía funcionar en cualquier sistema con un JRE compatible.

## Qué ofrecía

- Reproducción de MP3 sobre Java Sound y la librería **JLayer** (`jl008.jar`).
- Interfaz con **pieles**, lista de reproducción y analizador de espectro.
- Componentes separados en JAR (`jlGui.jar`, `jl008.jar`, `mp3sp.jar`), fáciles de incorporar a otros proyectos Java.
- Ejecución multiplataforma con Java 1.3 o superior.

## La copia conservada

Se conserva la versión **1.0** (`jlgui-1.0.zip`, 674 161 B), con el árbol completo: `jlGui.jar`, `jl008.jar`, `mp3sp.jar`, pieles y documentación Javadoc. El manifiesto de `jlGui.jar` indica que se compiló con Java 1.3.

## Uso personal

Lo conservo como ejemplo temprano de reproducción de audio en Java y de interfaz con pieles fuera del ecosistema nativo de Windows. No tengo registro del periodo exacto de uso; el año de la ficha es el de la compilación conservada.

## Estado

jlGui quedó como proyecto histórico de JavaZOOM. Esta copia es útil para estudiar cómo se implementaba un reproductor MP3 completo con JLayer y Swing.

> **Nota de fechas**: 2000 es el año estimado de la versión 1.0 a partir de la compilación Java 1.3; el dueño no recuerda el periodo exacto de uso.
