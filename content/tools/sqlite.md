---
name: "SQLite"
slug: "sqlite"
year: 2019
category: "database"
tags: ["database", "sqlite", "sql", "embedded", "public-domain", "cli"]
context: "La base de datos que cabe en un archivo: sin servidor, sin instalación y sin licencia. La he usado para prototipos, pruebas y herramientas de escritorio."
usedUntil: null
successor: null
successorSlug: null
related: ["db-browser-for-sqlite", "squirrel-sql", "apache-derby"]
published: true
---

SQLite es una biblioteca de base de datos relacional embebida, no un servidor. D. Richard Hipp la creó en 2000 para uso militar y la liberó al dominio público. El motor completo vive en un único archivo C de unos cientos de kilobytes; la base de datos entera es otro archivo, y no hay proceso que administrar.

Esa simplicidad la volvió el formato de facto para aplicaciones móviles, navegadores, sistemas operativos y herramientas de escritorio. También es la base de datos más desplegada del mundo: hay más copias de SQLite que de cualquier otro motor.

## Qué se conserva

- **SQLite 3.30.1 — herramientas CLI para Windows x86** (`sqlite-tools-win32-x86-3300100.zip`): consola `sqlite3`, `sqldiff` y `sqlite3_analyzer`.
- **SQLite 3.30.1 — DLL para Windows x64** (`sqlite-dll-win64-x64-3300100.zip`), con su archivo de definición para enlazar desde C/C++.

Las copias sueltas de `sqlite3.exe`, `sqlite3.dll`, `sqlite3.def`, `sqldiff.exe` y `sqlite3_analyzer.exe` son idénticas a los miembros de estos ZIP y no se duplican. La interfaz gráfica tiene ficha propia: [DB Browser for SQLite](db-browser-for-sqlite.md).

## Por qué se conserva

SQLite no necesita instalador ni servidor, así que su valor histórico está en las herramientas exactas de una versión: los binarios de 3.30.1 permiten abrir y reparar bases de la época en un Windows actual.

## Nota de fechas

El año registrado (2019) corresponde a SQLite 3.30.1 (octubre de 2019). Es una estimación del inicio de uso.
