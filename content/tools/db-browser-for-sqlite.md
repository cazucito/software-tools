---
name: "DB Browser for SQLite"
slug: "db-browser-for-sqlite"
year: 2019
category: "database"
tags: ["database", "sqlite", "gui", "open-source", "qt"]
context: "La ventana gráfica a SQLite: abrir el archivo, ver las tablas y editar sin escribir una línea de consola."
usedUntil: null
successor: null
successorSlug: null
related: ["sqlite", "squirrel-sql"]
published: true
---

DB Browser for SQLite —antes SQLite Database Browser— es una aplicación de escritorio libre, construida con Qt, para crear, consultar y editar bases de datos SQLite. No necesita servidor: abre el archivo, muestra el esquema, permite lanzar SQL y editar filas con una cuadrícula.

El proyecto nació a mediados de los 2000 y pasó por varias generaciones de interfaz. Su combinación de licencia GPL, binarios para Windows/macOS/Linux y edición visual lo volvió la puerta de entrada más común a SQLite.

## Qué se conserva

- **DB Browser for SQLite 3.11.2** — instalador MSI para Windows x64.
- **DB Browser for SQLite 3.12.0 Portable (inglés)** — paquete `.paf.exe` que instala la versión portable.

La carpeta `SQLiteDatabaseBrowserPortable/` del lote es la instalación local de ese paquete, con ajustes personales en `Data/`; por eso no se publica como binario: el artefacto canónico es el instalador portable.

## Por qué se conserva

Es la forma en que SQLite se volvió accesible para quien no vive en la terminal. Las dos versiones conservadas cubren el salto de la serie 3.11 a la 3.12 y permiten reconstruir el entorno de trabajo de la época.

## Nota de fechas

El año registrado (2019) corresponde a la versión 3.11.2; la 3.12.0 portable es de 2020. Es una estimación del inicio de uso.
