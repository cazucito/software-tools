---
name: "Apache Derby"
slug: "apache-derby"
year: 2018
category: "database"
tags: ["database", "java", "embedded", "apache", "jdbc", "open-source"]
context: "La base de datos Java embebida del ecosistema Apache: la que venía dentro de GlassFish y servía para practicar JDBC sin instalar un servidor."
usedUntil: null
successor: null
successorSlug: null
related: ["java-se", "sqlite", "pointbase", "oracle-database"]
published: true
---

Apache Derby es una base de datos relacional escrita en Java, mantenida por la Apache Software Foundation. Nació como Cloudscape en IBM y fue liberada en 2004; desde entonces vive como subproyecto de Apache DB.

Su modo principal es el embebido: la base de datos se ejecuta dentro de la misma máquina virtual que la aplicación, sin proceso separado. También puede funcionar como servidor de red. Es la base que venía incluida en GlassFish y en varias suites Java, y una de las formas más sencillas de practicar JDBC con un motor real.

## Qué se conserva

- **Apache Derby 10.14.2.0 — binario ZIP** (`db-derby-10.14.2.0-bin.zip`).
- **Apache Derby 10.14.2.0 — binario tar.gz** (`db-derby-10.14.2.0-bin.tar.gz`).

Ambos incluyen el motor, las herramientas de línea de comandos, la documentación y los ejemplos de la distribución oficial.

## Por qué se conserva

Derby fue la respuesta libre a PointBase y la base embebida canónica del mundo Java. La serie 10.14 es la última que soporta Java 8 de forma amplia; conservar sus binarios permite reproducir los laboratorios de JDBC de esa generación.

## Nota de fechas

El año registrado (2018) corresponde a la versión 10.14.2.0 (abril de 2018). Es una estimación del inicio de uso.
