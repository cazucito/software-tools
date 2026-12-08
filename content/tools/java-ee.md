---
name: "Java EE (J2EE)"
slug: "java-ee"
year: 2005
category: "lenguaje"
tags: ["java-ee", "j2ee", "servlets", "jsp", "ejb", "glassfish", "sun", "oracle"]
context: "La plataforma empresarial de Java: J2EE 1.4, Java EE 5 y 7, Java Enterprise System y los SDK de referencia con GlassFish. Servlets, JSP, EJB y servicios web."
related: ["java-se", "javafx", "netbeans", "eclipse", "oracle-database", "sun-java-studio-creator", "jdeveloper", "soapui", "jakarta-struts", "oepe", "oracle-weblogic-server", "glassfish", "jboss", "payara-micro", "apache-ant", "oracle-identity-manager", "jwsdp"]
published: true
---

Java EE fue la cara empresarial de Java: la plataforma con la que se construían aplicaciones de servidor — servlets, JSP, EJB, JMS, servicios web — y el terreno natural de los servidores de aplicaciones. Esta ficha reúne los SDK y las distribuciones empresariales conservadas.

## Qué se conserva

- **J2EE SDK 1.4 (2005Q1)** — el SDK de referencia de la generación J2EE 1.4, con su instalador para Windows.
- **Especificación Java EE 5** — el paquete normativo de la plataforma (XSD y PDF), la referencia contra la que se implementaban los servidores.
- **Java Application Platform SDK 5.08** — el paquete de Java EE 5 sin JDK, pensado para instalarse sobre una JDK aparte.
- **Java Enterprise System 5** — la pila empresarial completa de Sun: **GA para Windows x86** y **5u1 para Solaris x86**. No es solo un SDK: incluye el servidor de aplicaciones, el directorio y los servicios de identidad de la época.
- **Java EE 7 SDK** — dos instaladores: uno **con JDK 7** incluido para Windows x64 y otro **sin JDK**. La implementación de referencia de Java EE 7 era GlassFish 4, el servidor que acompañó a NetBeans durante años.

Los servidores que ejecutan estas plataformas —GlassFish, WebLogic, JBoss, Tomcat— se conservan en su propio lote; aquí quedan los SDK y las distribuciones que definen la plataforma.

## Del J2EE a Jakarta

La línea J2EE nació en 1999 como la edición empresarial de Java 2. Java EE 5 (2006) simplificó el modelo de programación con anotaciones y POJOs; Java EE 6 y 7 añadieron perfiles, CDI y REST. En 2017 Oracle transfirió la plataforma a la Eclipse Foundation, que la renombró **Jakarta EE** y cambió el espacio de nombres de `javax.*` a `jakarta.*`.

## Nota de fechas

El año registrado (2005) corresponde a la edición más antigua conservada (J2EE SDK 1.4 2005Q1 y Java Enterprise System 5 GA). Es una estimación de primer uso, revisable.
