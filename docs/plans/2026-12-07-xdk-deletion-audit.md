# XDK, cuarentena de keys y auditoría de borrado (2026-12-07)

## Publicado

- **`xbox-xdk`** — ficha nueva con dos artefactos:
  - `xdk-tools.zip` — 2 974 140 B — Variorum `7c5621d4dc0f`.
  - `vc7-compiler-xbox.zip` — 16 191 878 B — Variorum `45f346c24ab8`.
- Ambos subidos por FTPS, registrados en el panel, verificados por read-back
  FTP y descarga HTTP con SHA-256 idéntico (403 sin cookie / 200 con cookie).
- Licencia: Microsoft SDK propietario, no redistribuible; copia privada de
  archivo personal.

## Cuarentena

- **57 archivos** movidos desde `dvd-procesado-SUBIDO-Y-DOCUMENTADO-2026-11-27`
  a `_private/keys-wares/dvd-procesado/`: keygens, cracks, seriales, NFOs/DIZ
  de release y los ejecutables parcheados de 1Click DVD Ripper y #1 DVD Ripper.
- Índice con ruta original, tamaño, SHA-256 y tipo:
  [`_private/keys-wares/dvd-procesado/INDEX.md`](../../_private/keys-wares/dvd-procesado/INDEX.md)
  (fuera de Git).
- No queda ningún `_claves/` en `dvd-procesado`. Solo quedan dos falsos
  positivos inocuos: `PowerDVD .../campaign.nfo` (marketing) y
  `AviSynth .../VSFilter.info` (filtro).

## Qué se puede borrar ya

| Carpeta | Tamaño | ¿Borrar? | Evidencia |
|---|---:|---|---|
| `_dev/_db` | 16,57 GB | **Sí** | 39/39 artefactos subidos y verificados; 39 Variorum. |
| `_dev/_Servers` | 12,27 GB | **Sí** | 55/55 artefactos subidos y verificados; 55 Variorum. |
| `_dev/_ide` | 12,89 GB | **Sí** | 32/32 artefactos subidos y verificados; 32 Variorum. |
| `_dev/_lib` | 0,02 GB | **Sí** | `jakarta-struts-1.1.zip` publicado; el «jar» `grizzly-websockets-1.9.50-fix.jar` es un alias de macOS sin valor. |
| `_dev/_images` | 0,34 GB | **Sí** | El RPM de Oracle XE ya se publicó; `docker-images` es un clon de referencia, no un artefacto. |
| `_dev-stage` | 0,44 GB | **Sí** | Paquetes de staging duplicados de `_java` y `_lib/ide`, ya subidos. |
| `_Misc-PROCESADO…2026-11-27` | 0,04 GB | **Sí** | Lote cerrado y marcado como procesado. |
| `dvd-procesado…2026-11-27` | 0,49 GB | **No todavía** | Es la única copia de documentación, fuentes, cascarones y ejecutables no publicados. Todo el software publicable ya está en el servidor y los keys en cuarentena; si no te importa perder ese resto documental, entonces sí. |

`_dvd` ya no existe: el original se borró. No hay que hacer nada con él.

## Qué no se toca

- `AdvPassw` — lote de recuperación de contraseñas sin procesar; 30,9 MB y 41 archivos sensibles.
- `Lo que soltamos` — audio, no software.
- `mac-mount-thoth`, `yourls_url.sql` — no son lotes de software.
- `dvd-procesado` — conservar hasta que decidas sobre el resto documental.
