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
| [`e0809545d376.variorum.json`](e0809545d376.variorum.json) | `beyond-compare-4.4.0.25886.exe` — Beyond Compare 4.4.0.25886 | `custom` 4.4.0.25886 | 22 663 128 B |
| [`8991cc98abb3.variorum.json`](8991cc98abb3.variorum.json) | `cdisplay-1.8.exe` — CDisplay 1.8 | `custom` 1.8 | 1 189 345 B |
| [`dc32d921a280.variorum.json`](dc32d921a280.variorum.json) | `coreldraw-graphics-suite-x8.exe` — CorelDRAW Graphics Suite X8 (instalador de descarga) | `custom` X8 | 12 504 248 B |
| [`2ba256fcf235.variorum.json`](2ba256fcf235.variorum.json) | `emule-0.44b.exe` — eMule 0.44b | `custom` 0.44b | 4 075 666 B |
| [`c668888b5ba6.variorum.json`](c668888b5ba6.variorum.json) | `emule-cow-1.0.exe` — eMuleCow 1.0 | `custom` 1.0 | 1 430 528 B |
| [`a946b982620b.variorum.json`](a946b982620b.variorum.json) | `emule-plus-1.0.exe` — eMule Plus 1.0 | `custom` 1.0 | 2 432 499 B |
| [`cc00378312e6.variorum.json`](cc00378312e6.variorum.json) | `emule-plus-1.1.exe` — eMule Plus 1.1 | `custom` 1.1 | 2 424 251 B |
| [`99f933ed080b.variorum.json`](99f933ed080b.variorum.json) | `emule-servers.zip` — Listas de servidores eMule | `custom` varios | 8 721 B |
| [`d826715406ca.variorum.json`](d826715406ca.variorum.json) | `enchanted-keyfinder-0.1b.zip` — Enchanted Keyfinder 0.1 beta 7 | `custom` 0.1b7 | 426 517 B |
| [`532abf5de887.variorum.json`](532abf5de887.variorum.json) | `getright-5.1.zip` — GetRight 5.1 + máscaras | `custom` 5.1 | 3 368 079 B |
| [`fdf70a200e00.variorum.json`](fdf70a200e00.variorum.json) | `hijackthis-1.98.zip` — HijackThis 1.98.0002 | `custom` 1.98.0002 | 183 426 B |
| [`29239e846675.variorum.json`](29239e846675.variorum.json) | `jd-gui-1.6.6.exe` — JD-GUI 1.6.6 | `custom` 1.6.6 | 1 608 662 B |
| [`03d7c6043223.variorum.json`](03d7c6043223.variorum.json) | `mirc-6.16.exe` — mIRC 6.16 | `custom` 6.16 | 1 302 528 B |
| [`877e23b0d537.variorum.json`](877e23b0d537.variorum.json) | `norton-ghost-11.0-portable.zip` — Symantec Ghost 11.0.0.1502 portable | `custom` 11.0.0.1502 | 5 032 672 B |
| [`12b8cb9c4f16.variorum.json`](12b8cb9c4f16.variorum.json) | `pictures-to-exe-1.6.zip` — PicturesToExe 1.6 | `custom` 1.6 | 1 017 255 B |
| [`31310090de18.variorum.json`](31310090de18.variorum.json) | `powertoys-xp-1.0.exe` — PowerToys for Windows XP 1.00.0000 | `custom` 1.00.0000 | 962 560 B |
| [`9c7564fefd71.variorum.json`](9c7564fefd71.variorum.json) | `recuva-1.51.zip` — Recuva 1.51 portable | `custom` 1.51.0.1063 | 4 039 003 B |
| [`63da74b66d79.variorum.json`](63da74b66d79.variorum.json) | `swish-2.00.exe` — SWiSH 2.00 | `custom` 2.00 | 4 829 184 B |
| [`e95eca399dfe.variorum.json`](e95eca399dfe.variorum.json) | `truecrypt-7.1a.exe` — TrueCrypt 7.1a | `custom` 7.1a | 3 466 248 B |
| [`380348df481e.variorum.json`](380348df481e.variorum.json) | `windows-media-player-10.exe` — Windows Media Player 10 (10.00.00.3646) | `custom` 10.00.00.3646 | 12 652 784 B |
| [`bc98f704c836.variorum.json`](bc98f704c836.variorum.json) | `xara-webstyle-2000.zip` — Xara WebStyle (2000) | `custom` 2000 | 2 544 564 B |
| [`1e1318719d1c.variorum.json`](1e1318719d1c.variorum.json) | `adobe-imagestyler-1.0.exe` — Adobe ImageStyler 1.0 (tryout) | `custom` 1.0.0.36 | 15 410 065 B |
| [`58bfa9163ba6.variorum.json`](58bfa9163ba6.variorum.json) | `adobe-photoshop-cs-8.0.zip` — Adobe Photoshop CS 8.0 | `custom` 8.0-CS | 182 262 984 B |
| [`d5a0e5ed89e7.variorum.json`](d5a0e5ed89e7.variorum.json) | `extensis-plugins.zip` — Suite de plugins Extensis | `custom` varios | 22 333 220 B |
| [`2b4a50fb60ee.variorum.json`](2b4a50fb60ee.variorum.json) | `eye-candy-4000.exe` — Eye Candy 4000 | `custom` 4000 | 1 023 143 B |
| [`bc3311907be2.variorum.json`](bc3311907be2.variorum.json) | `paint-shop-pro-7.04.exe` — Paint Shop Pro 7.04 | `custom` 7.04 | 31 641 600 B |
| [`5e898a135368.variorum.json`](5e898a135368.variorum.json) | `paint-shop-pro-tubes.zip` — Picture tubes de PSP | `custom` 7.x | 32 572 890 B |
| [`15f1f8af7f0a.variorum.json`](15f1f8af7f0a.variorum.json) | `photoshop-plugin-pack.zip` — Colección de plugins .8bf + PICO | `custom` varios | 11 833 319 B |
| [`5821ef45a569.variorum.json`](5821ef45a569.variorum.json) | `picaview-2.zip` — PicaView 2 | `custom` 2 | 5 434 127 B |
| [`8c56352b318e.variorum.json`](8c56352b318e.variorum.json) | `psp-content-packs.zip` — Packs de contenido de PSP 7 | `custom` 7.x | 63 643 352 B |
| [`bfb10d998ae9.variorum.json`](bfb10d998ae9.variorum.json) | `xenofex.exe` — Xenofex | `custom` 1.x | 589 381 B |
| [`0d5a5ddbe3a4.variorum.json`](0d5a5ddbe3a4.variorum.json) | `ascii-table.exe` — ASCII Table 2.0.1.1 | `custom` 2.0.1.1 | 31 744 B |
| [`b3c9218af940.variorum.json`](b3c9218af940.variorum.json) | `cd-storage-master-3.5-demo.exe` — CD Storage Master 3.5 (demo) | `custom` 3.5demo | 5 030 943 B |
| [`74cd96c7e182.variorum.json`](74cd96c7e182.variorum.json) | `celestia-1.3.1.exe` — Celestia 1.3.1 | `custom` 1.3.1 | 12 137 472 B |
| [`f3e8c05e7df1.variorum.json`](f3e8c05e7df1.variorum.json) | `country-codes.exe` — CountryCodes 1.10 | `custom` 1.10 | 163 328 B |
| [`c05a1531e4c2.variorum.json`](c05a1531e4c2.variorum.json) | `cybersky-3.1.zip` — CyberSky 3.1 | `custom` 3.1 | 982 971 B |
| [`cce1664e545b.variorum.json`](cce1664e545b.variorum.json) | `diskeeper-pro-8.exe` — Diskeeper 8.0.478 | `custom` 8.0.478 | 20 048 360 B |
| [`b248b52eafc2.variorum.json`](b248b52eafc2.variorum.json) | `helpy-1.0.zip` — K/oS Helpy 1.0 | `custom` 1.0 | 355 729 B |
| [`70580955746a.variorum.json`](70580955746a.variorum.json) | `hex-workshop-3.11.exe` — Hex Workshop 3.11 | `custom` 3.11 | 1 836 032 B |
| [`e882810416b6.variorum.json`](e882810416b6.variorum.json) | `lcd-smartie-5.1.zip` — LCD Smartie 5.1 | `custom` 5.1 | 774 504 B |
| [`fe6a17684f1c.variorum.json`](fe6a17684f1c.variorum.json) | `linkman-6.5.exe` — Linkman 6.5 | `custom` 6.5 | 2 955 776 B |
| [`afca3347f021.variorum.json`](afca3347f021.variorum.json) | `mecanox.zip` — Mecanox (1997) | `custom` 1997 | 2 071 683 B |
| [`52a408ca639b.variorum.json`](52a408ca639b.variorum.json) | `personal-brain-3.02.exe` — Personal Brain 3.02 | `custom` 3.02 | 2 768 513 B |
| [`2ddf7c7b7859.variorum.json`](2ddf7c7b7859.variorum.json) | `playtext-1.0.exe` — PlayText 1.00 | `custom` 1.00 | 232 448 B |
| [`f936c5ebb51e.variorum.json`](f936c5ebb51e.variorum.json) | `post-it-software-notes-3-lite.exe` — 3M Post-it Software Notes 3 Lite | `custom` 3Lite | 2 502 144 B |
| [`709d824cd04d.variorum.json`](709d824cd04d.variorum.json) | `starstrider-2.6.zip` — StarStrider 2.6 | `custom` 2.6 | 7 873 559 B |
| [`f5744986d339.variorum.json`](f5744986d339.variorum.json) | `ultra-hal-4.5.zip` — Ultra Hal Assistant 4.5 | `custom` 4.5 | 14 696 329 B |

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
