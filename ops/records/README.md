# ops/records/ — registros Variorum

Un **registro Variorum** es un sidecar JSON que identifica un artefacto por el `sha256` de sus bytes y dice qué etiqueta de versión le da el proyecto. La especificación es pública: <https://github.com/kaelaxiom/variorum>.

Este directorio guarda un registro por cada artefacto del archivo que se ha podido **hashear desde sus propios bytes**. El nombre de cada archivo es `<12 hex del digest>.variorum.json` (regla `CORE-13` del estándar), así que dos registros nunca colisionan aunque describan archivos homónimos.

| Registro | Artefacto | Etiqueta | Tamaño |
|---|---|---|---|
| [`fc0cadf23dc1.variorum.json`](fc0cadf23dc1.variorum.json) | `Gel86a.zip` — instalador final de GEL 8.6a (2002) | `custom` 8.6 | 2 520 484 B |
| [`4d89ad1eb9ab.variorum.json`](4d89ad1eb9ab.variorum.json) | `SETIhome_3.03_Windows.exe` — instalador del cliente SETI@home 3.03 (diciembre 2000) | `custom` 3.03 | 793 600 B |
| [`6315041f0f96.variorum.json`](6315041f0f96.variorum.json) | `bwgen31.exe` — instalador de BrainWave Generator 3.1.12 (2005) | `custom` 3.1.12 | 1 207 296 B |
| [`04a867f3dc5e.variorum.json`](04a867f3dc5e.variorum.json) | `codigo-b-3.0-2003.zip` — instalador de Código B 3.0 (2003) | `custom` 3.0 | 49 366 010 B |
| [`4938757855a8.variorum.json`](4938757855a8.variorum.json) | `copernic-2001-pro-5.0.zip` — instalador de Copernic 2001 Pro 5.0 (2001) | `custom` 5.0 | 5 676 809 B |
| [`29ea7f607c1f.variorum.json`](29ea7f607c1f.variorum.json) | `netfileserver-6.7.5.zip` — NetFileServer 6.7.5 (2002) | `custom` 6.7.5 | 2 209 605 B |
| [`fca3fe010543.variorum.json`](fca3fe010543.variorum.json) | `Teleport_Pro_Installer.exe` — instalador de Teleport Pro (2003) | `custom` 2003 | 684 439 B |
| [`88d64f61c68c.variorum.json`](88d64f61c68c.variorum.json) | `ws_ftple.exe` — WS_FTP LE (2000) | `custom` LE | 707 072 B |
| [`9cb5f83e0004.variorum.json`](9cb5f83e0004.variorum.json) | `wsftppro_spanish.exe` — WS_FTP Pro 8.02 (2000) | `custom` 8.02 | 4 505 759 B |
| [`88767c6ce9d1.variorum.json`](88767c6ce9d1.variorum.json) | `Bmonitorpro.exe` — Bandwidth Monitor Pro (1999) | `custom` 2 | 1 085 440 B |
| [`5048db1fc4f3.variorum.json`](5048db1fc4f3.variorum.json) | `Mobilenetswitch2.msi` — Mobile Net Switch 2 (2004) | `custom` 2 | 2 866 688 B |
| [`f1d0b5f5b1a5.variorum.json`](f1d0b5f5b1a5.variorum.json) | `vnc-visores-2015-2017.zip` — visores RealVNC y TigerVNC | `custom` 2015-2017 | 36 598 629 B |
| [`6a49f9d05625.variorum.json`](6a49f9d05625.variorum.json) | `audiosphere-2.57.zip` — AudioSphere 2.57 (2001) | `custom` 2.57 | 653 289 B |
| [`668fd9ae06e8.variorum.json`](668fd9ae06e8.variorum.json) | `bsplayer-1.00.810.exe` — BS.Player 1.00.810 (2003) | `custom` 1.00.810 | 2 295 496 B |
| [`5b000331d89d.variorum.json`](5b000331d89d.variorum.json) | `cool-edit-pro-2.0-setup.exe` — Cool Edit Pro 2.0 (2002) | `custom` 2.0 | 20 281 344 B |
| [`24656f4f4fc2.variorum.json`](24656f4f4fc2.variorum.json) | `fractmus-2000.exe` — FractMus 2000 | `custom` 2000 | 913 920 B |
| [`e29dfdab6d07.variorum.json`](e29dfdab6d07.variorum.json) | `icddb-1999.zip` — ICDDB (I-ACDP) 1.0 | `custom` 1.0 | 211 492 B |
| [`9b4c00651db2.variorum.json`](9b4c00651db2.variorum.json) | `lp-ripper-3.1.0.exe` — LP Ripper 3.1.0 (2000) | `custom` 3.1.0 | 456 656 B |
| [`a602697719bc.variorum.json`](a602697719bc.variorum.json) | `pdfxchange-pro-5.0.272.exe` — PDF-XChange PRO 2012 | `custom` 5.0.272 | 54 070 112 B |
| [`d9504e4b2df9.variorum.json`](d9504e4b2df9.variorum.json) | `pdfxchange-lite-5.0.271.exe` — PDF-XChange Lite 2012 | `custom` 5.0.271 | 13 067 512 B |
| [`8acb6791cb14.variorum.json`](8acb6791cb14.variorum.json) | `pdfxchange-pro-5.0.272-x64.msi` — PDF-XChange PRO 2012 x64 | `custom` 5.0.272 | 51 949 568 B |
| [`457e75caa74a.variorum.json`](457e75caa74a.variorum.json) | `pdfxchange-editor-3.0.304.exe` — PDF-XChange Editor 3 | `custom` 3.0.304 | 35 993 256 B |
| [`8d1bc0fa711b.variorum.json`](8d1bc0fa711b.variorum.json) | `pdfxchange-viewer-2.5.207.exe` — PDF-XChange Viewer 2.5.207 | `custom` 2.5.207 | 19 447 048 B |
| [`1b2bf4dd6c14.variorum.json`](1b2bf4dd6c14.variorum.json) | `pdfxchange-viewer-2.5.321.exe` — PDF-XChange Viewer 2.5.321 | `custom` 2.5.321 | 18 006 000 B |
| [`4deb946efd07.variorum.json`](4deb946efd07.variorum.json) | `pdfxchange-viewer-portable-ocr-2012-11-01.paf.exe` — Viewer portátil + OCR | `custom` 2.5-2012-11-01 | 13 284 947 B |
| [`163adb3fdef7.variorum.json`](163adb3fdef7.variorum.json) | `scrivener-1.6.1.exe` — Scrivener 1.6.1 (2011) | `custom` 1.6.1 | 55 621 528 B |
| [`61e9a861fcfb.variorum.json`](61e9a861fcfb.variorum.json) | `winpdfeditor-2.0.1.exe` — WinPDFEditor 2.0.1 (2013) | `custom` 2.0.1 | 28 391 488 B |
| [`e6220f497b29.variorum.json`](e6220f497b29.variorum.json) | `criptext.exe` — Criptext (versión sin identificar) | `custom` desconocida | 300 032 B |
| [`78341ccb74f9.variorum.json`](78341ccb74f9.variorum.json) | `quicktime-6-installer.zip` — QuickTime 6 (instalador + caché) | `custom` 6 | 11 115 204 B |
| [`7f75a1eb123b.variorum.json`](7f75a1eb123b.variorum.json) | `realone-player-2-gold.exe` — RealOne Player 2 Gold | `custom` 2-Gold | 8 630 272 B |
| [`7aefeb29a01c.variorum.json`](7aefeb29a01c.variorum.json) | `viplay-2.09.exe` — ViPlay 2.09 | `custom` 2.09 | 1 037 257 B |
| [`553d9913bb5f.variorum.json`](553d9913bb5f.variorum.json) | `i-vcdp-1999.exe` — I-VCDP (1999) | `custom` 1999 | 1 234 944 B |
| [`b46c9032988b.variorum.json`](b46c9032988b.variorum.json) | `avisynth-1.04.zip` — AviSynth 1.04 | `custom` 1.04 | 1 456 566 B |
| [`373c4f233c1b.variorum.json`](373c4f233c1b.variorum.json) | `clonedvd-2.4.5.4.exe` — Elby CloneDVD 2.4.5.4 | `custom` 2.4.5.4 | 4 704 674 B |
| [`a1c45f7b44b0.variorum.json`](a1c45f7b44b0.variorum.json) | `dr-divx-1.0.2.exe` — Dr. DivX 1.0.2 | `custom` 1.0.2 | 11 522 048 B |
| [`abc890a3ab0c.variorum.json`](abc890a3ab0c.variorum.json) | `dvd-maestro-2.9.2915a.zip` — DVD Maestro 2.9.2915a (CD sin ejemplos) | `custom` 2.9.2915a | 65 921 635 B |
| [`621dbdfc4cd8.variorum.json`](621dbdfc4cd8.variorum.json) | `dvd-region-free-3.62.zip` — DVD Region-Free 3.62 | `custom` 3.62 | 860 316 B |
| [`eb2b029003e4.variorum.json`](eb2b029003e4.variorum.json) | `dvd-shrink-3.2.exe` — DVD Shrink 3.2 | `custom` 3.2 | 1 117 491 B |
| [`ee07be65159c.variorum.json`](ee07be65159c.variorum.json) | `dvd-x-copy-platinum-4.0.3.8.exe` — DVD X Copy Platinum 4.0.3.8 | `custom` 4.0.3.8 | 14 246 912 B |
| [`118c36310220.variorum.json`](118c36310220.variorum.json) | `dvd-x-copy-xpress-3.0.2.exe` — DVD X Copy Xpress 3.0.2 | `custom` 3.0.2 | 3 522 560 B |
| [`f1fafa8eb637.variorum.json`](f1fafa8eb637.variorum.json) | `dvd2avi-1.82.zip` — DVD2AVI 1.82 | `custom` 1.82 | 103 718 B |
| [`624dd4374a72.variorum.json`](624dd4374a72.variorum.json) | `dvdx-1.4b.zip` — DVDx 1.4b | `custom` 1.4b | 780 436 B |
| [`06c62678217f.variorum.json`](06c62678217f.variorum.json) | `flaskmpeg-0.594-px3.zip` — FlaskMPEG 0.594 + px3 | `custom` 0.594-px3 | 770 039 B |
| [`9bcd234579f1.variorum.json`](9bcd234579f1.variorum.json) | `mainconcept-mpeg-encoder-1.3.1.exe` — MainConcept MPEG Encoder 1.3.1 | `custom` 1.3.1 | 10 084 352 B |
| [`41c837230ede.variorum.json`](41c837230ede.variorum.json) | `powerdvd-6-2.55.zip` — CyberLink PowerDVD 6 (2.55) | `custom` 6-2.55 | 18 073 764 B |
| [`73d526e1758d.variorum.json`](73d526e1758d.variorum.json) | `smartripper-2.41.zip` — SmartRipper 2.41 | `custom` 2.41 | 392 694 B |
| [`bd7a15f103f6.variorum.json`](bd7a15f103f6.variorum.json) | `subrip-1.17.1.zip` — SubRip 1.17.1 + fuente | `custom` 1.17.1 | 843 798 B |
| [`2a093194d588.variorum.json`](2a093194d588.variorum.json) | `tmpgenc-dvd-author-1.5.20.exe` — TMPGEnc DVD Author 1.5.20 | `custom` 1.5.20 | 13 398 016 B |
| [`a4416132df62.variorum.json`](a4416132df62.variorum.json) | `tmpgenc-plus-2.59.47.zip` — TMPGEnc Plus 2.59.47.155 | `custom` 2.59.47.155 | 7 244 548 B |
| [`e4cf085c69d1.variorum.json`](e4cf085c69d1.variorum.json) | `vcdeasy-2.0.1.exe` — VCDEasy 2.0.1 | `custom` 2.0.1 | 13 292 544 B |
| [`48da7be5c839.variorum.json`](48da7be5c839.variorum.json) | `vcdgear-3.55.zip` — VCDGear 3.55 | `custom` 3.55 | 2 523 950 B |
| [`6e54fdfae029.variorum.json`](6e54fdfae029.variorum.json) | `virtualdub-1.5.10.zip` — VirtualDub 1.5.10 | `custom` 1.5.10 | 1 433 062 B |
| [`ab85c2d82c94.variorum.json`](ab85c2d82c94.variorum.json) | `virtualdub-old-versions.rar` — VirtualDub  versiones antiguas | `custom` 1.4.7-1.4c | 3 314 408 B |
| [`2fb3047fcf0d.variorum.json`](2fb3047fcf0d.variorum.json) | `virtualdub-plugins.zip` — Plugins de VirtualDub | `custom` varios | 1 065 008 B |
| [`208b69c86b03.variorum.json`](208b69c86b03.variorum.json) | `virtualdubmod-1.5.10.1.zip` — VirtualDubMod 1.5.10.1 | `custom` 1.5.10.1 | 1 656 418 B |
| [`c62e5b8f8b2b.variorum.json`](c62e5b8f8b2b.variorum.json) | `windvd-platinum-5.0.26.007c.exe` — InterVideo WinDVD Platinum 5.0.26.007C | `custom` 5.0.26.007C | 14 007 808 B |
| [`afa126c1d19e.variorum.json`](afa126c1d19e.variorum.json) | `zoom-player-3.31-standard.zip` — Zoom Player 3.31 Standard | `custom` 3.31 | 939 047 B |
| [`3320334c3147.variorum.json`](3320334c3147.variorum.json) | `pae-1.55.exe` — PAE 1.55 (sin identificar) | `custom` 1.55 | 1 257 497 B |

## Cómo se emite

```bash
# el digest se calcula del archivo; el script no acepta un digest como entrada
python3 ops/tools/variorum_record.py stamp <archivo> \
  --scheme-name custom --version <etiqueta> --conformance core
```

## Cómo se comprueba

```bash
# recomputa el digest y el tamaño del artefacto y los compara con el registro
python3 ops/tools/variorum_record.py check ops/records/<prefijo>.variorum.json --artifact <archivo>
```

`check` devuelve 0 si el registro sigue describiendo esos bytes y 1 si dejó de hacerlo. Es la única comprobación que este repositorio puede hacer por su cuenta; la validación completa del formato la hace el CLI de referencia del estándar.

## Reglas

1. **El digest se calcula, nunca se copia.** El panel de descargas ya guarda un `sha256` por archivo alojado; copiarlo al registro convertiría la evidencia en una segunda afirmación de lo mismo. Sólo se emite registro para los bytes que se han tenido en la mano.
2. **Un artefacto, un registro.** Nada de registrar "la colección" en un solo archivo; para relacionar artefactos el estándar tiene `lineage`, que este proyecto todavía no usa.
3. **La etiqueta es la del archivo, sin normalizar.** `8.6` es la versión de la taxonomía de [ADR-011](../../docs/adr/011-descargas-coleccion-privada.md); `Gel 8.6a (instalador final)` es la variante y vive en la ficha, no en el registro.
4. **La declaración de conformidad es explícita** (`--conformance core`): dice qué clases del estándar satisface el proyecto, y el script se niega a declarar una clase cuyo miembro no escribe.
