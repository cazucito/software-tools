---
name: "Apache Tomcat"
slug: "apache-tomcat"
year: 2003
category: "infra"
tags: ["java", "servlet", "jsp", "tomcat", "apache", "servidor-web"]
context: "El contenedor de servlets de referencia: el servidor ligero donde se desplegaban las aplicaciones web Java sin la parafernalia de un gran servidor de aplicaciones."
usedUntil: null
successor: null
successorSlug: null
related: ["glassfish", "jboss", "caucho-resin", "oracle-weblogic-server", "wampserver", "jwsdp"]
published: true
---

Apache Tomcat es el contenedor de servlets y JSP de referencia de la plataforma Java: implementa las especificaciones de Servlet y JSP y sirve aplicaciones web completas sin necesitar un servidor de aplicaciones pesado. Su motor se llama Catalina y su simplicidad lo convirtió en el servidor Java más desplegado del mundo.

La colección conserva varias generaciones: la 4.1.18, la 5.5.9 en sus variantes completa, administrativa y embebida, la 8.0.27 y 8.0.38, la 8.5.51, la 9.0.31 y la milestone 10.0.0-M1.

## Qué se conserva

- **4.1.18** — árbol portable limpio (`tomcat4118.zip`, sin logs ni work).
- **5.5.9** — `jakarta-tomcat-5.5.9.zip`, `-admin.zip`, `-embed.zip` y `tomcat559.zip` (distribución con documentación).
- **8.0.27** — árbol portable limpio (`apache-tomcat-8.0.27.zip`, sin logs ni work).
- **8.0.38** — `apache-tomcat-8.0.38-windows-x64.zip`.
- **8.5.51** — `apache-tomcat-8.5.51-windows-x64.zip` y su instalador `.exe`.
- **9.0.31** — `apache-tomcat-9.0.31-windows-x64.zip` y su instalador `.exe`.
- **10.0.0-M1** — `apache-tomcat-10.0.0-M1-windows-x64.zip` y su instalador `.exe`.

## Por qué se conserva

Tomcat es la pieza que hacía ejecutable Java en la web. Las versiones 4.x y 5.x son difíciles de encontrar y las distribuciones con documentación de 5.5.9 ya no se publican; conservarlas permite reconstruir los entornos de práctica.

## Nota de fechas

Los años registrados corresponden a la edición más antigua (Tomcat 4.1.18, 2003) y a cada versión posterior. Son estimaciones del inicio de uso.
