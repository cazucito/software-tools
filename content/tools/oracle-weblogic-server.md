---
name: "Oracle WebLogic Server"
slug: "oracle-weblogic-server"
year: 2011
category: "infra"
tags: ["java-ee", "servidor-de-aplicaciones", "oracle", "bea", "weblogic"]
context: "El servidor de aplicaciones Java EE de la empresa: el contenedor donde vivían los EAR, los EJB y los servicios que sostenían la operación."
usedUntil: null
successor: null
successorSlug: null
related: ["glassfish", "apache-tomcat", "jboss", "caucho-resin", "payara-micro", "java-ee", "oracle-identity-manager"]
published: true
---

WebLogic nació como un servidor de aplicaciones Java de BEA Systems y se convirtió en el estándar empresarial de la plataforma Java EE. Oracle lo adquirió con BEA en 2008 y lo integró en su familia de middleware, junto a Coherence, TopLink y la suite de identidad.

La colección conserva la línea 12c completa: las distribuciones de desarrollo en ZIP, los instaladores genéricos y las versiones quick de 12.2.1. Cada entrega incluye el servidor, la consola de administración y las herramientas de despliegue.

## Qué se conserva

- **12.1.1** — `wls1211_dev.zip` (distribución de desarrollo) y `wls1211_win32.exe` (instalador Windows).
- **12.1.2** — `wls1212_dev.zip` y `wls_121200.jar` (instalador genérico).
- **12.1.3** — `wls1213_dev.zip`, `wls1213_dev_update3.zip` y `fmw_12.1.3.0.0_wls.jar`.
- **12.2.1.0.0** — `fmw_12.2.1.0.0_wls_quick.jar`.
- **12.2.1.1.0** — `fmw_12.2.1.1.0_wls_quick_Disk1_1of1.zip`.
- **12.2.1.3.0** — `fmw_12.2.1.3.0_wls_quick_Disk1_1of1.zip`.
- **12.2.1.4.0** — `fmw_12.2.1.4.0_wls.jar`.

No se publica el dominio `weblogic/domain/`: es una configuración personal con credenciales y keystores, no un artefacto de software.

## Por qué se conserva

WebLogic fue el servidor donde se desplegaban las aplicaciones Java EE de mis cursos y proyectos. Los instaladores de las versiones 12c ya no se descargan sin cuenta de soporte, y las distribuciones de desarrollo son especialmente difíciles de encontrar.

## Nota de fechas

Los años registrados corresponden a la edición de cada versión: 2011 para 12.1.1, 2012 para 12.1.2, 2014 para 12.1.3 y la serie 2015–2019 para 12.2.1. Son estimaciones del inicio de uso.
