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
| [`26c8841a4e70.variorum.json`](26c8841a4e70.variorum.json) | `winamp-2.02.exe` — Winamp 2.02 | `custom` 2.02 | 536 064 B |
| [`8e8d887f3d8f.variorum.json`](8e8d887f3d8f.variorum.json) | `winamp-2.24.exe` — Winamp 2.24 | `custom` 2.24 | 1 216 512 B |
| [`bf1333003ee2.variorum.json`](bf1333003ee2.variorum.json) | `winamp-2.5c.exe` — Winamp 2.5c | `custom` 2.5c | 1 863 680 B |
| [`c4e1ad9d470b.variorum.json`](c4e1ad9d470b.variorum.json) | `winamp-3.0.exe` — Winamp 3.0 | `custom` 3.0 | 3 468 800 B |
| [`25363a74c9b7.variorum.json`](25363a74c9b7.variorum.json) | `winamp-5.05.exe` — Winamp 5.05 | `custom` 5.05 | 9 038 408 B |
| [`e3af9838c904.variorum.json`](e3af9838c904.variorum.json) | `sonique-1.8.08.exe` — Sonique 1.8.08 | `custom` 1.8.08 | 2 351 104 B |
| [`918055e6effd.variorum.json`](918055e6effd.variorum.json) | `musicmatch-jukebox-2.50.005.exe` — MusicMatch Jukebox 2.50.005 | `custom` 2.50.005 | 6 654 976 B |
| [`ee19ea6900ee.variorum.json`](ee19ea6900ee.variorum.json) | `jet-audio-3.0.exe` — Jet-Audio 3.0 | `custom` 3.0 | 3 204 855 B |
| [`c65fcec58d51.variorum.json`](c65fcec58d51.variorum.json) | `yamaha-soundvq-2.50.exe` — Yamaha SoundVQ 2.50 | `custom` 2.50 | 1 474 958 B |
| [`a1a7cc505e9b.variorum.json`](a1a7cc505e9b.variorum.json) | `yamaha-soundvq-2.51.exe` — Yamaha SoundVQ 2.51 | `custom` 2.51 | 1 466 685 B |
| [`c6d92a119d9d.variorum.json`](c6d92a119d9d.variorum.json) | `yamaha-soundvq-2.52.exe` — Yamaha SoundVQ 2.52 | `custom` 2.52 | 1 492 027 B |
| [`1b85400871ee.variorum.json`](1b85400871ee.variorum.json) | `k-jofol-0.32.zip` — K-Jöfol 0.32 | `custom` 0.32 | 666 636 B |
| [`7d1b993611dc.variorum.json`](7d1b993611dc.variorum.json) | `k-jofol-0.42-skins.zip` — K-Jöfol 0.42 | `custom` 0.42 | 226 300 B |
| [`7d1e98662bee.variorum.json`](7d1e98662bee.variorum.json) | `k-jofol-2000-beta2.exe` — K-Jöfol 2000 beta 2 | `custom` 2000 beta 2 | 1 816 064 B |
| [`225a6ef5f64a.variorum.json`](225a6ef5f64a.variorum.json) | `c-4-0.95.zip` — C-4 0.95 | `custom` 0.95 | 387 325 B |
| [`daf9e5f3fdf0.variorum.json`](daf9e5f3fdf0.variorum.json) | `c-4-2.03.zip` — C-4 2.03 | `custom` 2.03 | 585 125 B |
| [`f0a33324f491.variorum.json`](f0a33324f491.variorum.json) | `c-4-2.3.exe` — C-4 2.3 Build 1 | `custom` 2.3 Build 1 | 1 178 624 B |
| [`39279c3cbd8a.variorum.json`](39279c3cbd8a.variorum.json) | `soritong-english-1998.exe` — SoriTong Inglés 1998 | `custom` Inglés 1998 | 848 896 B |
| [`f05df5fe3bfc.variorum.json`](f05df5fe3bfc.variorum.json) | `soritong-1.0.zip` — SoriTong 1.0 | `custom` 1.0 | 1 837 490 B |
| [`fc9a1c2f8e9b.variorum.json`](fc9a1c2f8e9b.variorum.json) | `coolplayer-1.0-beta-99.exe` — CoolPlayer 1.0 beta (build 99) | `custom` 1.0 beta (build 99) | 356 352 B |
| [`7c5e1464e417.variorum.json`](7c5e1464e417.variorum.json) | `dice-vqf-1.4.exe` — Dice VQF Player 1.4 | `custom` 1.4 | 1 101 824 B |
| [`2a9263f462b4.variorum.json`](2a9263f462b4.variorum.json) | `funplayer-0.6.04.zip` — CODIs FunPlayer 0.6.04 | `custom` 0.6.04 | 461 204 B |
| [`d8df3f49a2b7.variorum.json`](d8df3f49a2b7.variorum.json) | `jlgui-1.0.zip` — jlGui 1.0 | `custom` 1.0 | 674 161 B |
| [`957d95eb12ba.variorum.json`](957d95eb12ba.variorum.json) | `mp3box-1.2.0.2.zip` — Mp3Box 1.2.0.2 | `custom` 1.2.0.2 | 2 218 336 B |
| [`903f2c3014c2.variorum.json`](903f2c3014c2.variorum.json) | `mp3pro-audio-player-1.1.0.exe` — mp3PRO Audio Player 1.1.0 | `custom` 1.1.0 | 1 155 072 B |
| [`2e0bef7fd542.variorum.json`](2e0bef7fd542.variorum.json) | `mpxplay-1.0.0.1.zip` — MPxPlay 1.0.0.1 | `custom` 1.0.0.1 | 230 543 B |
| [`c676e579ee1a.variorum.json`](c676e579ee1a.variorum.json) | `singit-0.6e.zip` — SingIT 0.6e | `custom` 0.6e | 57 913 B |
| [`dcf4f0ea2721.variorum.json`](dcf4f0ea2721.variorum.json) | `wplay-1.70.zip` — WPlay 1.70 | `custom` 1.70 | 488 970 B |
| [`73b13879d941.variorum.json`](73b13879d941.variorum.json) | `xmp-3.30a.exe` — XMP 3.30a | `custom` 3.30a | 1 613 607 B |
| [`873740f86738.variorum.json`](873740f86738.variorum.json) | `yamp-3.0.zip` — Yamp 3.0 | `custom` 3.0 | 1 121 356 B |
| [`a1e07e0aae47.variorum.json`](a1e07e0aae47.variorum.json) | `dvd-audio-ripper.exe` — DVD Audio Ripper sin identificar | `custom` sin identificar | 2 110 371 B |
| [`6c6343d21bf4.variorum.json`](6c6343d21bf4.variorum.json) | `dvd-speed-ripper-1.1.zip` — Drink or Die DVD Speed Ripper 1.1 | `custom` 1.1 | 273 700 B |
| [`20edab7c7723.variorum.json`](20edab7c7723.variorum.json) | `avi2mpg2.zip` — AVI2MPG2 (bbMPEG) sin versión | `custom` sin versión | 847 168 B |
| [`f6e6456cc0a5.variorum.json`](f6e6456cc0a5.variorum.json) | `avi2vcd-1.4.2.zip` — avi2vcd 1.4.2 | `custom` 1.4.2 | 278 465 B |
| [`13ce6947034a.variorum.json`](13ce6947034a.variorum.json) | `avi2vcd-pro-4.10.exe` — AVI2VCD DVD MPG Converter Pro 4.10 | `custom` 4.10 | 3 385 344 B |
| [`f1f1870fe7c1.variorum.json`](f1f1870fe7c1.variorum.json) | `aare-converter-5.exe` — Aare AVI to VCD DVD SVCD MPEG Converter 5 | `custom` 5 | 3 078 656 B |
| [`821e9818e7a3.variorum.json`](821e9818e7a3.variorum.json) | `dvdtoogm-1.41-beta.exe` — DVDtoOGM 1.41 beta | `custom` 1.41 beta | 7 074 818 B |
| [`f853c2a1450e.variorum.json`](f853c2a1450e.variorum.json) | `easympeg-3.1.2.zip` — EasyMPEG 3.1.2 | `custom` 3.1.2 | 1 035 103 B |
| [`3d217ab62cd1.variorum.json`](3d217ab62cd1.variorum.json) | `tok-0.0.5.3.zip` — ToK (KVCD) 0.0.5.3 alpha | `custom` 0.0.5.3 alpha | 333 958 B |
| [`bcea6ddb5e4a.variorum.json`](bcea6ddb5e4a.variorum.json) | `wcreator-2.zip` — WCreator 2 | `custom` 2 | 103 136 668 B |
| [`036ea47ce9fb.variorum.json`](036ea47ce9fb.variorum.json) | `vivo-player.exe` — Vivo Player sin identificar | `custom` sin identificar | 1 171 456 B |
| [`70f3241d44d8.variorum.json`](70f3241d44d8.variorum.json) | `srt-to-ssa.zip` — SRTtoSSA 1.0.0.0 | `custom` 1.0.0.0 | 337 103 B |
| [`53292c649b12.variorum.json`](53292c649b12.variorum.json) | `subadjust-1.56.zip` — SubAdjust 1.56 | `custom` 1.56 | 257 319 B |
| [`a7e31fd7b5fb.variorum.json`](a7e31fd7b5fb.variorum.json) | `subtit-ds-1.4.0.0.exe` — SubTitDS 1.4.0.0 | `custom` 1.4.0.0 | 273 759 B |
| [`2aa5680284d3.variorum.json`](2aa5680284d3.variorum.json) | `winsubmux-0.2.0.2.zip` — WinSubMux 0.2.0.2 | `custom` 0.2.0.2 | 446 263 B |
| [`24eaaae5f625.variorum.json`](24eaaae5f625.variorum.json) | `graphedit.zip` — GraphEdit + filtros DirectShow sin versión | `custom` sin versión | 491 601 B |
| [`0482805e84f3.variorum.json`](0482805e84f3.variorum.json) | `oggds-0.9.9.5.exe` — OggDS 0.9.9.5 | `custom` 0.9.9.5 | 475 844 B |
| [`63d352c2a5ac.variorum.json`](63d352c2a5ac.variorum.json) | `subrip-suelto.exe` — SubRip (ejecutable suelto) sin identificar | `custom` sin identificar | 714 752 B |
| [`b228ffb92f13.variorum.json`](b228ffb92f13.variorum.json) | `j2eesdk-1_4_2005Q1-windows.exe` — J2EE 1.4 (2005Q1) (2005) | `custom` J2EE 1.4 (2005Q1) | 115 129 045 B |
| [`de04e669b396.variorum.json`](de04e669b396.variorum.json) | `j2sdk-1_4_1_02-windows-i586.exe` — JDK 1.4.1_02 (2002) | `custom` JDK 1.4.1_02 | 37 994 678 B |
| [`4c816a8621c8.variorum.json`](4c816a8621c8.variorum.json) | `j2sdk-1_4_2_04-nb-3_6-bin-windows.exe` — JDK 1.4.2_04 (2003) | `custom` JDK 1.4.2_04 | 97 293 845 B |
| [`9ae0c7a90c56.variorum.json`](9ae0c7a90c56.variorum.json) | `j2sdk-1_4_2_05-windows-i586-p.exe` — JDK 1.4.2_05 (2004) | `custom` JDK 1.4.2_05 | 53 570 421 B |
| [`f9aaa3e3b0f5.variorum.json`](f9aaa3e3b0f5.variorum.json) | `java_app_platform_sdk-5_08-windows-nojdk.exe` — Java EE 5 SDK (2006) | `custom` Java EE 5 SDK | 140 967 916 B |
| [`701d73d1e917.variorum.json`](701d73d1e917.variorum.json) | `java_ee_sdk-7-jdk7-windows-x64-ml.exe` — Java EE 7 (2013) | `custom` Java EE 7 | 226 735 466 B |
| [`9c2db655de94.variorum.json`](9c2db655de94.variorum.json) | `java_ee_sdk-7-windows-ml.exe` — Java EE 7 (2013) | `custom` Java EE 7 | 105 337 570 B |
| [`c6c056174e79.variorum.json`](c6c056174e79.variorum.json) | `java_es-5-ga-windows-x86.zip` — Java ES 5 (2005) | `custom` Java ES 5 | 513 222 539 B |
| [`85c57b9a3b93.variorum.json`](85c57b9a3b93.variorum.json) | `java_es-5u1-ga-solaris-x86.zip` — Java ES 5u1 (2006) | `custom` Java ES 5u1 | 714 689 438 B |
| [`56f59618de77.variorum.json`](56f59618de77.variorum.json) | `javaee-5_0-fr-spec.zip` — Java EE 5 (2006) | `custom` Java EE 5 | 763 877 B |
| [`65447d3b3ca8.variorum.json`](65447d3b3ca8.variorum.json) | `javafx-2_1_1-windows-x64.exe` — JavaFX 2.1.1 (2012) | `custom` JavaFX 2.1.1 | 14 077 400 B |
| [`774322ea7428.variorum.json`](774322ea7428.variorum.json) | `javafx-app-dev-solutions_13702747371436231.zip` — JavaFX (sin versión) (2013) | `custom` JavaFX (sin versión) | 85 159 B |
| [`5349892b858c.variorum.json`](5349892b858c.variorum.json) | `javafx-samples-2.2.21-tree.zip` — JavaFX 2.2.21 (2014) | `custom` JavaFX 2.2.21 | 20 735 114 B |
| [`6270987569b1.variorum.json`](6270987569b1.variorum.json) | `javafx_samples-2_1_1-windows.zip` — JavaFX 2.1.1 (2012) | `custom` JavaFX 2.1.1 | 19 246 778 B |
| [`0a80609f69b6.variorum.json`](0a80609f69b6.variorum.json) | `javafx_samples-2_2_21-macosx-universal.zip` — JavaFX 2.2.21 (2014) | `custom` JavaFX 2.2.21 | 20 501 567 B |
| [`6bdaf29547b6.variorum.json`](6bdaf29547b6.variorum.json) | `javafx_sdk-2_1_1-windows-x64.exe` — JavaFX 2.1.1 (2012) | `custom` JavaFX 2.1.1 | 22 472 672 B |
| [`2b73993b8312.variorum.json`](2b73993b8312.variorum.json) | `javaws-1_0_1_02-win-int-rt.exe` — Java Web Start 1.0.1_02 (2002) | `custom` Java Web Start 1.0.1_02 | 8 717 824 B |
| [`bd2aa173db14.variorum.json`](bd2aa173db14.variorum.json) | `jdk-10.0.2_windows-x64_bin.exe` — JDK 10.0.2 (2018) | `custom` JDK 10.0.2 | 409 204 592 B |
| [`059585c07cd5.variorum.json`](059585c07cd5.variorum.json) | `jdk-11.0.12.7-hotspot-windows-x64-tree.zip` — OpenJDK 11.0.12 (2021) | `custom` OpenJDK 11.0.12 | 199 087 036 B |
| [`48b98ef07462.variorum.json`](48b98ef07462.variorum.json) | `jdk-1_5_0-doc.zip` — JDK 5 docs (2004) | `custom` JDK 5 docs | 45 635 523 B |
| [`6563c937e146.variorum.json`](6563c937e146.variorum.json) | `jdk-1_5_0_05-nb-4_1-win-ml.exe` — JDK 5u5 (2005) | `custom` JDK 5u5 | 134 179 997 B |
| [`04e0e238bccf.variorum.json`](04e0e238bccf.variorum.json) | `jdk-1_5_0_05-windows-i586-p.exe` — JDK 5u5 (2005) | `custom` JDK 5u5 | 60 278 544 B |
| [`a646c2738425.variorum.json`](a646c2738425.variorum.json) | `jdk-1_5_0_06-windows-i586-p.exe` — JDK 5u6 (2005) | `custom` JDK 5u6 | 62 765 328 B |
| [`9fb3ebf5c54e.variorum.json`](9fb3ebf5c54e.variorum.json) | `jdk-1_5_0_07-nb-5_0-win-ml.exe` — JDK 5u7 (2006) | `custom` JDK 5u7 | 160 674 865 B |
| [`afcacb8351bc.variorum.json`](afcacb8351bc.variorum.json) | `jdk-1_5_0_10-windows-i586-p.exe` — JDK 5u10 (2006) | `custom` JDK 5u10 | 53 078 048 B |
| [`8d5198d3e368.variorum.json`](8d5198d3e368.variorum.json) | `jdk-1_5_0_16-windows-i586-p.exe` — JDK 5u16 (2008) | `custom` JDK 5u16 | 54 333 208 B |
| [`30df77761591.variorum.json`](30df77761591.variorum.json) | `jdk-6-doc.zip` — JDK 6 docs (2006) | `custom` JDK 6 docs | 54 898 268 B |
| [`429e805af7d8.variorum.json`](429e805af7d8.variorum.json) | `jdk-6u10-docs.zip` — JDK 6u10 docs (2008) | `custom` JDK 6u10 docs | 58 890 428 B |
| [`d13bf8a9cd49.variorum.json`](d13bf8a9cd49.variorum.json) | `jdk-6u10-windows-i586-p.exe` — JDK 6u10 (2008) | `custom` JDK 6u10 | 76 502 424 B |
| [`292d4389bdc6.variorum.json`](292d4389bdc6.variorum.json) | `jdk-6u12-linux-x64.bin` — JDK 6u12 (2009) | `custom` JDK 6u12 | 80 238 916 B |
| [`57b15ddecd98.variorum.json`](57b15ddecd98.variorum.json) | `jdk-6u13-javafx-1_1_1-windows-i586.exe` — JDK 6u13 (2009) | `custom` JDK 6u13 | 120 546 656 B |
| [`0463bd7a72ee.variorum.json`](0463bd7a72ee.variorum.json) | `jdk-6u13-windows-i586-p.exe` — JDK 6u13 (2009) | `custom` JDK 6u13 | 76 658 072 B |
| [`8866e4a41be6.variorum.json`](8866e4a41be6.variorum.json) | `jdk-6u14-javafx-1_2-windows-i586.exe` — JDK 6u14 (2009) | `custom` JDK 6u14 | 124 216 720 B |
| [`4cdf41dc0488.variorum.json`](4cdf41dc0488.variorum.json) | `jdk-6u17-windows-i586.exe` — JDK 6u17 (2009) | `custom` JDK 6u17 | 77 125 400 B |
| [`739325f051e2.variorum.json`](739325f051e2.variorum.json) | `jdk-6u17-windows-x64.exe` — JDK 6u17 (2009) | `custom` JDK 6u17 | 68 336 920 B |
| [`b5b3eb87d7cd.variorum.json`](b5b3eb87d7cd.variorum.json) | `jdk-6u3-windows-i586-p.exe` — JDK 6u3 (2007) | `custom` JDK 6u3 | 68 830 616 B |
| [`c77f8634ab71.variorum.json`](c77f8634ab71.variorum.json) | `jdk-6u7-windows-i586-p.exe` — JDK 6u7 (2008) | `custom` JDK 6u7 | 81 208 728 B |
| [`30c61e33d07f.variorum.json`](30c61e33d07f.variorum.json) | `jdk-7-fcs-bin-b147-windows-i586-27_jun_2011.exe` — JDK 7 GA (2011) | `custom` JDK 7 GA | 83 345 288 B |
| [`51afca2ed6d7.variorum.json`](51afca2ed6d7.variorum.json) | `jdk-7-fcs-bin-b147-windows-x64-27_jun_2011.exe` — JDK 7 GA (2011) | `custom` JDK 7 GA | 84 144 520 B |
| [`3159bd768c4c.variorum.json`](3159bd768c4c.variorum.json) | `jdk-7u11-windows-x64.exe` — JDK 7u11 (2013) | `custom` JDK 7u11 | 94 800 280 B |
| [`85960d0d70eb.variorum.json`](85960d0d70eb.variorum.json) | `jdk-7u2-apidocs.zip` — JDK 7u2 docs (2011) | `custom` JDK 7u2 docs | 60 351 373 B |
| [`743428c4047f.variorum.json`](743428c4047f.variorum.json) | `jdk-7u2-windows-i586.exe` — JDK 7u2 (2011) | `custom` JDK 7u2 | 88 125 328 B |
| [`01cd8e27ab5c.variorum.json`](01cd8e27ab5c.variorum.json) | `jdk-7u2-windows-x64.exe` — JDK 7u2 (2011) | `custom` JDK 7u2 | 91 590 032 B |
| [`563b79619b8d.variorum.json`](563b79619b8d.variorum.json) | `jdk-7u21-windows-i586.exe` — JDK 7u21 (2013) | `custom` JDK 7u21 | 93 300 120 B |
| [`fe70ca8ea1a8.variorum.json`](fe70ca8ea1a8.variorum.json) | `jdk-7u21-windows-x64.exe` — JDK 7u21 (2013) | `custom` JDK 7u21 | 94 973 848 B |
| [`f00f0a800501.variorum.json`](f00f0a800501.variorum.json) | `jdk-7u4-windows-i586.exe` — JDK 7u4 (2012) | `custom` JDK 7u4 | 92 242 888 B |
| [`06af435562b9.variorum.json`](06af435562b9.variorum.json) | `jdk-7u4-windows-x64.exe` — JDK 7u4 (2012) | `custom` JDK 7u4 | 96 813 000 B |
| [`ca5f31b89fdb.variorum.json`](ca5f31b89fdb.variorum.json) | `jdk-7u45-windows-i586.exe` — JDK 7u45 (2013) | `custom` JDK 7u45 | 129 487 776 B |
| [`fb2d206a0378.variorum.json`](fb2d206a0378.variorum.json) | `jdk-7u5-windows-x64.exe` — JDK 7u5 (2012) | `custom` JDK 7u5 | 96 842 240 B |
| [`0be446aaeb44.variorum.json`](0be446aaeb44.variorum.json) | `jdk-7u67-windows-x64.exe` — JDK 7u67 (2014) | `custom` JDK 7u67 | 135 998 368 B |
| [`6c73c6e568c9.variorum.json`](6c73c6e568c9.variorum.json) | `jdk-7u75-windows-x64.exe` — JDK 7u75 (2015) | `custom` JDK 7u75 | 135 816 096 B |
| [`2e7b7976e592.variorum.json`](2e7b7976e592.variorum.json) | `jdk-7u80-windows-i586.exe` — JDK 7u80 (2015) | `custom` JDK 7u80 | 145 071 008 B |
| [`4a0f77910f13.variorum.json`](4a0f77910f13.variorum.json) | `jdk-7u80-windows-x64.exe` — JDK 7u80 (2015) | `custom` JDK 7u80 | 146 893 216 B |
| [`ba010966c485.variorum.json`](ba010966c485.variorum.json) | `jdk-8-windows-x64-demos.zip` — JDK 8 GA (2014) | `custom` JDK 8 GA | 57 180 603 B |
| [`d955be6b2bcf.variorum.json`](d955be6b2bcf.variorum.json) | `jdk-8-windows-x64.exe` — JDK 8 GA (2014) | `custom` JDK 8 GA | 162 675 600 B |
| [`259caf105267.variorum.json`](259caf105267.variorum.json) | `jdk-8u111-windows-x64.exe` — JDK 8u111 (2016) | `custom` JDK 8u111 | 204 090 936 B |
| [`f2c665781298.variorum.json`](f2c665781298.variorum.json) | `jdk-8u144-windows-i586.exe` — JDK 8u144 (2017) | `custom` JDK 8u144 | 200 214 072 B |
| [`be9f6e920f81.variorum.json`](be9f6e920f81.variorum.json) | `jdk-8u144-windows-x64.exe` — JDK 8u144 (2017) | `custom` JDK 8u144 | 207 382 584 B |
| [`fd672c4dddd4.variorum.json`](fd672c4dddd4.variorum.json) | `jdk-8u20-windows-i586-demos.zip` — JDK 8u20 (2014) | `custom` JDK 8u20 | 63 256 767 B |
| [`ab219d572bbe.variorum.json`](ab219d572bbe.variorum.json) | `jdk-8u20-windows-i586.exe` — JDK 8u20 (2014) | `custom` JDK 8u20 | 168 905 120 B |
| [`f51bdecc3361.variorum.json`](f51bdecc3361.variorum.json) | `jdk-8u20-windows-x64-demos.zip` — JDK 8u20 (2014) | `custom` JDK 8u20 | 63 367 099 B |
| [`0032682fe2c1.variorum.json`](0032682fe2c1.variorum.json) | `jdk-8u20-windows-x64.exe` — JDK 8u20 (2014) | `custom` JDK 8u20 | 181 484 960 B |
| [`405700bc89e3.variorum.json`](405700bc89e3.variorum.json) | `jdk-8u221-windows-x64.exe` — JDK 8u221 (2019) | `custom` JDK 8u221 | 225 811 416 B |
| [`b68acf304867.variorum.json`](b68acf304867.variorum.json) | `jdk-8u25-windows-x64.exe` — JDK 8u25 (2014) | `custom` JDK 8u25 | 177 856 928 B |
| [`5517cfb640fa.variorum.json`](5517cfb640fa.variorum.json) | `jdk-8u261-windows-x64.exe` — JDK 8u261 (2020) | `custom` JDK 8u261 | 174 353 032 B |
| [`9372a0abf33b.variorum.json`](9372a0abf33b.variorum.json) | `jdk-8u291-windows-x64.exe` — JDK 8u291 (2021) | `custom` JDK 8u291 | 176 876 296 B |
| [`dc5917302396.variorum.json`](dc5917302396.variorum.json) | `jdk-8u31-windows-x64.exe` — JDK 8u31 (2015) | `custom` JDK 8u31 | 178 639 264 B |
| [`28b0ddca6a67.variorum.json`](28b0ddca6a67.variorum.json) | `jdk-8u40-windows-x64-demos.zip` — JDK 8u40 (2015) | `custom` JDK 8u40 | 56 627 589 B |
| [`eace547fb451.variorum.json`](eace547fb451.variorum.json) | `jdk-8u40-windows-x64.exe` — JDK 8u40 (2015) | `custom` JDK 8u40 | 188 943 264 B |
| [`656083e25bfc.variorum.json`](656083e25bfc.variorum.json) | `jdk-8u72-linux-x64-demos.rpm` — JDK 8u72 (2016) | `custom` JDK 8u72 | 55 270 927 B |
| [`73c3815e3944.variorum.json`](73c3815e3944.variorum.json) | `jdk-8u72-linux-x64.rpm` — JDK 8u72 (2016) | `custom` JDK 8u72 | 160 172 211 B |
| [`5e1521e15534.variorum.json`](5e1521e15534.variorum.json) | `jdk-8u77-windows-amd64-glassfish-tree.zip` — JDK 8u77 (2016) | `custom` JDK 8u77 | 192 439 619 B |
| [`43fce99a70cf.variorum.json`](43fce99a70cf.variorum.json) | `jre-6u12-linux-x64.bin` — JDK 6u12 (2009) | `custom` JDK 6u12 | 19 648 520 B |
| [`40e0b9ba6dcd.variorum.json`](40e0b9ba6dcd.variorum.json) | `jre-8u60-windows-x64.exe` — JDK 8u60 (2015) | `custom` JDK 8u60 | 56 501 344 B |
| [`80546d8a36ad.variorum.json`](80546d8a36ad.variorum.json) | `OpenJDK11U-jdk_x64_windows_hotspot_11.0.12_7.msi` — OpenJDK 11.0.12 (2021) | `custom` OpenJDK 11.0.12 | 174 997 504 B |
| [`e94c4fd8d408.variorum.json`](e94c4fd8d408.variorum.json) | `OpenJDK11U-jdk_x64_windows_hotspot_11.0.22_7.zip` — OpenJDK 11.0.22 (2024) | `custom` OpenJDK 11.0.22 | 198 761 499 B |
| [`a2f404d6ce8a.variorum.json`](a2f404d6ce8a.variorum.json) | `OpenJDK11U-jre_x64_windows_hotspot_11.0.22_7.zip` — OpenJDK 11.0.22 (2024) | `custom` OpenJDK 11.0.22 | 43 300 460 B |
| [`fa963bc6fa54.variorum.json`](fa963bc6fa54.variorum.json) | `OpenJDK17U-jdk_x64_windows_hotspot_17.0.10_7.zip` — OpenJDK 17.0.10 (2024) | `custom` OpenJDK 17.0.10 | 190 017 592 B |
| [`c67cecead5f8.variorum.json`](c67cecead5f8.variorum.json) | `OpenJDK17U-jre_x64_windows_hotspot_17.0.10_7.zip` — OpenJDK 17.0.10 (2024) | `custom` OpenJDK 17.0.10 | 43 478 873 B |
| [`8780b07ae0a9.variorum.json`](8780b07ae0a9.variorum.json) | `OpenJDK21U-jdk_x64_windows_hotspot_21.0.2_13.zip` — OpenJDK 21.0.2 (2024) | `custom` OpenJDK 21.0.2 | 204 413 373 B |
| [`a29b88541bc1.variorum.json`](a29b88541bc1.variorum.json) | `OpenJDK21U-jre_x64_windows_hotspot_21.0.2_13.zip` — OpenJDK 21.0.2 (2024) | `custom` OpenJDK 21.0.2 | 48 763 644 B |
| [`72d1c29f047a.variorum.json`](72d1c29f047a.variorum.json) | `OpenJDK8U-jdk_x64_windows_8u222b10.zip` — OpenJDK 8u222 (2019) | `custom` OpenJDK 8u222 | 104 159 441 B |
| [`74b53da7dd08.variorum.json`](74b53da7dd08.variorum.json) | `OpenJDK8U-jdk_x64_windows_hotspot_8u402b06.zip` — OpenJDK 8u402 (2024) | `custom` OpenJDK 8u402 | 106 506 791 B |
| [`618c71eb71e1.variorum.json`](618c71eb71e1.variorum.json) | `OpenJDK8U-jre_x64_windows_hotspot_8u402b06.zip` — OpenJDK 8u402 (2024) | `custom` OpenJDK 8u402 | 40 363 784 B |
| [`84e7e33837f4.variorum.json`](84e7e33837f4.variorum.json) | `abaguibuilder-1.8.1.exe` — ABA GUI Builder 1.8.1 (2005) | `custom` ABA GUI Builder 1.8.1 | 8 255 707 B |
| [`32ae3dee6c79.variorum.json`](32ae3dee6c79.variorum.json) | `AtomSetup-x64.exe` — 1.29.0 (2018) | `custom` 1.29.0 | 143 388 704 B |
| [`19f4fbff0f5e.variorum.json`](19f4fbff0f5e.variorum.json) | `bluej-310.msi` — BlueJ 3.1.0 (2010) | `custom` BlueJ 3.1.0 | 7 820 496 B |
| [`2b76fd801917.variorum.json`](2b76fd801917.variorum.json) | `bluetooth-suite-8.0.1.316-x64.exe` — Bluetooth Suite 8.0.1.316 (2013) | `custom` Bluetooth Suite 8.0.1.316 | 99 391 401 B |
| [`085f1efe96b4.variorum.json`](085f1efe96b4.variorum.json) | `creator-2_1-windows-ml.exe` — Sun Java Studio Creator 2 Update 1 (2006) | `custom` Sun Java Studio Creator 2 Update 1 | 266 420 944 B |
| [`2aabba19cf3e.variorum.json`](2aabba19cf3e.variorum.json) | `easetup-6.1.791.exe` — Enterprise Architect 6.1.791 (2006) | `custom` Enterprise Architect 6.1.791 | 26 386 944 B |
| [`610dae235b28.variorum.json`](610dae235b28.variorum.json) | `eclipse-inst-jre-win64.exe` — Installer 2021-06 (2021) | `custom` Installer 2021-06 | 116 146 208 B |
| [`83696b771f50.variorum.json`](83696b771f50.variorum.json) | `eclipse-jee-galileo-win32.zip` — Galileo 3.5 (JEE) (2009) | `custom` Galileo 3.5 (JEE) | 198 520 136 B |
| [`efbef47aa77e.variorum.json`](efbef47aa77e.variorum.json) | `ffj_ce_win32.exe` — Forte for Java Community Edition (2000) | `custom` Forte for Java Community Edition | 41 977 829 B |
| [`47dba190bef0.variorum.json`](47dba190bef0.variorum.json) | `fujaba-toolsuite-4.3.1-tree.zip` — Fujaba Tool Suite 4.3.1 (2005) | `custom` Fujaba Tool Suite 4.3.1 | 27 497 503 B |
| [`8bfc38181d6c.variorum.json`](8bfc38181d6c.variorum.json) | `jakarta-struts-1.1.zip` — Jakarta Struts 1.1 (2003) | `custom` Jakarta Struts 1.1 | 16 789 719 B |
| [`106b1b51bfc9.variorum.json`](106b1b51bfc9.variorum.json) | `javafx_scenebuilder-1_1-windows.msi` — Scene Builder 1.1 (2013) | `custom` Scene Builder 1.1 | 53 578 240 B |
| [`f258438a3b5b.variorum.json`](f258438a3b5b.variorum.json) | `javafx_scenebuilder-2_0-windows.msi` — Scene Builder 2.0 (2014) | `custom` Scene Builder 2.0 | 58 829 312 B |
| [`e14aab7c0f00.variorum.json`](e14aab7c0f00.variorum.json) | `JCreator-3.10-setup.exe` — JCreator Pro 3.10 (2003) | `custom` JCreator Pro 3.10 | 3 627 008 B |
| [`9edb20f8cc51.variorum.json`](9edb20f8cc51.variorum.json) | `jcreator-pro-2.5.zip` — JCreator Pro 2.5 (2001) | `custom` JCreator Pro 2.5 | 2 078 504 B |
| [`194db8c08173.variorum.json`](194db8c08173.variorum.json) | `jdev_suite_122130_linux64-2.zip` — Oracle JDeveloper 12.2.1.3 (2017) | `custom` Oracle JDeveloper 12.2.1.3 | 432 104 829 B |
| [`1d1a1f96153e.variorum.json`](1d1a1f96153e.variorum.json) | `jdev_suite_122130_linux64.bin` — Oracle JDeveloper 12.2.1.3 (2017) | `custom` Oracle JDeveloper 12.2.1.3 | 2 045 438 518 B |
| [`6515421f1f63.variorum.json`](6515421f1f63.variorum.json) | `MD_UML_155_CE_no_install.zip` — MagicDraw 15.5 CE (2007) | `custom` MagicDraw 15.5 CE | 102 515 162 B |
| [`c121ae61d003.variorum.json`](c121ae61d003.variorum.json) | `MD_UML_155_CE_win.exe` — MagicDraw 15.5 CE (2007) | `custom` MagicDraw 15.5 CE | 140 582 198 B |
| [`110b1029d69f.variorum.json`](110b1029d69f.variorum.json) | `nvu-1.0-win32-installer-full.exe` — Nvu 1.0 (2005) | `custom` Nvu 1.0 | 6 890 528 B |
| [`bbc3f0fe58bb.variorum.json`](bbc3f0fe58bb.variorum.json) | `oepe-12.1.2.3-kepler-distro-win32-x86_64.zip` — OEPE 12.1.2.3 (2014) | `custom` OEPE 12.1.2.3 | 485 463 465 B |
| [`cc3b8663e934.variorum.json`](cc3b8663e934.variorum.json) | `oepe-12.2.1.8-oxygen-distro-linux-gtk-x86_64.zip` — OEPE 12.2.1.8 (2016) | `custom` OEPE 12.2.1.8 | 1 306 254 321 B |
| [`a25ab8f289a5.variorum.json`](a25ab8f289a5.variorum.json) | `PoseidonCE_2_5_0_Installer.exe` — Poseidon for UML 2.5 CE (2004) | `custom` Poseidon for UML 2.5 CE | 28 346 614 B |
| [`9da50d557180.variorum.json`](9da50d557180.variorum.json) | `s1s5u1se-win-en.exe` — Sun ONE Studio 5 Update 1 (SE) (2003) | `custom` Sun ONE Studio 5 Update 1 (SE) | 199 439 109 B |
| [`d6e3b8018c8e.variorum.json`](d6e3b8018c8e.variorum.json) | `savvion-process-modeler-2003.zip` — Savvion Process Modeler (2003) | `custom` Savvion Process Modeler | 45 807 931 B |
| [`c98320390150.variorum.json`](c98320390150.variorum.json) | `SoapUI-x64-5.4.0.sh` — SoapUI 5.4.0 (2017) | `custom` SoapUI 5.4.0 | 148 354 437 B |
| [`d4d0f3d30ac8.variorum.json`](d4d0f3d30ac8.variorum.json) | `spring-tool-suite-3.9.11.RELEASE-e4.12.0-win32-x86_64.zip` — Spring Tool Suite 3.9.11 (2019) | `custom` Spring Tool Suite 3.9.11 | 428 500 846 B |
| [`20e071db026f.variorum.json`](20e071db026f.variorum.json) | `tga_setup.exe` — Borland Together Architect 1.0 (2002) | `custom` Borland Together Architect 1.0 | 142 510 651 B |
| [`14107114f3ee.variorum.json`](14107114f3ee.variorum.json) | `V46135-01.iso` — Oracle Linux 7.0 Server (2014) | `custom` Oracle Linux 7.0 Server | 4 172 283 904 B |
| [`5c3d801cc94d.variorum.json`](5c3d801cc94d.variorum.json) | `V46138-01.iso` — Oracle Linux 7.0 (2014) | `custom` Oracle Linux 7.0 | 359 661 568 B |
| [`4324ec5ba9b6.variorum.json`](4324ec5ba9b6.variorum.json) | `vpumlse_20040705.exe` — Visual Paradigm for UML SE 2004 (2004) | `custom` Visual Paradigm for UML SE 2004 | 80 768 684 B |
| [`38f20269efc7.variorum.json`](38f20269efc7.variorum.json) | `VS2012_ULT_esn.iso` — 2012 Ultimate (esn) (2012) | `custom` 2012 Ultimate (esn) | 1 647 085 568 B |
| [`b17940bdd83e.variorum.json`](b17940bdd83e.variorum.json) | `jwsdp-1.4-windows-i586.exe` — Java Web Services Developer Pack 1.4 (2004) | `custom` JWSDP 1.4 | 17 344 309 B |
| [`a8769ebb9474.variorum.json`](a8769ebb9474.variorum.json) | `jwsdp-1.5-windows-i586.exe` — Java Web Services Developer Pack 1.5 (2005) | `custom` JWSDP 1.5 | 18 213 522 B |
| [`655c7951e467.variorum.json`](655c7951e467.variorum.json) | `jwsdp-1.6-windows-i586.exe` — Java Web Services Developer Pack 1.6 (2006) | `custom` JWSDP 1.6 | 29 196 014 B |
| [`a4fd080c39f2.variorum.json`](a4fd080c39f2.variorum.json) | `jwsdp-1.6-readme.txt` — readme de instalación de JWSDP (2006) | `custom` JWSDP 1.6 | 608 B |
| [`205a6336fb96.variorum.json`](205a6336fb96.variorum.json) | `accessrecovery-1.0.exe` — AccessRecovery 1.0 (2001) | `custom` 1.0 | 707 566 B |
| [`a11d13d6a4d2.variorum.json`](a11d13d6a4d2.variorum.json) | `advanced-ace-password-recovery-1.01.exe` — Advanced ACE Password Recovery 1.01 (2000) | `custom` 1.01 | 592 356 B |
| [`e79f766a0a58.variorum.json`](e79f766a0a58.variorum.json) | `archpr-1.0-beta4-build135.exe` — ARCHPR 1.0 beta 4 build 135 (2001) | `custom` 1.0 beta 4 build 135 | 735 815 B |
| [`13b54d37dc30.variorum.json`](13b54d37dc30.variorum.json) | `archpr-4.53.zip` — ARCHPR 4.53 (2009) | `custom` 4.53 | 2 394 782 B |
| [`a0132b151448.variorum.json`](a0132b151448.variorum.json) | `archpr-4.54.48.45.msi` — ARCHPR 4.54.48.45 (2012) | `custom` 4.54.48.45 | 8 435 712 B |
| [`c22521062508.variorum.json`](c22521062508.variorum.json) | `archpr-4.54.55.0.msi` — ARCHPR 4.54.55.0 (2013) | `custom` 4.54.55.0 | 5 745 152 B |
| [`29e3193d0339.variorum.json`](29e3193d0339.variorum.json) | `advanced-outlook-password-recovery-1.11.exe` — Advanced Outlook Password Recovery 1.11 (2000) | `custom` 1.11 | 639 898 B |
| [`0a9219a50c7d.variorum.json`](0a9219a50c7d.variorum.json) | `advanced-pdf-password-recovery-5.0.48.204.exe` — Advanced PDF Password Recovery 5.0.48.204 (2008) | `custom` 5.0.48.204 | 2 214 440 B |
| [`3f2775b3a6de.variorum.json`](3f2775b3a6de.variorum.json) | `advanced-rar-password-recovery-1.50.exe` — Advanced RAR Password Recovery 1.50 (2003) | `custom` 1.50 | 1 379 908 B |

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
