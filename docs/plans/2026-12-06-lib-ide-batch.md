# Lote `_lib` y `_ide` — inventario y plan (2026-12-06)

Origen: `/mnt/thoth/incoming/_dev/_lib` (17 MB, 2 archivos) y `_dev/_ide`
(13 GB, 58 archivos sueltos y 15 carpetas). Decisión del dueño: **todo se sube a
la colección privada y se documenta; no se pierde ninguna versión**.

## Inventario

- `_lib`: `jakarta-struts-1.1.zip` (16,8 MB) y `grizzly-websockets-1.9.50-fix.jar`
 (44 KB). El «jar» es en realidad un **alias de macOS** (`file` lo identifica
 como MacOS Alias file): no es un JAR utilizable. Se conserva el original y se
 documenta; no se publica como binario.
- `_ide`: 54 archivos publicables, **12 882 028 033 B**, agrupados en 22 fichas
 nuevas más tres fichas existentes (`atom`, `eclipse`, `visual-studio`).

### Productos nuevos

| Ficha | Artefactos | Año |
|---|---|---|
| `sun-java-studio-creator` | Creator 2 Update 1 | 2006 |
| `sun-one-studio` | Studio 5 Update 1 SE | 2003 |
| `forte-for-java` | Forte for Java CE | 2000 |
| `jcreator` | Pro 3.10 + Pro 2.5 (zip limpio) | 2003 / 2001 |
| `jdeveloper` | 12.2.1.3 (.bin y .zip, Linux) | 2017 |
| `magicdraw` | 15.5 CE (instalador + no-install) | 2007 |
| `enterprise-architect` | 6.1.791 (trial) | 2006 |
| `together-architect` | Together Architect 1.0 | 2002 |
| `fujaba` | Tool Suite 4.3.1 (árbol) | 2005 |
| `poseidon` | Poseidon for UML 2.5 CE | 2004 |
| `visual-paradigm` | VP for UML SE 2004 | 2004 |
| `soapui` | SoapUI 5.4.0 (Linux) | 2017 |
| `spring-tool-suite` | STS 3.9.11 (Eclipse 4.12) | 2019 |
| `bluej` | BlueJ 3.1.0 | 2010 |
| `nvu` | Nvu 1.0 | 2005 |
| `scene-builder` | Scene Builder 1.1 y 2.0 | 2013 / 2014 |
| `abagui-builder` | ABA GUI Builder 1.8.1 | 2005 |
| `savvion-process-modeler` | Process Modeler (zip) | 2003 |
| `bluetooth-suite` | IVT Bluetooth Suite 8.0.1.316 | 2013 |
| `oracle-linux` | Oracle Linux 7.0 Server y 7.0 (ISOs) | 2014 |
| `jakarta-struts` | Jakarta Struts 1.1 | 2003 |
| `oepe` | OEPE 12.1.2.3 y 12.2.1.8 | 2014 / 2016 |

Artefactos que se suman a fichas existentes: Atom 1.29.0, Eclipse Installer
2021-06 y Eclipse Galileo 3.5, Visual Studio 2012 Ultimate (español).

## material reservado (material separado, no se publica)

| Archivo | Producto | Tipo |
|---|---|---|
| `educationz/archivo reservado` + `ror.wri` | Borland Together | material reservado + material reservado |
| `educationz/archivo reservado` + `archivo reservado` | Enterprise Architect | revisiones + material reservado |
| `archivo reservado` + `s1s5u1se-win-en.exe.info` | Sun ONE Studio | material reservado no oficial |
| `archivo reservado` + `archivo reservado` (dentro del zip) | JCreator Pro 2.5 | material reservado + material reservado |

El ZIP de JCreator Pro 2.5 se reconstruye sin esos dos miembros y se publica la
copia limpia (`jcreator-pro-2.5.zip`); el original no se toca.

## Exclusiones documentadas (no son pérdida de versión)

- **`grizzly-websockets-1.9.50-fix.jar`**: alias de macOS, no un JAR. El original
 queda en `_lib`; se documenta aquí y en el reporte del lote.
- **`SoapUI/default-soapui-workspace.xml` y `soapui-settings.xml`**: ajustes
 personales del entorno (no software). No se publican; quedan en el original.
- **`MagicDraw/community_readme.html` y `notes.html`**: documentación del
 fabricante ya incluida en el ZIP `MD_UML_155_CE_no_install.zip`. No abren fila.

## Licencias que requieren decisión del dueño

- `VS2012_ULT_esn.iso` (Microsoft, propietario): se sube a la **colección
 privada** con nota de licencia, siguiendo la instrucción de no perder ningún
 artefacto. No es una imagen redistribuible.
- `Enterprise Architect 6.1` es el instalador **trial de 30 días** original, y
 `Together Architect`/`JCreator` son ediciones comerciales de la época. Se
 publican como copia privada con su nota, sin material reservado.

## Verificación

- 32 artefactos en manifiesto (`ops/reports/lib-ide-upload-manifest.json`), con
 SHA-256 local; subida FTPS resumible (`dev_batch_ops.py upload`); registro por
 panel para que el servidor calcule el hash de los bytes en disco; read-back
 FTP + registro Variorum por artefacto.
