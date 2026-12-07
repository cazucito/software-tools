---
name: "Microsoft SQL Server 2005 JDBC Driver"
slug: "microsoft-sql-server-jdbc-driver"
year: 2007
category: "database"
tags: ["database", "microsoft", "sql-server", "jdbc", "driver", "java"]
context: "El puente oficial entre Java y SQL Server: el driver JDBC de Microsoft que usé cuando el acceso a datos no podía depender del stack .NET."
usedUntil: null
successor: null
successorSlug: null
related: ["sql-assistant"]
published: true
---

Durante años, conectar Java con SQL Server exigía drivers de terceros. Microsoft publicó su propio **JDBC Driver** para SQL Server 2005: una implementación Type 4, escrita íntegramente en Java, que hablaba el protocolo TDS sin necesidad de bibliotecas nativas.

La versión 1.2 fue la primera generación ampliamente distribuida de ese driver. Incluía `sqljdbc.jar` para JDBC 3.0 y los archivos de soporte; con el tiempo Microsoft la reemplazó por `sqljdbc4`, luego por la serie `mssql-jdbc` y finalmente por el driver open source actual.

## Qué se conserva

- **Microsoft SQL Server 2005 JDBC Driver 1.2** — árbol completo del driver para Windows, comprimido en `mssql-jdbc-1.2.zip`.

## Por qué se conserva

Es una pieza pequeña pero representativa: el momento en que Microsoft reconoció a Java como cliente de primera clase para sus datos. También documenta la nomenclatura y el empaquetado de una generación de drivers que ya no se descarga del sitio oficial.

## Nota de fechas

El año registrado (2007) corresponde a la versión 1.2 del driver. Es una estimación del inicio de uso, no una fecha de instalación documentada.
