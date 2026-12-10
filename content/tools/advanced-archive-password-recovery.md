---
name: "Advanced Archive Password Recovery (ARCHPR)"
slug: "advanced-archive-password-recovery"
year: 2001
category: "tool"
tags: ["password", "recuperacion", "archivos", "zip", "rar", "ace", "arj", "windows", "shareware", "elcomsoft"]
context: "El recuperador de contraseñas de archivos comprimidos de Elcomsoft: ZIP, RAR, ACE y ARJ. Conservo desde el beta de 2001 hasta las compilaciones MSI de 2013."
usedUntil: null
successor: null
successorSlug: null
related: ["advanced-ace-password-recovery", "advanced-rar-password-recovery"]
published: true
---

**Advanced Archive Password Recovery (ARCHPR)** es la herramienta de **ElcomSoft** para recuperar contraseñas y quitar la protección de archivos comprimidos: ZIP/PKZip/WinZip, RAR/WinRAR, ACE/WinACE y ARJ/WinARJ. Ataca por fuerza bruta, diccionario, máscara y —en ZIP y ARJ— ataque de texto plano conocido; en las versiones modernas añade AES y archivos de hasta 2 GB. La garantía comercial histórica era abrir en menos de una hora los ZIP de WinZip 8.0 o anterior con cinco o más archivos, aprovechando una debilidad de implementación.

## Qué se conserva

Cuatro instaladores, de la primera línea beta a la generación MSI:

- **1.0 beta 4 build 135** (2001-01-19), `setup.exe`, 735 815 B. Instalador limpio extraído de `DISTINCT.RAR`; el ejecutable parcheado del release se quedó en cuarentena.
- **4.53** (2009-04-16), `archpr-4.53.zip`, 2 394 782 B: ZIP original del fabricante con `setup.exe` (2 403 975 B), `license.txt`, `readme.txt` y `order.txt`. El release de escena incluía un serial; no se publica.
- **4.54.48.45** (2012-05-26), `archpr-4.54.48.45.msi`, 8 435 712 B, MSI con bloque de firma digital.
- **4.54.55.0** (2013-08-19), `archpr-4.54.55.0.msi`, 5 745 152 B, MSI con bloque de firma digital.

También se conservan en el lote —fuera del catálogo— los releases de escena que acompañaban a estos instaladores: NFOs, DIZs, `DiSTiNCT.EXE` y los ejecutables parcheados `archpr.exe` y `archpr2.exe` (1 016 832 B cada uno, FileVersion 1.0 beta 4.20.135). Están en cuarentena y no se enlazan.

## Por qué se conserva

Los instaladores antiguos de Elcomsoft desaparecen de su web y de los espejos; las versiones beta de 2001 solo sobreviven en archivos personales. ARCHPR es además la pieza que unificó las utilidades separadas de ZIP, ARJ, RAR y ACE: conservar la línea completa permite reconstruir esa transición.

## Uso personal

Los registros `archpr.log` del lote muestran que el beta 4 build 135 se ejecutó en 2019 y 2022 (siempre como versión no registrada), mucho después de su fecha de compilación. No hay registro del periodo exacto de uso del resto de versiones.

## Nota de fechas

El año registrado (2001) es el del artefacto más antiguo conservado, el beta 4. La versión 4.53 es de 2009 y las dos MSI de 4.54 son de 2012 y 2013. Si el primer uso fue anterior a 2001, el dato debe corregirse.
