# HANDOFF — cómo continuar

## Estado

**Cifras vigentes (2026-12-10):** catálogo **235 fichas / 69 familias**; e2e **70/70**; sitemap **238**; `ops.sqlite` **549 filas** (191 herramientas con descargas, 446 alojadas). Lote del día: **AdvPassw** — 6 fichas nuevas (AccessRecovery 1.0 y cinco recuperadores de Elcomsoft: ACEPR, ARCHPR, AOLPR, APDFPR y ARPR); **9 artefactos (22 845 629 B)** subidos por FTPS con read-back **9/9** (SHA-256 idéntico), registrados por el panel (9/9) y verificados por HTTP (200 con cookie, 403 sin ella); **9 registros Variorum** emitidos desde los bytes servidos; cuarentena **ADV-001…ADV-051** en `_private/keys-wares/advpassw/`; copia íntegra del lote en `/mnt/thoth/backups/advpassw-2026-12-10/AdvPassw-original.tar.zst` (25 575 856 B, sha256 `50fc5171…`); excluidos Excel 97, ICQ, Office 2000 y QuickBooks (solo release «cracked», sin instalador limpio). Plan y cifras del lote en [docs/plans/2026-12-10-advpassw-batch.md](../docs/plans/2026-12-10-advpassw-batch.md).

**Estado anterior (2026-12-07):** Lotes del día: `_db` (**39 artefactos, 14 013 208 097 B**) y `_Servers` (**55 artefactos, 7 465 245 135 B**), ambos con read-back FTP completo, registros Variorum y descarga HTTP de muestra. 12 fichas nuevas de servidores e identidad; `oracle-directory-server` queda sin descarga por un CRC error en el ZIP original. Alta JWSDP: 4 artefactos (64 754 453 B). Alta XDK/VC7: 2 artefactos (19 166 018 B), catálogo 229/69 y `ops.sqlite` 540 filas (185/437); 57 archivos de keys del lote DVD movidos a `_private/keys-wares/dvd-procesado/`. Cuarentena KW-046…KW-052. Siguen pendientes `_images` (clon `oracle/docker-images`, no artefacto) y el borrado de los orígenes `_dvd` y `_db` por confirmación del dueño; `_Servers` fue eliminado por el dueño el 2026-12-07; con la carpeta se perdió el ZIP corrupto del Directory Server antes de conseguir una copia limpia (solo quedan tamaño y SHA-256); detalle en [ops/reports/dsee-clean-search.md](../ops/reports/dsee-clean-search.md).

**Estado histórico (2026-10-15):** `https://software-tools.pcabrera.com/` (2026-10-05): URLs limpias, indexable, admin en `/admin` (pass de producción rotada 2026-10-15 → BWS `H_SOFTWARE_TOOLS_ADMIN_PASS`; `app_secret` en `H_SOFTWARE_TOOLS_APP_SECRET`). `/proto/` sigue vivo como sandbox noindex. E2E **70/70**. Catálogo: **83 fichas** (lote `_diagram` 2026-10-15: Axon, Balsamiq, MindManager, PersonalBrain, TheBrain 8, UMLet, System Mechanic — más **Program CC** 2026-10-15, **SETI@home**, **BrainWave Generator** y **Código B** 2026-11-27, **Copernic 2001 Pro**, los lotes `_net` y `_Audio` 2026-11-28: AudioSphere, BS.Player, Cool Edit Pro, FractMus, ICDDB y LP Ripper, el lote `_doc`: PDF-XChange, Scrivener, WinPDFEditor y Criptext, y el lote `_Video`: QuickTime, RealOne Player, ViPlay, I-VCDP y PAE; años borrador pendientes de tu revisión). Descargas: Sitio oficial (público) + Colección privada tras **contraseña general** (rotada 2026-10-15; el valor vive en BWS `H_SOFTWARE_TOOLS_DL_PASS` — proyecto hermes-evo) — **152 filas** (netbeans 46, gel 18, +7 nuevas ×2 alojado/enlace, +13 referencias de primera/última versión, +`program-cc/cc.zip`, +`seti-at-home` 2026-11-27: 1 alojada + 1 enlace, +`brainwave-generator`: 1 alojada + 2 enlaces, +`codigo-b`: 1 alojada + 2 enlaces, +`copernic-2001`: 1 alojada + 2 enlaces, + lote `_net` 2026-11-28: 7 alojadas + 7 enlaces, +`audiosphere`: 1 alojada + 1 enlace, + lote `_Audio` 2026-11-28: bs-player 1+1, cool-edit-pro 1+2, fractmus 1+1, icddb 1+1, lp-ripper 1+1, + lote `_doc` 2026-11-28: pdf-xchange 7+1, scrivener 1+1, winpdf-editor 1+1, criptext 1+0, + lote `_Video` 2026-11-28: quicktime 1+1, realone-player 1+1, viplay 1+1, i-vcdp 1+1, pae 1+0) y 40 binarios nuevos (371 MB + CC.zip + SETIhome + bwgen31 + Código B + Copernic + 7 del lote `_net` + 6 del lote `_Audio` + 10 del lote `_doc` + 5 del lote `_Video`). GitHub Pages: **retirado** por el dueño (2026-10-15). Pendiente del dueño: revisar los años borrador; decidir mirror físico de `downloads/` (~7.2 GB) — el respaldo activo es el inventario con sha256.

## Variorum (registros de artefactos)

`ops/records/` guarda un registro Variorum por artefacto **rehasheado desde los bytes servidos** (hoy: `Gel86a.zip`, `SETIhome_3.03_Windows.exe`, `bwgen31.exe`, `codigo-b-3.0-2003.zip`, `copernic-2001-pro-5.0.zip`, los siete del lote `_net` — NetFileServer, Teleport Pro, WS_FTP LE/Pro, Bandwidth Monitor Pro, Mobile Net Switch y VNC —, los seis del lote `_Audio` — AudioSphere, BS.Player, Cool Edit Pro, FractMus, ICDDB y LP Ripper —, los diez del lote `_doc` — PDF-XChange, Scrivener, WinPDFEditor y Criptext — los cinco del lote `_Video` — QuickTime, RealOne Player, ViPlay, I-VCDP y PAE — los **84 del lote Java** (`java-se`, `java-ee`, `javafx`), rehasheados desde los bytes servidos el 2026-12-06, los **39 del lote `_db`** (bases de datos) y los **55 del lote `_Servers`** (servidores e identidad), rehasheados el 2026-12-07, y los **9 del lote AdvPassw**, rehasheados el 2026-12-10). Se emite y comprueba con `python3 ops/tools/variorum_record.py stamp|check`; el digest nunca se copia del panel, se calcula del archivo (ver [docs/variorum.md](../docs/variorum.md)). Las filas restantes se registrarán al re-verificarlas una a una — no antes.

## Recetas

```bash
# Flujo de contenido (cualquier cambio de fichas)
python3 ops/tools/import_catalog.py && python3 ops/tools/verify_parity.py   # PARIDAD OK obligatorio

# Inventario de respaldo de descargas (solo lectura; ST_ADMIN_PASS vía env/BWS)
ST_BASE=https://software-tools.pcabrera.com ST_ADMIN_PASS=... python3 ops/tools/downloads_inventory.py

# v3 en local (Docker php:8.1 + SQLite)
docker run --rm -d --name st-proto -p 127.0.0.1:8091:8091 -v "$PWD":/srv -w /srv php:8.1-cli php -S 0.0.0.0:8091 -t app/public
# → http://127.0.0.1:8091/  (home = mapa dendrita; ?static desactiva animaciones)

# E2E local (borrar ops.sqlite antes por el rate-limit de login)
rm -f app/data/ops.sqlite && bash ops/tests/e2e.sh     # esperar 70/70 (default dev-admin-2026:
# el hash dev de app/server/config.local.php DEBE validar esa pass o el login falla en cascada)

# Desplegar (credenciales BWS en runtime; NUNCA sube secretos ni datos vivos)
python3 ops/deploy/deploy.py                     # sandbox /proto/
python3 ops/deploy/deploy.py --catalog           # + catálogo (solo tras exportar ediciones vivas)
python3 ops/deploy/deploy.py --root --catalog    # producción (raíz); el catálogo sube ANTES del código (desde 173c0e2); renombra a _bak-* si reaparecen
# config viva (admin pass/app_secret): no hay script en el repo (los de cap/ se retiraron en la limpieza) —
# patrón: openssl rand → password_hash (php:8.1, env nunca argv) → config.local.php (comillas simples) → FTP; valores SIEMPRE a BWS
```

## Cuidados

- **`--catalog` solo tras exportar ediciones vivas** del admin (nunca pisar la BD del server).
- `downloads/` y `assets/tools/` del server son del dueño: no se suben ni se borran (archivos grandes por FTP manual).
- La BD de catálogo **se regenera** desde las fichas .md.
- Secretos solo en BWS o `config.local.php` (gitignored, excluido del deploy). La raíz tiene `noindex=false` + `url_style=pretty`; el sandbox `/proto/` usa defaults (noindex, query-style).
- `.htaccess` de la raíz: rewrite LiteSpeed `index.php?p=$1` (QSA). En `data/` y `downloads/`: deny total.
- Round-trip: fichas con newline final (`ops/tools/fix_trailing_newlines.py`); tags/related por rowid (orden Markdown).
- El login renderiza el token CSRF dos veces (login + logout del layout): al extraer con grep usar `head -1`.
- Arte (ADR-010): `st_tool_art()` (server) y `window.stArt(t, icons)` (JS); mapa `icons` = `Ops::iconMap()`; monogramas por década en `scale.css`. (El zoom por década vivía en Cinta/Línea — retirados con el mapa, ADR-012.)
- GitHub Pages: **retirado por el dueño** (2026-10-15; la URL responde 404). `pages-build-deployment` es workflow de sistema.
- **Nombres de archivo servidos**: solo `[A-Za-z0-9._-]`. Comas/paréntesis los rechaza `safeRel` (registro admin) y los espacios (%20) los bloquea el WAF del hosting (403 con HTML del proveedor, distinguible del `403` plano de la app). Renombrar ANTES de subir/registrar.
- **Catálogo al servidor**: STOR a `data/catalog.sqlite.uploading` + verificar tamaño + RENAME; `deploy.py --catalog` STOREA directo a `data/catalog.sqlite` — evitarlo o asumir el riesgo de truncado.
- Bucket `dlkey` (unlock de descargas): 5 intentos/600 s por ip (los bloqueados NO se registran — no gastan ventana). Para verificar el streamer: UN unlock y muchas lecturas.