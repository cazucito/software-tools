---
name: "Java Web Services Developer Pack"
slug: "jwsdp"
year: 2004
category: "lenguaje"
tags: ["java", "servicios-web", "jax-rpc", "jaxb", "jaxp", "saaj", "sun", "sdk"]
context: "El paquete de Sun para construir servicios web XML en Java: JAX-RPC, JAXB y SAAJ con Tomcat y Ant en un solo instalador. La base de los cursos de integración."
usedUntil: null
successor: null
successorSlug: null
related: ["java-ee", "java-se", "apache-tomcat", "apache-ant"]
published: true
---

El **Java Web Services Developer Pack (JWSDP)** fue el paquete de Sun Microsystems para desarrollar servicios web XML sobre Java antes de que esas APIs se integraran en Java EE. Reunía en un solo instalador las tecnologías de la época —**JAX-RPC** para servicios SOAP, **JAXB** para el mapeo XML–objetos, **JAXP** para procesamiento XML, **SAAJ** para mensajes SOAP con adjuntos— junto con un contenedor **Tomcat**, **Ant** y una colección de ejemplos y tutoriales.

Fue la vía práctica para montar un servicio web en Java sin ensamblar a mano cada librería: el instalador dejaba el entorno completo y los ejemplos funcionando. Su línea evolucionó hacia JAX-WS y acabó absorbida por Java EE y, más tarde, por Jakarta EE.

## Qué se conserva

Tres ediciones consecutivas para Windows x86, con el instalador completo y el readme de soporte:

- **JWSDP 1.4** — `jwsdp-1.4-windows-i586.exe` (17 344 309 B).
- **JWSDP 1.5** — `jwsdp-1.5-windows-i586.exe` (18 213 522 B).
- **JWSDP 1.6** — `jwsdp-1.6-windows-i586.exe` (29 196 014 B).
- **Readme de instalación** — `JWSDP.readme` (608 B), con la nota sobre `java.endorsed.dirs` para aplicaciones standalone.

Los instaladores son autoextraíbles de InstallAnywhere: el ZIP visible solo contiene el arranque `Verify.class` y el payload viaja detrás. `7z` valida el contenedor con la advertencia normal de «data after end of archive»; el contenido interno no se puede inspeccionar sin ejecutar el instalador.

## Por qué se conserva

Los instaladores de JWSDP ya no están en los canales de Sun u Oracle, y las versiones antiguas solo sobreviven en archivos personales y espejos de la época. Conservarlas permite reconstruir entornos de práctica de servicios web XML, comparar las APIs previas a JAX-WS y documentar cómo se enseñaba integración Java antes de Java EE 5.

## Nota de fechas

El año registrado (2004) corresponde a JWSDP 1.4, la edición más antigua conservada; 1.5 y 1.6 son de 2005 y 2006. Son fechas del artefacto, no una fecha de primer uso: si el contacto fue anterior, el dato debe corregirse.
