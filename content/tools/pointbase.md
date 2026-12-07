---
name: "PointBase"
slug: "pointbase"
year: 2002
category: "database"
tags: ["database", "java", "embedded", "jdbc", "propietario"]
context: "La base de datos Java embebida que aparecía dentro de suites y cursos: un motor relacional completo dentro de la aplicación."
usedUntil: null
successor: null
successorSlug: null
related: ["oracle-database", "apache-derby", "java-se"]
published: true
---

PointBase fue una base de datos relacional escrita íntegramente en Java por PointBase Inc., una compañía de San Mateo y luego Mountain View. Su propuesta era la misma que años después popularizaría SQLite: un motor pequeño, portable y embebible que no necesitaba administrador ni servidor dedicado.

Se distribuyó en ediciones Enterprise, Embedded y cliente, y se integró en productos de terceros y materiales de formación Java de los 2000. La versión 4.x fue la más difundida; la 5.x llegó con soporte para JDBC más moderno y despliegue en dispositivos.

## Qué se conserva

- **PointBase 4.0 GA** — instalador Java (`install.zip`) y árbol de cliente (`pointbase.zip`).
- **PointBase 4.7 EV** — instalador para Windows (`pbinstall47ev-win.exe`).
- **PointBase 5.3 EV** — instalador para Unix (`pbinstall53ev-unix.bin`).
- **Clientes JDBC** — `pbclient40re.jar` y `pbclient53ev.jar`.
- **Licencia de evaluación** — `pbembedded.lic`, con vencimiento 2006-01-03 y firmada por el fabricante; se conserva como parte del paquete, no es una clave de registro.

## Por qué se conserva

PointBase desapareció del mercado y sus instaladores ya no están en el sitio del fabricante. La copia permite reconstruir el entorno de las prácticas Java que usaban una base embebida antes de que Derby y SQLite ocuparan ese lugar.

## Nota de fechas

El año registrado (2002) corresponde a la edición 4.0. Las ediciones 4.7 y 5.3 son posteriores; la licencia de evaluación venció en 2006.
