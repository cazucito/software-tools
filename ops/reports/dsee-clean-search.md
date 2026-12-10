# Búsqueda de una copia limpia — Directory Server 5.2 P4 Windows

**Fecha:** 2026-12-07/08 · **Objetivo:** `ds.5.2.P4.Windows.full.zip`
(45 929 592 B, SHA-256 `2943da4061d3c5eaf9c32a5ce2917a7a05888a8e48b5b1aafa906d353f9f7a20`),
el instalador de Sun Java System Directory Server 5.2 Patch 4 para Windows que se
conservaba en `_dev/_Servers` con siete miembros dañados.

## Resultado

**No se encontró una copia limpia pública verificable.** El nombre exacto del
archivo no está indexado; las dos vías oficiales están cerradas y el único
conjunto localizado es de otra plataforma.

| Candidato | URL | Veredicto |
|---|---|---|
| Ficha oficial Sun (instantánea Wayback, 2006-08-28) | https://web.archive.org/web/20060828082329/http://www.sun.com/download/products.xml?id=4373c4c2 | **No accesible**: solo HTML; la descarga pasaba por la tienda `javashoplm.sun.com`, retirada. |
| Readme oficial del patch 117667-03 | https://getupdates.oracle.com/readme/117667-03 | **No accesible**: el patch está marcado OBSOLETE y solo se sirve con login de My Oracle Support. |
| Sun Java Enterprise System 2005Q4, Solaris x86 (Archive.org) | https://archive.org/details/sun-java-enterprise-system-2005q4-solaris-x86 | **Parcial**: 1 565 895 559 B; misma versión 2005Q4/5.2 P4, pero para Solaris x86; no contiene el instalador Windows. |

Búsqueda agotada en Google, Yahoo Japan, Bing, Brave, DuckDuckGo, Mojeek,
Internet Archive (metadatos, full-text y búsqueda por fichero), WinWorld,
Vetusware y el CDX de Wayback para `cds.sun.com`, `sdlc-esd.sun.com`,
`dlc.sun.com`, `javashoplm.sun.com` y `download.oracle.com`.

## Pérdida del original

El ZIP original desapareció al eliminarse `_dev/_Servers` el **2026-12-07**,
mientras la búsqueda seguía en curso. No llegó a publicarse (los siete miembros
dañados lo impedían) ni se copió a otro destino. Solo quedan el tamaño y el
SHA-256 como referencia; no hay copia local, en la papelera ni en un montaje
externo verificable.

## Si aparece un ejemplar

El directorio central del ZIP perdido estaba intacto y conservaba los CRC32 y
tamaños de los siete miembros dañados, así que un donante puede validarse
byte a byte:

- `setup_data/base/nsbasesys.zip` — de otra instalación/revisiones DS 5.2 P4
 Windows (117667-03, solo vía My Oracle Support).
- `jpishare.dll`, `msvcrt.dll`, `NPJava11.dll`, `NPJava12.dll`, `NPJava13.dll`
 e `i18n.jar` — del JRE 1.4.2 del mismo build (2005-08-18).

Sin un ejemplar donante del contenedor no es posible reconstruir el instalador:
los datos de los siete miembros no están en ningún registro local.

## Decisión

No publicar como descarga. La ficha
[`oracle-directory-server`](../../content/tools/oracle-directory-server.md)
documenta la pérdida y el estado real; el plan del lote
[`2026-12-07-servers-batch.md`](../../docs/plans/2026-12-07-servers-batch.md) recoge la
exclusión.
