"""Product data for the _lib and _ide batch (2026-12-06).

One dict per ficha: metadata, prose and the artifacts that belong to it.
Used by build_lib_ide_batch.py to write content/tools/<slug>.md, patch the
existing fichas (atom, eclipse, visual-studio), update taxonomy and build the
upload manifest. Text is Spanish (published content); code and comments English.
"""

NEW = [
    {
        "slug": "sun-java-studio-creator",
        "name": "Sun Java Studio Creator",
        "year": 2006,
        "category": "editor",
        "family": "ides-java",
        "tags": ["ide", "java", "jsf", "sun", "rad", "visual"],
        "context": "El IDE visual de Sun para JavaServer Faces: arrastrar componentes y ver la página en el navegador. La herramienta con la que enseñé JSF en la época de Java EE 5.",
        "related": ["sun-one-studio", "netbeans", "java-ee"],
        "body": """Sun Java Studio Creator fue la apuesta de Sun por el desarrollo visual de aplicaciones web. Heredero directo de **Project Rave**, construido sobre NetBeans, ofrecía un lienzo de componentes JSF, enlace de datos por arrastre y despliegue directo al servidor. No era un editor de código con plugins: era una herramienta pensada para ensamblar aplicaciones sin escribir el ciclo de vida.

## Qué se conserva

- **Sun Java Studio Creator 2 Update 1** — instalador para Windows (`creator-2_1-windows-ml.exe`), el que usé para los ejemplos de JavaServer Faces y componentes JSF.

## Por qué se conserva

El producto desapareció cuando Sun unificó sus herramientas en NetBeans 6: sus proyectos, componentes y el modelo visual no tienen equivalente moderno. Conservar el instalador permite reconstruir aquel flujo de trabajo y entender la generación anterior a los frameworks modernos de frontend.

## Nota de fechas

El año registrado (2006) corresponde a la edición conservada (Creator 2 Update 1). Es la fecha del artefacto, no necesariamente la del primer uso.""",
        "assets": [
            ("_ide/creator-2_1-windows-ml.exe", "creator-2_1-windows-ml.exe", "Sun Java Studio Creator 2 Update 1", "Windows x86 (multilenguaje)", 2006,
             "Sun Microsystems: propietario, distribución gratuita de la época. Archivo personal."),
        ],
    },
    {
        "slug": "sun-one-studio",
        "name": "Sun ONE Studio",
        "year": 2003,
        "category": "editor",
        "family": "ides-java",
        "tags": ["ide", "java", "sun", "netbeans", "iplanet"],
        "context": "La edición Sun de NetBeans en la transición a iPlanet/Sun ONE: el IDE con el que trabajé Java en la primera mitad de los 2000.",
        "related": ["netbeans", "forte-for-java", "sun-java-studio-creator"],
        "body": """Antes de que NetBeans fuera un proyecto abierto con nombre propio, Sun lo empaquetó dentro de su línea **Sun ONE** junto a iPlanet. Sun ONE Studio 5 era NetBeans 3.6 con la marca, el instalador y los módulos de Sun: editor Java, depurador, soporte de JSP/servlets y el JDK incluido.

## Qué se conserva

- **Sun ONE Studio 5 Update 1, Standard Edition** — instalador para Windows (`s1s5u1se-win-en.exe`) y el JDK 1.4.1_02 que el propio Sun ONE Studio traía; ese JDK se conserva en la ficha [Java SE](java-se.md), donde se publica junto al resto de la familia.

## Por qué se conserva

Es la prueba de cómo se distribuía Java en la era Sun ONE: un IDE con su propio JDK embebido, licencias separadas y una instalación que hoy no existe en ningún espejo. También explica la línea directa Forte for Java → Sun ONE Studio → NetBeans.

## Nota de fechas

El año registrado (2003) corresponde a la actualización conservada (Studio 5 Update 1). El instalador base de Studio 5 no está en el archivo.""",
        "assets": [
            ("_ide/Sun ONE Studio 5/s1s5u1se-win-en.exe", "s1s5u1se-win-en.exe", "Sun ONE Studio 5 Update 1 (SE)", "Windows x86 (inglés)", 2003,
             "Sun Microsystems: propietario, distribución gratuita de la época. Archivo personal."),
        ],
    },
    {
        "slug": "forte-for-java",
        "name": "Forte for Java",
        "year": 2000,
        "category": "editor",
        "family": "ides-java",
        "tags": ["ide", "java", "sun", "netbeans", "open-source"],
        "context": "El IDE gratuito de Sun anterior a NetBeans: el primer entorno Java con el que trabajé de forma continua.",
        "related": ["netbeans", "sun-one-studio"],
        "body": """Forte for Java fue el IDE de Sun para Java en el cambio de siglo. Existía en edición Community (gratuita) y Enterprise (comercial), ambas sobre el mismo núcleo que Sun liberaría después como **NetBeans**. Fue el puente entre el Forte de los 90 y la plataforma abierta que llegó después.

## Qué se conserva

- **Forte for Java Community Edition** — instalador para Windows (`ffj_ce_win32.exe`), con la JVM y los módulos de la edición comunitaria.

## Por qué se conserva

Marca el punto de partida de la línea NetBeans y documenta la época en que Sun competía con Visual Café, JBuilder y Visual Age for Java. El binario ya no se distribuye y solo aparece en archivos personales.

## Nota de fechas

El año registrado (2000) es la fecha de la edición Community conservada; el instalador no incluye una versión legible en sus recursos, así que se ha identificado por nombre y contenido. Es una estimación revisable.""",
        "assets": [
            ("_ide/ffj_ce_win32.exe", "ffj_ce_win32.exe", "Forte for Java Community Edition", "Windows x86", 2000,
             "Sun Microsystems: propietario, distribución gratuita de la época. Archivo personal."),
        ],
    },
    {
        "slug": "jcreator",
        "name": "JCreator",
        "year": 2001,
        "category": "editor",
        "family": "ides-java",
        "tags": ["ide", "java", "windows", "xinox", "ligero"],
        "context": "El IDE Java ligero de Windows: arrancaba en segundos y funcionaba con cualquier JDK. Lo usé para prácticas y equipos con pocos recursos.",
        "related": ["bluej", "sun-one-studio"],
        "body": """JCreator, de Xinox Software, era el IDE Java que no pedía nada: un ejecutable nativo de Windows, sin máquina virtual propia, que usaba el JDK instalado y arrancaba en segundos. Frente a Eclipse y NetBeans, su propuesta era la velocidad y la simplicidad.

## Qué se conserva

- **JCreator Pro 3.10** — instalador de la edición Pro (`JCreator 3.10.exe`).
- **JCreator Pro 2.5** — paquete de instalación (`JCreatorPro25.zip`). Se publica una copia limpia: el ZIP original incluía un ejecutable de clave (`KEY.exe`) y un DIZ de release, que quedan en cuarentena y no viajan al servidor.

## Por qué se conserva

Fue la alternativa práctica en aulas donde Eclipse no cabía o no arrancaba. Conserva además dos generaciones del producto (2.5 y 3.10) que muestran la evolución de un IDE comercial pequeño frente a la plataforma abierta.

## Nota de fechas

El año registrado (2001) corresponde a JCreator Pro 2.5, la edición más antigua conservada; 3.10 es de 2003. Son fechas de artefacto, no necesariamente de primer uso.""",
        "assets": [
            ("_ide/JCreator/JCreator 3.10.exe", "JCreator-3.10-setup.exe", "JCreator Pro 3.10", "Windows x86", 2003,
             "Xinox Software: propietario, edición Pro de la época. Archivo personal."),
            ("_ide/JCreator/JCreatorPro25.zip", "jcreator-pro-2.5.zip", "JCreator Pro 2.5", "Windows x86 (zip limpio, sin KEY.exe)", 2001,
             "Xinox Software: propietario. Copia limpia sin el ejecutable de clave ni el DIZ del release."),
        ],
    },
    {
        "slug": "jdeveloper",
        "name": "Oracle JDeveloper",
        "year": 2017,
        "category": "editor",
        "family": "ides-java",
        "tags": ["ide", "java", "oracle", "adf", "soa"],
        "context": "El IDE de Oracle para Java EE, ADF y SOA. La herramienta de los cursos Oracle que no eran de base de datos.",
        "related": ["netbeans", "oracle-database", "java-ee"],
        "body": """JDeveloper es el IDE gratuito de Oracle: Java EE, ADF, SOA Suite y el modelado de servicios en una sola aplicación. Durante años fue la alternativa oficial a Eclipse en el mundo Oracle, con su propio ciclo de vida y su propio servidor de aplicaciones integrado.

## Qué se conserva

- **Oracle JDeveloper 12.2.1.3** — dos instaladores para Linux x64: el archivo `.bin` ejecutable y el `.zip` equivalente, tal como los publicaba Oracle Technology Network.

## Por qué se conserva

Los instaladores de JDeveloper dependen de versiones concretas de JDK y de los servidores de Oracle; cuando Oracle retira una versión, reconstruir el entorno es casi imposible. Es además la herramienta con la que se explican ADF y SOA en los cursos de Oracle University.

## Nota de fechas

El año registrado (2017) es el de la versión 12.2.1.3 conservada. La colección no incluye versiones anteriores de JDeveloper.""",
        "assets": [
            ("_ide/JDeveloper/jdev_suite_122130_linux64.bin", "jdev_suite_122130_linux64.bin", "Oracle JDeveloper 12.2.1.3", "Linux x64 (instalador .bin)", 2017,
             "Oracle: propietario, licencia OTN de desarrollo gratuito. Archivo personal."),
            ("_ide/JDeveloper/jdev_suite_122130_linux64-2.zip", "jdev_suite_122130_linux64-2.zip", "Oracle JDeveloper 12.2.1.3", "Linux x64 (.zip)", 2017,
             "Oracle: propietario, licencia OTN de desarrollo gratuito. Archivo personal."),
        ],
    },
    {
        "slug": "magicdraw",
        "name": "MagicDraw",
        "year": 2007,
        "category": "tool",
        "family": "modelado-uml",
        "tags": ["uml", "modelado", "no-magic", "java", "mda"],
        "context": "El modelador UML de No Magic: el más completo que usé antes de Enterprise Architect. La edición Community era gratuita y suficiente para clase.",
        "related": ["enterprise-architect", "visual-paradigm", "umlet"],
        "body": """MagicDraw es un modelador UML profesional de No Magic, escrito en Java, con generación de código, ingeniería inversa y soporte de MDA. La edición **Community** era gratuita y conservaba casi todo el editor de diagramas, lo que la hacía ideal para cursos de análisis y diseño.

## Qué se conserva

- **MagicDraw 15.5 Community Edition** — instalador para Windows (`MD_UML_155_CE_win.exe`) y distribución sin instalador (`MD_UML_155_CE_no_install.zip`), más la documentación HTML de la edición.

## Por qué se conserva

Fue mi herramienta de modelado antes de pasar a Enterprise Architect. La edición Community ya no existe con ese nombre (No Magic fue absorbida por Dassault y el producto se convirtió en Cameo Systems Modeler), así que el instalador es una pieza rara.

## Nota de fechas

El año registrado (2007) corresponde a MagicDraw 15.5 CE, la única versión de MagicDraw en el archivo.""",
        "assets": [
            ("_ide/MagicDraw/MD_UML_155_CE_win.exe", "MD_UML_155_CE_win.exe", "MagicDraw 15.5 CE", "Windows x86", 2007,
             "No Magic: propietario; Community Edition gratuita de la época. Archivo personal."),
            ("_ide/MagicDraw/MD_UML_155_CE_no_install.zip", "MD_UML_155_CE_no_install.zip", "MagicDraw 15.5 CE", "Distribución sin instalador (zip)", 2007,
             "No Magic: propietario; Community Edition gratuita. Archivo personal."),
        ],
    },
    {
        "slug": "enterprise-architect",
        "name": "Enterprise Architect",
        "year": 2006,
        "category": "tool",
        "family": "modelado-uml",
        "tags": ["uml", "modelado", "sparx", "windows"],
        "context": "El modelador UML de Sparx: menos vistoso que Rational, pero rápido, barato y con todo lo necesario para ingeniería de software.",
        "related": ["magicdraw", "together-architect", "visual-paradigm"],
        "body": """Enterprise Architect, de Sparx Systems, se ganó su lugar por una razón simple: ofrecía modelado UML completo, generación de código e ingeniería inversa por una fracción del precio de Rational Rose. Su interfaz era sobria y su rendimiento, excelente.

## Qué se conserva

- **Enterprise Architect 6.1 (build 791)** — instalador de la versión de evaluación de 30 días (`easetup.exe`). La carpeta original incluía además un ejecutable parcheado y un NFO dentro de `educationz/`; ese material queda en cuarentena y no se publica.

## Por qué se conserva

Es la versión con la que modelé proyectos personales y de docencia. La 6.1 es de la época en que EA competía directamente con Rose y Together, antes de convertirse en la suite de arquitectura actual.

## Nota de fechas

El año registrado (2006) es el de EA 6.1. El instalador es la **evaluación de 30 días** original de Sparx, no una licencia.""",
        "assets": [
            ("_ide/Enterprise.Architect.v6.1.791/easetup.exe", "easetup-6.1.791.exe", "Enterprise Architect 6.1.791", "Windows x86 (trial 30 días)", 2006,
             "Sparx Systems: propietario; instalador de evaluación de 30 días. Archivo personal."),
        ],
    },
    {
        "slug": "together-architect",
        "name": "Borland Together Architect",
        "year": 2002,
        "category": "tool",
        "family": "modelado-uml",
        "tags": ["uml", "modelado", "borland", "java", "mda"],
        "context": "El modelador UML de Borland, heredado de TogetherSoft: diagramas vivos sincronizados con el código Java.",
        "related": ["enterprise-architect", "magicdraw", "delphi"],
        "body": """Together Architect llegó a Borland con la compra de TogetherSoft. Su idea central era el **diagrama vivo**: el modelo UML y el código Java se mantenían sincronizados, de modo que cambiar una clase actualizaba el diagrama y viceversa. Fue una de las primeras herramientas en hacer real el ida y vuelta entre modelo y código.

## Qué se conserva

- **Borland Together Architect 1.0** — instalador para Windows (`tga_setup.exe`). La carpeta original traía un `keygen.jar` y un NFO en `educationz/`; quedan en cuarentena y no se publican.

## Por qué se conserva

Representa la generación MDA de principios de los 2000 y el intento de Borland de cubrir todo el ciclo de vida Java. El producto desapareció con la venta de Borland a Micro Focus; el instalador solo sobrevive en archivos como este.

## Nota de fechas

El año registrado (2002) corresponde a Together Architect 1.0. Es una estimación a partir de la versión y del instalador (InstallAnywhere 5).""",
        "assets": [
            ("_ide/Borland Together Architect v1.0/tga_setup.exe", "tga_setup.exe", "Borland Together Architect 1.0", "Windows x86", 2002,
             "Borland: propietario. Archivo personal; el keygen del lote queda en cuarentena."),
        ],
    },
    {
        "slug": "fujaba",
        "name": "Fujaba Tool Suite",
        "year": 2005,
        "category": "tool",
        "family": "modelado-uml",
        "tags": ["uml", "modelado", "universidad", "grafos", "mda"],
        "context": "La suite de modelado de la Universidad de Paderborn: UML con reescritura de grafos y generación de código. La conocí en el entorno académico.",
        "related": ["together-architect", "umlet"],
        "body": """Fujaba nació en la Universidad de Paderborn como una herramienta de desarrollo dirigido por modelos basada en **reescritura de grafos**. No era solo un editor UML: permitía definir transformaciones, generar código y simular el comportamiento de los modelos. Se distribuía gratuitamente para uso académico.

## Qué se conserva

- **Fujaba Tool Suite 4.3.1 (Developer)** — el árbol completo: instalador, plugins de ejemplo (parser Java, generación SVG, creador de plugins), documentación en PDF y el ejemplo del ascensor.

## Por qué se conserva

Es un ejemplo poco común de herramienta académica de modelado que llegó a usarse en cursos reales. Su enfoque de transformación de grafos anticipó ideas que después aparecieron en herramientas MDA comerciales.

## Nota de fechas

El año registrado (2005) corresponde a Fujaba 4.3.1. La fecha es la del artefacto; el primer contacto pudo ser anterior.""",
        "assets": [
            ("_ide/Fujaba", "fujaba-toolsuite-4.3.1-tree.zip", "Fujaba Tool Suite 4.3.1", "Árbol completo (instalador, plugins, docs, ejemplo)", 2005,
             "Universidad de Paderborn: distribución académica gratuita. Archivo personal."),
        ],
    },
    {
        "slug": "poseidon",
        "name": "Poseidon for UML",
        "year": 2004,
        "category": "tool",
        "family": "modelado-uml",
        "tags": ["uml", "modelado", "gentleware", "java"],
        "context": "El UML fácil de Gentleware: la edición Community era la forma más rápida de dibujar un diagrama de clases sin pelear con la herramienta.",
        "related": ["magicdraw", "visual-paradigm", "umlet"],
        "body": """Poseidon for UML, de Gentleware, era un modelador escrito en Java con una interfaz limpia y una edición Community gratuita. Su punto fuerte era la curva de aprendizaje: se podía empezar a modelar sin leer un manual, algo que no ocurría con Rational Rose.

## Qué se conserva

- **Poseidon for UML Community Edition 2.5** — instalador para Windows (`PoseidonCE_2_5_0_Installer.exe`).

## Por qué se conserva

Fue una de las primeras herramientas UML que usé para docencia por su simplicidad. Gentleware discontinuó el producto y la edición Community ya no se distribuye.

## Nota de fechas

El año registrado (2004) corresponde a Poseidon 2.5 CE. El instalador no declara una fecha interna legible; la estimación viene de la versión y del instalador InstallAnywhere 5.""",
        "assets": [
            ("_ide/PoseidonCE_2_5_0_Installer.exe", "PoseidonCE_2_5_0_Installer.exe", "Poseidon for UML 2.5 CE", "Windows x86", 2004,
             "Gentleware: propietario; Community Edition gratuita. Archivo personal."),
        ],
    },
    {
        "slug": "visual-paradigm",
        "name": "Visual Paradigm for UML",
        "year": 2004,
        "category": "tool",
        "family": "modelado-uml",
        "tags": ["uml", "modelado", "visual-paradigm", "java", "codegen"],
        "context": "El modelador UML con generación de código e ingeniería inversa: una alternativa asequible a Rose para proyectos Java.",
        "related": ["magicdraw", "enterprise-architect", "poseidon"],
        "body": """Visual Paradigm for UML apareció como una alternativa moderna a Rational Rose: diagramas UML, generación de código, ingeniería inversa y sincronización con el código. La edición Standard/SE era gratuita para uso no comercial, lo que la hizo popular en universidades.

## Qué se conserva

- **Visual Paradigm for UML Standard Edition 2004** — instalador para Windows (`vpumlse_20040705.exe`), build del 5 de julio de 2004.

## Por qué se conserva

Documenta la generación de herramientas UML que compitió con Rose y Together en la época previa a los IDEs modernos. La edición SE desapareció del sitio de Visual Paradigm hace años.

## Nota de fechas

El año registrado (2004) sale del propio nombre del instalador (`20040705`). Es la fecha de compilación del artefacto.""",
        "assets": [
            ("_ide/vpumlse_20040705.exe", "vpumlse_20040705.exe", "Visual Paradigm for UML SE 2004", "Windows x86", 2004,
             "Visual Paradigm: propietario; Standard Edition gratuita de la época. Archivo personal."),
        ],
    },
    {
        "slug": "soapui",
        "name": "SoapUI",
        "year": 2017,
        "category": "tool",
        "family": "pruebas-de-software",
        "tags": ["soap", "rest", "testing", "api", "java", "open-source"],
        "context": "La herramienta libre para probar servicios web: SOAP, REST, seguridad y automatización. La usé en cursos de integración y APIs.",
        "related": ["spring-tool-suite", "java-ee", "netbeans"],
        "body": """SoapUI, de SmartBear (antes Eviware), se convirtió en el estándar de facto para probar servicios web sin escribir código: se importa un WSDL o un OpenAPI, se generan peticiones y se valida la respuesta. La edición open source cubre SOAP, REST, JMS y pruebas funcionales.

## Qué se conserva

- **SoapUI 5.4.0 (x64)** — instalador para Linux (`SoapUI-x64-5.4.0.sh`). Las dos pequeñas configuraciones XML del lote son ajustes personales del entorno, no parte del producto, y quedan fuera de la publicación.

## Por qué se conserva

Fue la herramienta de pruebas de servicios en los cursos de integración. La edición open source cambió de manos y de distribución; el instalador 5.4.0 para Linux ya no se ofrece.

## Nota de fechas

El año registrado (2017) es el de SoapUI 5.4.0, la única versión del producto en el archivo.""",
        "assets": [
            ("_ide/SoapUI/SoapUI-x64-5.4.0.sh", "SoapUI-x64-5.4.0.sh", "SoapUI 5.4.0", "Linux x64", 2017,
             "SmartBear/Eviware: licencia LGPL de la edición open source. Archivo personal."),
        ],
    },
    {
        "slug": "spring-tool-suite",
        "name": "Spring Tool Suite",
        "year": 2019,
        "category": "editor",
        "family": "ides-java",
        "tags": ["ide", "java", "spring", "eclipse", "framework"],
        "context": "Eclipse con Spring dentro: el IDE que usé para proyectos con Spring Boot cuando Eclipse a secas se quedaba corto.",
        "related": ["eclipse", "java-se"],
        "body": """Spring Tool Suite (STS) es una distribución de Eclipse mantenida por Pivotal/VMware con las herramientas de Spring integradas: asistente de proyectos Spring Boot, edición de `application.properties`, dashboard de beans y soporte de Spring Data. Se instala como un Eclipse completo o como plugins sobre uno existente.

## Qué se conserva

- **Spring Tool Suite 3.9.11** — distribución completa para Windows x64 sobre Eclipse 4.12 (2019-06), en el ZIP oficial (`spring-tool-suite-3.9.11.RELEASE-e4.12.0-win32-x86_64.zip`).

## Por qué se conserva

Muestra cómo se trabajaba Spring antes de que VS Code y los plugins modernos se impusieran: un Eclipse empaquetado con todo el ecosistema. La rama 3.x de STS ya no recibe actualizaciones.

## Nota de fechas

El año registrado (2019) es el de la distribución conservada (STS 3.9.11 sobre Eclipse 4.12).""",
        "assets": [
            ("_ide/spring-tool-suite-3.9.11.RELEASE-e4.12.0-win32-x86_64.zip", "spring-tool-suite-3.9.11.RELEASE-e4.12.0-win32-x86_64.zip", "Spring Tool Suite 3.9.11", "Windows x64 (Eclipse 4.12)", 2019,
             "Spring/Pivotal: EPL. Archivo personal."),
        ],
    },
    {
        "slug": "bluej",
        "name": "BlueJ",
        "year": 2010,
        "category": "editor",
        "family": "ides-java",
        "tags": ["ide", "java", "educacion", "objetos", "principiantes"],
        "context": "El IDE para aprender objetos: instancias en el escritorio, inspección visual y cero configuración. Lo usé en los primeros cursos de programación.",
        "related": ["jcreator", "netbeans", "java-se"],
        "body": """BlueJ nació en la Universidad de Kent como un entorno para enseñar programación orientada a objetos. Su idea es simple y potente: en vez de una jerarquía de archivos, el estudiante ve las clases como cajas, crea objetos y los inspecciona en el escritorio. El depurador muestra el estado de los objetos sin detenerse en el código.

## Qué se conserva

- **BlueJ 3.1.0** — instalador MSI para Windows (`bluej-310.msi`).

## Por qué se conserva

Es la herramienta con la que muchos estudiantes entendieron por primera vez qué es una instancia. Sigue siendo software libre y activo, pero la versión 3.1.0 ya no se distribuye desde el sitio oficial.

## Nota de fechas

El año registrado (2010) es el de BlueJ 3.1.0. La fecha de primer uso en clase pudo ser anterior o posterior.""",
        "assets": [
            ("_ide/bluej-310.msi", "bluej-310.msi", "BlueJ 3.1.0", "Windows (MSI)", 2010,
             "BlueJ: GPL con Classpath Exception. Archivo personal."),
        ],
    },
    {
        "slug": "nvu",
        "name": "Nvu",
        "year": 2005,
        "category": "tool",
        "family": "diseno-web",
        "tags": ["html", "editor", "wysiwyg", "web", "open-source"],
        "context": "El editor HTML visual libre que usé para las primeras prácticas de diseño web: ver la página y editar a la vez, sin escribir etiquetas.",
        "related": ["mozilla-firefox", "xara-webstyle"],
        "body": """Nvu fue un editor web WYSIWYG construido sobre el motor de Composer de Netscape/Mozilla. Su promesa era editar páginas como se ven en el navegador, con validación de HTML, gestión de sitios y publicación por FTP. Linspire financió su desarrollo y lo distribuyó gratuitamente.

## Qué se conserva

- **Nvu 1.0** — instalador completo para Windows (`nvu-1.0-win32-installer-full.exe`), con todos los componentes del editor.

## Por qué se conserva

Fue la puerta de entrada al HTML para quien no quería programar a mano. Nvu se discontinuó a favor de KompoZer y SeaMonkey Composer, y el instalador original es difícil de encontrar.

## Nota de fechas

El año registrado (2005) es el de Nvu 1.0, la única versión del producto en el archivo.""",
        "assets": [
            ("_ide/nvu-1.0-win32-installer-full.exe", "nvu-1.0-win32-installer-full.exe", "Nvu 1.0", "Windows x86 (instalador completo)", 2005,
             "Linspire/Mozilla: software libre (MPL/GPL/LGPL). Archivo personal."),
        ],
    },
    {
        "slug": "scene-builder",
        "name": "JavaFX Scene Builder",
        "year": 2013,
        "category": "tool",
        "family": "interfaces-graficas",
        "tags": ["javafx", "ui", "diseno", "oracle", "java"],
        "context": "El diseñador visual de interfaces JavaFX: arrastrar controles y generar FXML. Lo usé cuando JavaFX sustituyó a Swing en los cursos.",
        "related": ["javafx", "java-se", "abagui-builder"],
        "body": """Scene Builder es la herramienta visual de JavaFX: se arrastran controles sobre un lienzo, se ajustan propiedades y se obtiene un archivo **FXML** que la aplicación carga en tiempo de ejecución. Separó el diseño de la interfaz del código Java, algo que Swing nunca tuvo de forma nativa.

## Qué se conserva

- **JavaFX Scene Builder 1.1** — instalador MSI para Windows (`javafx_scenebuilder-1_1-windows.msi`).
- **JavaFX Scene Builder 2.0** — instalador MSI (`javafx_scenebuilder-2_0-windows.msi`), la versión que acompañó a Java 8.

## Por qué se conserva

Son las dos generaciones de la herramienta de Oracle antes de que pasara a la comunidad OpenJFX. La 1.1 y la 2.0 ya no se descargan de los sitios oficiales.

## Nota de fechas

Los años registrados (2013 para 1.1 y 2014 para 2.0) son los de las versiones conservadas.""",
        "assets": [
            ("_ide/javafx_scenebuilder-1_1-windows.msi", "javafx_scenebuilder-1_1-windows.msi", "Scene Builder 1.1", "Windows (MSI)", 2013,
             "Oracle: propietario, distribución gratuita de la época. Archivo personal."),
            ("_ide/javafx_scenebuilder-2_0-windows.msi", "javafx_scenebuilder-2_0-windows.msi", "Scene Builder 2.0", "Windows (MSI)", 2014,
             "Oracle: propietario, distribución gratuita de la época. Archivo personal."),
        ],
    },
    {
        "slug": "abagui-builder",
        "name": "ABA GUI Builder",
        "year": 2005,
        "category": "tool",
        "family": "interfaces-graficas",
        "tags": ["gui", "java", "swing", "diseno", "abacus"],
        "context": "Un constructor visual de interfaces Swing: la forma rápida de montar formularios Java sin escribir layouts a mano.",
        "related": ["scene-builder", "java-se"],
        "body": """ABA GUI Builder, de Abacus Research AG, era un editor visual de interfaces **Swing**: se colocaban componentes sobre un formulario, se ajustaban propiedades y se generaba el código Java del layout. Fue una alternativa práctica a programar GridBagLayout a mano.

## Qué se conserva

- **ABA GUI Builder 1.8.1** — instalador para Windows (`abaguibuilder-1.8.1.exe`).

## Por qué se conserva

Documenta una época en la que Swing era la interfaz de escritorio de Java y los constructores visuales eran la norma. El producto es prácticamente invisible en la web actual.

## Nota de fechas

El año registrado (2005) corresponde a la versión 1.8.1 conservada (copyright del instalador: 2005).""",
        "assets": [
            ("_ide/abaguibuilder-1.8.1.exe", "abaguibuilder-1.8.1.exe", "ABA GUI Builder 1.8.1", "Windows x86", 2005,
             "Abacus Research AG: propietario; distribución de evaluación. Archivo personal."),
        ],
    },
    {
        "slug": "savvion-process-modeler",
        "name": "Savvion Process Modeler",
        "year": 2003,
        "category": "tool",
        "family": "procesos",
        "tags": ["bpm", "procesos", "modelado", "savvion", "java"],
        "context": "El modelador de procesos de Savvion: diagramas de flujo de negocio antes de que BPMN fuera el estándar que es hoy.",
        "related": ["enterprise-architect", "together-architect"],
        "body": """Savvion BusinessManager fue una de las primeras suites BPM en Java. Su **Process Modeler** permitía dibujar procesos de negocio, asignar responsables y simular el flujo antes de desplegarlo en el servidor de procesos. Era la época previa a la estandarización de BPMN 2.0.

## Qué se conserva

- **Savvion Process Modeler** — paquete ZIP con el ejecutable del modelador y la introducción interactiva (`Savvion.zip`, 45,8 MB). El ejecutable está compilado en mayo de 2003.

## Por qué se conserva

Es una pieza de la historia de BPM empresarial que desapareció cuando Savvion fue adquirida por Progress Software. Documenta cómo se modelaban procesos antes de los estándares actuales.

## Nota de fechas

El año registrado (2003) procede de la fecha de compilación del ejecutable (20 de mayo de 2003).""",
        "assets": [
            ("_ide/Savvion.zip", "savvion-process-modeler-2003.zip", "Savvion Process Modeler", "Windows (ZIP con modelador e introducción)", 2003,
             "Savvion/Progress: propietario. Archivo personal."),
        ],
    },
    {
        "slug": "bluetooth-suite",
        "name": "IVT Bluetooth Suite",
        "year": 2013,
        "category": "tool",
        "family": "controladores",
        "tags": ["bluetooth", "driver", "windows", "ivt"],
        "context": "La pila Bluetooth de IVT para Windows 8/8.1: la que hacía funcionar los adaptadores que Windows no reconocía.",
        "related": [],
        "body": """Bluetooth Suite de IVT fue una de las pilas Bluetooth más extendidas en portátiles y adaptadores OEM. Para Windows 8 y 8.1, este paquete instalaba el stack completo —emparejamiento, perfiles A2DP/HFP, transferencia de archivos— sobre equipos cuyo driver genérico no funcionaba.

## Qué se conserva

- **IVT Bluetooth Suite 8.0.1.316** — instalador x64 para Windows 8/8.1 (`V8.0.1.316_x64_Win8_Win8.1.exe`).

## Por qué se conserva

Los drivers de las pilas Bluetooth OEM desaparecen del sitio del fabricante y dejan hardware perfectamente funcional sin soporte. Este paquete es la versión que usé para recuperar adaptadores en equipos de trabajo.

## Nota de fechas

El año registrado (2013) corresponde a la versión 8.0.1.316 para Windows 8.1. Es la fecha del artefacto.""",
        "assets": [
            ("_ide/V8.0.1.316_x64_Win8_Win8.1.exe", "bluetooth-suite-8.0.1.316-x64.exe", "Bluetooth Suite 8.0.1.316", "Windows x64 (Windows 8/8.1)", 2013,
             "IVT Corporation: propietario; paquete OEM de la época. Archivo personal."),
        ],
    },
    {
        "slug": "oracle-linux",
        "name": "Oracle Linux",
        "year": 2014,
        "category": "os",
        "family": None,
        "tags": ["linux", "oracle", "rhel", "servidor", "sistema"],
        "context": "El Linux de Oracle: RHEL recompilado con su kernel Unbreakable. Lo usé para probar bases de datos Oracle sobre el sistema del fabricante.",
        "related": ["oracle-database"],
        "body": """Oracle Linux es la distribución de Oracle basada en Red Hat Enterprise Linux, con el kernel **Unbreakable Enterprise Kernel** y soporte de la propia Oracle. Es el sistema que Oracle certifica para sus bases de datos y su middleware, y una de las pocas distribuciones empresariales que se pueden descargar sin coste.

## Qué se conserva

- **Oracle Linux 7.0 Server x86_64** — imagen ISO completa de instalación (`V46135-01.iso`, 4,17 GB), etiquetada `OL-7.0 Server.x86_64`.
- **Oracle Linux 7.0 x86_64** — imagen ISO de instalación reducida (`V46138-01.iso`, 359 MB), etiquetada `OL-7.0 x86_64`.

## Por qué se conserva

Las ISOs de Oracle Linux son gratuitas y redistribuibles, pero Oracle retira las versiones antiguas de su repositorio. Tener la 7.0 permite reconstruir un entorno de laboratorio para Oracle Database sin depender de espejos de terceros.

## Nota de fechas

El año registrado (2014) es el de Oracle Linux 7.0, la versión conservada.""",
        "assets": [
            ("_ide/V46135-01.iso", "V46135-01.iso", "Oracle Linux 7.0 Server", "x86_64 (ISO de instalación)", 2014,
             "Oracle Linux: software libre (GPL y licencias de cada paquete); distribución gratuita."),
            ("_ide/V46138-01.iso", "V46138-01.iso", "Oracle Linux 7.0", "x86_64 (ISO de instalación reducida)", 2014,
             "Oracle Linux: software libre; distribución gratuita."),
        ],
    },
    {
        "slug": "jakarta-struts",
        "name": "Jakarta Struts",
        "year": 2003,
        "category": "tool",
        "family": "java",
        "tags": ["java", "mvc", "struts", "apache", "web"],
        "context": "El framework MVC de Apache para Java web: el que se estudiaba antes de Spring MVC. La base de muchos ejemplos de servlets y JSP.",
        "related": ["java-ee", "netbeans", "spring-tool-suite"],
        "body": """Jakarta Struts fue el primer framework MVC ampliamente adoptado en Java web. Su modelo de acciones, formularios y archivos de configuración XML estructuró la manera de escribir aplicaciones web en la era de JSP y servlets, antes de que Spring MVC y JSF se popularizaran.

## Qué se conserva

- **Jakarta Struts 1.1** — distribución completa (`jakarta-struts-1.1.zip`) con librerías, ejemplos y documentación.

## Por qué se conserva

Es la puerta de entrada al MVC en Java para toda una generación de desarrolladores. La rama 1.x está descatalogada y el ZIP oficial ya no se publica.

## Nota de fechas

El año registrado (2003) es el de la versión 1.1 conservada. La fecha de primer uso académico pudo ser posterior.""",
        "assets": [
            ("_lib/jakarta-struts-1.1.zip", "jakarta-struts-1.1.zip", "Jakarta Struts 1.1", "Distribución completa (ZIP)", 2003,
             "Apache Software Foundation: Apache License. Archivo personal."),
        ],
    },

    {
        "slug": "oepe",
        "name": "Oracle Enterprise Pack for Eclipse",
        "year": 2014,
        "category": "editor",
        "family": "ides-java",
        "tags": ["ide", "java", "oracle", "eclipse", "weblogic", "adf"],
        "context": "Eclipse con las herramientas de Oracle dentro: WebLogic, ADF y SOA. La vía de Oracle para quien no quería cambiar a JDeveloper.",
        "related": ["eclipse", "jdeveloper", "java-ee"],
        "body": """Oracle Enterprise Pack for Eclipse (OEPE) es una distribución de Eclipse mantenida por Oracle con sus plugins de WebLogic Server, ADF, SOA y Coherence. Permite desarrollar para el stack Oracle sin salir de Eclipse, y fue la alternativa oficial a JDeveloper durante años.

## Qué se conserva

- **OEPE 12.1.2.3** — distribución sobre Eclipse Kepler para Windows x86_64 (`oepe-12.1.2.3-kepler-distro-win32-x86_64.zip`).
- **OEPE 12.2.1.8** — distribución sobre Eclipse Oxygen para Linux GTK x86_64 (`oepe-12.2.1.8-oxygen-distro-linux-gtk-x86_64.zip`).

## Por qué se conserva

Cada versión de OEPE está atada a una versión concreta de Eclipse y de WebLogic; cuando Oracle deja de publicarla, reconstruir el entorno es complicado. Además documenta la estrategia de Oracle de ofrecer su stack sobre dos IDEs a la vez.

## Nota de fechas

Los años registrados (2014 y 2016) son los de las dos distribuciones conservadas (Kepler SR2 y Oxygen).""",
        "assets": [
            ("_ide/Eclipse/oepe-12.1.2.3-kepler-distro-win32-x86_64.zip", "oepe-12.1.2.3-kepler-distro-win32-x86_64.zip", "OEPE 12.1.2.3", "Windows x64 (Eclipse Kepler)", 2014,
             "Oracle: propietario, distribución gratuita para desarrollo. Archivo personal."),
            ("_ide/Eclipse/oepe-12.2.1.8-oxygen-distro-linux-gtk-x86_64.zip", "oepe-12.2.1.8-oxygen-distro-linux-gtk-x86_64.zip", "OEPE 12.2.1.8", "Linux GTK x64 (Eclipse Oxygen)", 2016,
             "Oracle: propietario, distribución gratuita para desarrollo. Archivo personal."),
        ],
    },
]

# Artifacts that belong to existing fichas.
EXISTING = {
    "atom": [
        ("_ide/AtomSetup-x64.exe", "AtomSetup-x64.exe", "1.29.0", "Windows x64", 2018,
         "GitHub: MIT. Archivo personal."),
    ],
    "visual-studio": [
        ("_ide/VS2012_ULT_esn.iso", "VS2012_ULT_esn.iso", "2012 Ultimate (esn)", "Imagen ISO (español)", 2012,
         "Microsoft: propietario; imagen original de MSDN/Imagine. Colección privada."),
    ],
    "eclipse": [
        ("_ide/Eclipse/eclipse-inst-jre-win64.exe", "eclipse-inst-jre-win64.exe", "Installer 2021-06", "Windows x64 (instalador)", 2021,
         "Eclipse Foundation: EPL. Archivo personal."),
        ("_ide/Eclipse/eclipse-jee-galileo-win32.zip", "eclipse-jee-galileo-win32.zip", "Galileo 3.5 (JEE)", "Windows x86 (ZIP)", 2009,
         "Eclipse Foundation: EPL. Archivo personal."),
    ],
}
