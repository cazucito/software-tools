# `_dev` — registro para borrar con claridad

Actualizado: **2026-12-06**. Este archivo dice, carpeta por carpeta, qué se
publicó, qué quedó en material separado, qué se excluyó y con qué evidencia. El detalle
por artefacto está en [`ops/reports/dev-artefactos.csv`](../../ops/reports/dev-artefactos.csv)
(ruta de origen, bytes, SHA-256, ficha, archivo remoto, URL y estado).

## Estado por carpeta

| Carpeta | Tamaño | Archivos | Estado | Evidencia |
|---|---:|---:|---|---|
| `_java` | 8 301 258 588 B | 1 264 | **Borrada por el dueño** (2026-12-06) tras auditoría: 84/84 publicados y verificados; 73 instaladores + 3 árboles en 3 ZIP + 1 árbol de GlassFish (en `_Servers`) | commit `1b253d2`, `ops/reports/java-serve-verify.json`, `ops/records/`, CSV |
| `_lib` | 16 834 431 B | 2 | **Publicada**: `jakarta-struts-1.1.zip`. El «jar» de Grizzly es un alias de macOS (no un JAR) y no se publica | commit `d634977`, CSV |
| `_ide` | 12 888 676 846 B | 58 | **Publicada**: 32 artefactos (12 842 716 988 B) + el `j2sdk-1_4_1_02` ya publicado en `java-se`. 6 archivos en material separado (referencias internas). 4 archivos excluidos con motivo | commit `d634977`, `lib-ide-upload-manifest*.json`, `ops/records/`, CSV |
| `_images` | 340 879 296 B | 1 847 | **Pendiente**: clon del repo público `oracle/docker-images` (incluye `.git`) + `OracleDB11XE/oracle-xe-11.2.0…rpm.zip` (315,9 MB) | — |
| `_db` | 16 567 347 972 B | 6 883 | **Pendiente**: MS SQL, MySQL, OracleDB (15,6 GB), Pointbase, PostgreSQL, SQL Assistant, SQL Developer, SQLite, SQLWave, SquirrelSQL, Derby | — |
| `_Servers` | 12 265 244 797 B | 22 277 | **Pendiente**: Access Manager 7.1, Directory Server 5.2, IdM, JEE/GlassFish, WebLogic (4,9 GB), Node 8, Payara Micro, WAMP, `REF.zip` | — |

## Se puede borrar ya

- **`_lib`**: 1 artefacto publicado y verificado; el otro es un alias documentado.
- **`_ide`**: 32 artefactos publicados y verificados; el JDK de Sun ONE ya estaba
 publicado en `java-se`; los 6 archivos reservados están copiados en
 la carpeta privada (referencias internas) y los 4 excluidos están explicados en
 `docs/plans/2026-12-06-lib-ide-batch.md`. Nada de `_ide` se pierde.

## No borrar todavía

- **`_images`, `_db`, `_Servers`**: no se ha subido nada de estas carpetas. Su
 inventario y plan se escribirán en `docs/plans/` antes de tocarlas, igual que
 se hizo con Java y con `_lib`/`_ide`.

## material reservado

Los material reservado, revisiones, material reservado y material reservado de este lote están en
`software-tools/la carpeta privada ` con su `INVENTORY.md` y hashes. Nunca se
publican; el ZIP de JCreator Pro 2.5 se reconstruyó sin `archivo reservado` ni su material reservado.
