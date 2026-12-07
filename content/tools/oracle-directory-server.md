---
name: "Oracle Directory Server Enterprise Edition"
slug: "oracle-directory-server"
year: 2007
category: "infra"
tags: ["identidad", "ldap", "directorio", "oracle", "sun", "netscape"]
context: "El directorio LDAP que sostuvo la identidad de la empresa: usuarios, grupos y políticas en un árbol que toda la organización consultaba."
usedUntil: null
successor: null
successorSlug: null
related: ["oracle-access-manager", "oracle-identity-manager"]
published: true
---

Directory Server Enterprise Edition es la línea de directorios LDAP que Oracle heredó de Sun: Netscape Directory Server → Sun Java System Directory Server → Oracle DSEE. Durante años fue el almacén canónico de usuarios, grupos, roles y políticas de acceso en arquitecturas de identidad empresarial.

La versión 5.2 Patch 4 para Windows es la copia conservada. Incluye el instalador completo, la consola de administración y el JRE embebido que la instalación necesitaba en esa época.

## Qué se conserva

- **Directory Server 5.2 Patch 4 para Windows** — `ds.5.2.P4.Windows.full.zip`.

La copia tiene un **error de CRC en un miembro del JRE embebido** (`i18n.jar`); por eso no se publica como descarga y queda documentada aquí. El original permanece intacto en `_dev/_Servers` para que el dueño decida si lo repara o lo conserva como evidencia.

## Por qué se conserva

El directorio LDAP fue la infraestructura silenciosa de la identidad: sin él no había SSO, provisioning ni políticas centralizadas. Los instaladores de la línea Sun/Oracle ya no están disponibles en los canales oficiales.

## Nota de fechas

El año registrado (2007) corresponde a la versión 5.2 Patch 4. Es una estimación del inicio de uso.
