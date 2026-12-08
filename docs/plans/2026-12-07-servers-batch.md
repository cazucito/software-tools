# Lote `_Servers` — inventario y plan (2026-12-07)

Origen: `/mnt/thoth/incoming/_dev/_Servers` — **12 265 244 797 B (11,4 GiB), 22 277 archivos**.
El lote se trabaja por familias y con la regla del dueño: todo lo publicable va a la
colección privada, se documenta y no se borra el original.

## Productos identificados

| Ficha | Versiones / piezas | Aprox. |
|---|---|---:|
| `oracle-access-manager` | Access Manager 7.1 Update 1 | 175 MB |
| `oracle-directory-server` | Directory Server 5.2 Patch 4 (Windows) | 46 MB |
| `oracle-identity-manager` | 6 (2008), 7.0, 8.0, L10N, guía, plugin IDE 8.1, REF | 831 MB |
| `oracle-weblogic-server` | 12.1.1, 12.1.2, 12.1.3, 12.2.1.0/1.1/1.3/1.4 | 5,5 GB |
| `glassfish` | 2 (b41d), 3.1, 3.1.2, 3.1.2.2, 4.1.1, 4.1.2, 5.0, 5.0 Web | 717 MB |
| `apache-tomcat` | 4.1.18, 5.5.9, 8.0.27, 8.0.38, 8.5.51, 9.0.31, 10.0.0-M1 | 130 MB |
| `jboss` | AS 4.0.2, EAP 6.2, guías | 237 MB |
| `caucho-resin` | 2.1.17, 3.0.22, 3.1.7a | 29 MB |
| `apache-ant` | Jakarta Ant 1.4.1, Ant 1.7.0 (bin/src) | 29 MB |
| `nodejs` | 8.11.3 LTS (Carbon) | 17 MB |
| `payara-micro` | 5.194 | 79 MB |
| `wampserver` | 3.0.6 x64 | 220 MB |

## Ya publicado (no se duplica)

El lote Java ya publicó y verificó, desde `_Servers`: `j2eesdk-1_4_2005Q1`,
`java_es-5-ga` y `java_es-5u1-ga`, `javaws-1_0_1_02`, los RPM de JDK 8u72 de
WebLogic y el árbol JDK 8u77 de GlassFish. Se excluyen de este lote.

## Exclusiones documentadas

- **`ds.5.2.P4.Windows.full.zip`**: 7 miembros dañados (CRC/datos):
  `setup_data/base/nsbasesys.zip`, `jpishare.dll`, `msvcrt.dll`,
  `NPJava11.dll`, `NPJava12.dll`, `NPJava13.dll` e `i18n.jar`; no se publica.
  El original se eliminó con `_dev/_Servers` el 2026-12-07 antes de obtener
  una copia limpia; quedan tamaño y SHA-256 como referencia.
- **Árboles extraídos**: `GlassFishV41/GF`, `GlassFish/GF4_1_1`,
  `GlassFish/glassfish-4.1.1/`, `glassfish/`, `glassfish4/`, `glassfish5/`,
  `weblogic/wls/` e `IDM_8_0_0_0/` son instalaciones desplegadas que duplican
  los ZIP/instaladores. No se publican; algunos contienen dominios y
  credenciales personales.
- **`weblogic/domain/`**: dominio personal con `fileRealm.properties`,
  `boot.properties`, keystores y `SerializedSystemIni.dat`. No se publica.
- **`jee/PipeWorldFull.exe`**: es un juego (`Pipe World`, 2007), no un
  servidor; no pertenece al catálogo de este lote.
- **Duplicados exactos**: `jee/glassfish-4.1.2.zip` = `GlassFish/glassfish-4.1.2.zip`;
  `jee/Tomcat/tomcat559.zip` = `jee/tomcat559.zip`;
  `WL/fmw_12.2.1.0.0_wls_quick_Disk1_1of1.zip` contiene el mismo JAR que
  `WL/fmw_12.2.1.0.0_wls_quick.jar`; `IDM8_Installing (2).zip` repite la guía.
- **Documentación suelta** (`IdM_docs/`, PDFs de JBoss y GlassFish): se
  conserva en el original; no se sube como binario.

## Empaquetado

- `tomcat4118.zip` y `apache-tomcat-8.0.27.zip`: árboles sin ZIP oficial, sin
  `logs/`, `work/` ni `temp/`.
- Los RAR de Identity Manager 6/7 y Resin 3.1.7a se conservan tal cual: 7z no
  puede verificar todos sus métodos de compresión en este equipo; el read-back
  FTP sí verifica los bytes servidos.

## Resultado previsto

**55 artefactos, 7 465 245 135 B (7,46 GB)**, 12 fichas nuevas y 68 familias en
el catálogo. El detalle por archivo vive en
[`ops/reports/servers-upload-manifest.json`](../reports/servers-upload-manifest.json).

## Resultado (2026-12-07)

- **55 artefactos, 7 465 245 135 B** subidos por FTPS y registrados por el panel.
- **55/55** verificados por read-back FTP con SHA-256 idéntico al manifiesto; **55 registros Variorum** emitidos desde los bytes servidos.
- Muestra HTTP: `payara-micro/payaramicro5194.jar` responde **403** sin cookie y **200** con la contraseña general, con SHA-256 idéntico.
- `ops.sqlite`: **534 filas** (183 herramientas con descargas, 431 alojadas).
- `oracle-directory-server` queda con ficha y **sin fila de descarga**: el ZIP original tiene un CRC error en el JRE embebido.
