# Lote AdvPassw — estrategia de publicación

Fecha: 2026-12-10 · Origen: `/mnt/thoth/incoming/AdvPassw` · Destino: `downloads/<slug>/` en producción

## Contexto

La carpeta trae **68 archivos / 14 carpetas / ~30 MB**: recuperadores de contraseñas de **Elcomsoft** («Advanced * Password Recovery», 1999-2013) más **AccessRecovery 1.0** (recuperación de datos de bases Access dañadas, no de contraseñas). Casi todo son distribuciones no oficiales de distintos orígenes, con material reservado y ejecutables modificados.

Trabajo previo ya hecho en el árbol de trabajo (sin commit): seis fichas borrador y la reciprocidad de `related`.

| Ficha | Producto | Año (borrador) |
|---|---|---|
| `accessrecovery` | AccessRecovery 1.0 | 2001 |
| `advanced-ace-password-recovery` | ACEPR 1.01 | 2000 |
| `advanced-archive-password-recovery` | ARCHPR (beta 2001 → MSI 2013) | 2001 |
| `advanced-outlook-password-recovery` | AOLPR 1.11 | 2000 |
| `advanced-pdf-password-recovery` | APDFPR Pro 5.0.48.204 | 2008 |
| `advanced-rar-password-recovery` | ARPR 1.50 / 1.11 | 2001 |

Verificado hoy: `import_catalog.py` → **235 fichas / 69 familias** y `verify_parity.py` → **PARIDAD OK**. Las notas de fechas de ACEPR y AOLPR se corrigieron (fecha del instalador ≠ fecha de la distribución) y se retiró la atribución no verificada de AccessRecovery a «Concept Data».

## Qué se publica — 9 artefactos, 22 845 629 B

Solo instaladores del fabricante, verificados por CRC32 contra el contenedor de origen:

| Slug | Versión | Archivo remoto | Bytes | SHA-256 |
|---|---|---|---|---|
| `accessrecovery` | 1.0 | `accessrecovery-1.0.exe` | 707 566 | `205a6336fb96450f…` |
| `advanced-ace-password-recovery` | 1.01 | `advanced-ace-password-recovery-1.01.exe` | 592 356 | `a11d13d6a4d21793…` |
| `advanced-archive-password-recovery` | 1.0 beta 4 b135 | `archpr-1.0-beta4-build135.exe` | 735 815 | `e79f766a0a58876f…` |
| `advanced-archive-password-recovery` | 4.53 | `archpr-4.53.zip` | 2 394 782 | `13b54d37dc300821…` |
| `advanced-archive-password-recovery` | 4.54.48.45 | `archpr-4.54.48.45.msi` | 8 435 712 | `a0132b1514481aee…` |
| `advanced-archive-password-recovery` | 4.54.55.0 | `archpr-4.54.55.0.msi` | 5 745 152 | `c2252106250857ef…` |
| `advanced-outlook-password-recovery` | 1.11 | `advanced-outlook-password-recovery-1.11.exe` | 639 898 | `29e3193d03396fd6…` |
| `advanced-pdf-password-recovery` | 5.0.48.204 | `advanced-pdf-password-recovery-5.0.48.204.exe` | 2 214 440 | `0a9219a50c7db9cc…` |
| `advanced-rar-password-recovery` | 1.50 | `advanced-rar-password-recovery-1.50.exe` | 1 379 908 | `3f2775b3a6de5e8f…` |

Procedencia:

- `arsetup.exe` extraído de `AccessRecovery v1.0/archivo reservado` (CRC32 `3E99A9EA`).
- `setup.exe` extraído de `Advanced ACE Password Recovery v1.01/archivo reservado` (CRC32 `DED54408`).
- `setup.exe` extraído de `Advanced Outlook Password Recovery v1.11/archivo reservado` (CRC32 `12E92098`).
- `setup.exe` extraído de `Advanced Archive Password Recovery v1.0 Beta/archivo reservado` (CRC32 `1F376D77`).
- `setup.exe` extraído de `Advanced Rar Password Recovery Arpr 1.50 archivo reservado` (CRC32 `2441B011`).
- ZIP 4.53 del fabricante (`archpr.zip`) íntegro (`unzip -t` OK); el `setup.exe` suelto de la misma versión es **idéntico** (sha256 `8966a662…`).
- MSI: `archpr_setup_en.msi` = 4.54.55.1642; `archpr_setup_en (2).msi` = 4.54.48.45 (`7z t` OK).
- APDFPR: `APDFPR.EXE` interno 5.00.48.204 (2008-11-25); las dos copias del instalador son idénticas (`0a9219a5…`), se publica una.

Los RAR antiguos (`m5:20`) **no** se extraen con `7z` ni con `unrar-free` (este último escribe archivos de 0 bytes): usar `unar` y validar CRC32.

## Qué queda fuera del catálogo — 4 productos

| Producto | Contenido | Motivo |
|---|---|---|
| Advanced Excel 97 Password Recovery v1.31 | `archivo reservado` + material reservado | Solo release no oficial: no hay instalador limpio |
| Advanced ICQ Password Recovery v1.0 | `archivo reservado` + material reservado + `acqpr.zip` (solo readme/licencia/order) | Ibíd.; el ZIP no trae binario |
| Advanced Office 2000 Password Recovery v1.02 | `archivo reservado` + material reservado | Ibíd. |
| Advanced QuickBooks Password Recovery v1.05 | material reservado + `aqbpr.zip` (solo docs) | Ibíd. |

No abren ficha: un distribución no oficial con ejecutable modificados no se publica, y los ZIP de documentación no aportan artefacto. Se documentan aquí y en el reporte final.

## material separado — la carpeta privada

Gitignored; índice con hashes, nunca al catálogo ni al servidor:

- **material reservado (5):** `archivo reservado`, `archivo reservado`, `AdvancedPDFPasswordReccovery_18/archivo reservado`, `A-PDF-P-R-Pro-5.0.48.204/archivo reservado`, más `archivo reservado`.
- **material reservado (36):** todos los `*.material reservado` y `*.material reservado` del lote. `AccessRecovery v1.0/archivo reservado` contiene además un material reservado.
- **Ejecutables modificados / loaders:** `archivo reservado`, `archivo reservado`, `archivo reservado`, `archivo reservado` ×5.
- **Contenedor con material reservado:** `Advanced Rar Password Recovery Arpr 1.50 archivo reservado` (lleva `archivo reservado` con `archivo reservado`).

Los `archpr.log` / `arpr.log` no son sensibles pero contienen rutas personales: no se publican ni se enlazan; quedan en la carpeta del lote.

## Pasos de ejecución

1. **Pre-flight**: repetir `import_catalog.py` + `verify_parity.py`; revalidar CRC32 con `unar` y `7z t` de ZIP/MSI.
2. **material separado**: mover lo sensible a la carpeta privada, escribir `INVENTORY.md` + hashes.
3. **Manifiesto**: `ops/reports/advpassw-upload-manifest.json` (9 filas: slug, origen, remoto, bytes, sha256, versión, año).
4. **Catálogo primero**: confirmar 0 pendientes de export en `/admin/home`; desplegar el código con `deploy.py --root` (sin `--catalog`) y subir `catalog.sqlite` en modo atómico (`.uploading` + `RENAME`); verificar `/tools/<slug>` 200 antes de registrar.
5. **Subida**: `scripts/batch_upload.py --manifest …` (FTPS, read-back y sha256 por archivo).
6. **Registro**: `scripts/batch_register.py --manifest …` (`version`, `variant`, `year`, `license_note`, `source_url`).
7. **Live**: un solo unlock con la pass de BWS; descarga HTTP 200 + sha256 idéntico por artefacto.
8. **Variorum**: 9 registros desde los bytes servidos (`variorum_record.py stamp` + `check`).
9. **Conteos y e2e**: `downloads_inventory.py`, actualizar `AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/SPEC.md`, `.agents/CONTEXT.md`, `ops/tests/README.md` y las aserciones de `ops/tests/e2e.sh`; correr e2e local (70/70).
10. **Commit/push**: Conventional Commit en inglés, cuerpo detallado; `HEAD = origin/main`.
11. **Cierre**: renombrar la carpeta a `AdvPassw-PROCESADO-SUBIDO-Y-DOCUMENTADO-2026-12-10` con `ESTADO.txt`; **no borrar originales**.
12. **Linear**: comentar el cierre en la incidencia del lote con las cifras y los enlaces.

## Conteos esperados

- Catálogo: **229 → 235 fichas**; familias **69** (sin altas: `mantenimiento` y `seguridad` ya existen).
- Sitemap: **232 → 238**; bundle: **229 → 235**; `ST_DATA`: **235 · 69**.
- `ops.sqlite`: **540 → 549 filas** (185 → **191** herramientas con descargas; 437 → **446** alojadas).
- e2e: 70/70 con las seis cifras actualizadas.
- Variorum: **9** registros nuevos.

## Riesgos y trampas

- **`unrar` en Hermeso es `unrar-free`** y produce archivos de 0 bytes con RAR 2.x: usar `unar` y comprobar CRC32 contra `7z l -slt`.
- **Orden obligatorio catálogo → registro**: `/admin/downloads/<slug>` devuelve 404 si la ficha no está desplegada.
- **MSI**: `deploy.py --catalog` STOREA directo; preferir `.uploading` + `RENAME` para `catalog.sqlite`.
- **Nombres**: solo `[A-Za-z0-9._-]`; los espacios los bloquea el WAF.
- **`ALLOWED_EXT`** ya incluye `exe`, `msi`, `zip`; no hace falta tocar código.
- **`verSort`**: en ARCHPR las etiquetas numéricas (4.53 / 4.54.x) ordenan bien y la beta con letras cae al final por año; no mezclar una etiqueta numérica antigua.
- **El original no se borra**: la carpeta queda renombrada y con `ESTADO.txt`.

## Rollback

`git revert` del commit del lote; los 9 archivos quedan en `downloads/` sin fila registrada (invisibles en la ficha) y se pueden retirar por FTP si el dueño lo pide. Las fichas se pueden despublicar con `published: false` y reimportar.

## Estimación

Una sesión corta: ~22,8 MB de subida y 9 registros. El cuello de botella es el FTP del hosting en horas pico, no el volumen.
