---
name: "SETI@home"
slug: "seti-at-home"
year: 2000
category: "tool"
tags: ["computo-distribuido", "astronomia", "seti", "pantalla-de-guardia", "screensaver", "voluntariado", "windows"]
context: "El cliente de computación voluntaria de UC Berkeley: convertía la PC en un analizador de señales del radiotelescopio de Arecibo, con protector de pantalla incluido."
usedUntil: 2004
successor: null
successorSlug: null
related: []
published: true
---

SETI@home (**SETI at home**) fue el proyecto de **computación voluntaria** más conocido de la primera internet: un experimento científico del **Space Sciences Laboratory de la Universidad de California en Berkeley** que repartía entre computadoras personales el análisis de las señales de radio captadas por el radiotelescopio de **Arecibo**, en busca de inteligencia extraterrestre. Se lanzó el **17 de mayo de 1999** y llegó a convertir el protector de pantalla de millones de equipos en una red de cálculo distribuido.

## Cómo funcionaba

- El cliente descargaba un bloque de datos sin analizar —una *work unit*—, lo procesaba en la CPU y devolvía el resultado al servidor; luego pedía otro.
- El análisis buscaba señales de banda estrecha en el espectro: **gaussianas**, **pulsos** y **tripletes**, además de las transformadas de Fourier (FFT) que sostienen la búsqueda.
- En modo **protector de pantalla** mostraba las gráficas del análisis en 3D; también podía quedar en segundo plano, con su icono verde en la bandeja del sistema.
- Estaba pensado para la época del módem: el cliente reintentaba la conexión a internet por su cuenta para no perder la unidad de trabajo.

## El cliente 3.03 (diciembre de 2000)

El paquete conservado es el **cliente Windows 3.03**, publicado en **diciembre de 2000**. Sus notas de versión —firmadas por **Charlie Fenton** para el Space Sciences Laboratory— documentan los cambios de esa entrega: los archivos de datos pasaron de `*.txt` a `*.sah`, se añadieron los reintentos automáticos de conexión (con Internet Explorer 4 o superior) y el medidor de «Peak Power / Best Gaussian» se reemplazó por una gráfica de ajuste gaussiano. El programa fue escrito por **Kyle Granger** y **David Anderson**.

El instalador es un archivo **WinZip autoextraíble** que empaqueta un *setup* de InstallShield 5; incluye el cliente (`SETI@home.exe`) y el protector de pantalla (`SETIhome.scr`).

## Presencia en esta colección

Se conserva el **instalador del cliente Windows 3.03** (diciembre de 2000), de **793 600 bytes**, con SHA-256 `4d89ad1e…`. El archivo llegó al archivo con el nombre `SETI@HOMA.exe`; para publicarlo se renombró a `SETIhome_3.03_Windows.exe` (el signo `@` no es válido en las rutas de descarga).

Es software **gratuito distribuido por UC Berkeley**; se guarda como copia de estudio en la colección privada, sin afirmar derechos de redistribución. El proyecto mantiene su [sitio oficial](https://setiathome.berkeley.edu/), hoy en hibernación.

## Uso personal

Lo usé entre **2000 y 2004**, aproximadamente. En esa época el protector de pantalla era la forma de ver el trabajo que la máquina hacía cuando nadie la estaba usando: las gráficas del análisis aparecían en lugar del salvapantallas y el icono de la bandeja indicaba que la unidad de trabajo seguía avanzando. Hacia 2004 dejé de ejecutarlo.

## Transición

El proyecto original —hoy llamado **SETI@home Classic**— funcionó del 17 de mayo de 1999 al **15 de diciembre de 2005**, cuando fue reemplazado por la plataforma **BOINC**, que permitía sumar otros proyectos de computación voluntaria. SETI@home sobre BOINC siguió activo hasta **marzo de 2020**, cuando entró en hibernación; el análisis de sus datos continúa del lado del servidor.

> **Nota de fechas**: los años de uso (2000–2004) son **aproximados**, declarados por el dueño. La versión del cliente (3.03, diciembre de 2000) se identifica por las notas de versión incluidas en el propio instalador.
