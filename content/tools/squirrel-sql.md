---
name: "SQuirreL SQL Client"
slug: "squirrel-sql"
year: 2017
category: "database"
tags: ["database", "jdbc", "java", "sql", "open-source", "gui"]
context: "El cliente SQL escrito en Java que servía para casi cualquier base de datos: un solo programa, muchos drivers JDBC."
usedUntil: null
successor: null
successorSlug: null
related: ["oracle-database", "oracle-sql-developer", "mysql", "postgresql", "sqlite", "db-browser-for-sqlite", "datagrip", "sqlwave", "sql-assistant"]
published: true
---

SQuirreL SQL Client es un cliente gráfico de bases de datos escrito en Java y distribuido bajo licencia LGPL. Su idea es simple y potente: en lugar de un cliente por motor, uno solo que se conecta a cualquier base de datos con driver JDBC. Oracle, MySQL, PostgreSQL, SQL Server, SQLite, Derby, DB2 o Sybase se ven con la misma interfaz.

La aplicación creció a base de plugins: importación de datos, comparación de esquemas, generación de SQL, diagramas, traducciones y soporte para más motores. Esa arquitectura modular la mantuvo útil incluso cuando cada fabricante impuso su propio IDE.

## Qué se conserva

- **SQuirreL SQL Client 3.9.1** — árbol portable completo para Java (`squirrel-sql-3.9.1.zip`), con sus plugins, librerías, documentación y scripts de arranque.

## Por qué se conserva

Fue la alternativa libre y multi-motor a los clientes comerciales de cada base de datos. El árbol conservado incluye la colección de plugins de 3.9.1, que ya no se distribuye como ZIP independiente en los espejos habituales.

## Nota de fechas

El año registrado (2017) corresponde a la versión 3.9.1. Es una estimación del inicio de uso; el árbol no incluye una fecha de compilación legible.
