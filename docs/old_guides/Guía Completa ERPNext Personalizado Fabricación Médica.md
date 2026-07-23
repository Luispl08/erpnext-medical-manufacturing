# **Arquitectura, Personalización y Despliegue de ERPNext: Guía Integral de Programación para la Manufactura Médica**

La convergencia entre la tecnología de la información y la manufactura de insumos médicos demanda plataformas empresariales que no solo parametricen los recursos productivos, sino que también garanticen una adherencia irrestricta a los marcos regulatorios internacionales. La implementación de un sistema de Planificación de Recursos Empresariales (ERP) en este sector exige un equilibrio preciso entre la flexibilidad operativa para desarrollar módulos propietarios y la rigidez sistémica necesaria para el aseguramiento de la calidad. La plataforma ERPNext, construida de manera nativa sobre el entorno de desarrollo web Frappe, proporciona una base arquitectónica orientada a metadatos que permite la rápida creación de aplicaciones y la alteración profunda de la interfaz gráfica y lógica de negocio. El presente informe constituye una guía exhaustiva y técnica sobre los procedimientos para ejecutar, descargar, instalar, personalizar y extender ERPNext. El objetivo central es instruir sobre la construcción de un sistema totalmente adaptado para una corporación de dispositivos médicos, abordando la alteración radical de la interfaz gráfica (rebranding y desarrollo frontend desacoplado en Vue.js), la integración de flujos de cumplimiento normativo (ISO 13485 y FDA 21 CFR Part 11), la inyección de módulos propietarios, y las directrices avanzadas de ingeniería en el backend.

## **Fundamentos y Topología de la Arquitectura Frappe**

El framework Frappe se define como una plataforma de desarrollo web full-stack, transaccional y orientada a metadatos, basada predominantemente en los lenguajes Python para la lógica de servidor y JavaScript (Node.js) para el motor de reactividad y empaquetado de activos. La persistencia de datos relacionales se gestiona mediante motores robustos como MariaDB o PostgreSQL, mientras que el manejo de cachés transaccionales, la gestión de sesiones en tiempo real (Socket.io) y el procesamiento de tareas asíncronas en segundo plano (Background Jobs) se orquestan a través de clústeres de Redis. El ciclo de vida integral de las aplicaciones, los sitios y la configuración del servidor web en Frappe se administra a través de una utilidad centralizada de línea de comandos denominada "Bench".1  
La comprensión de la topología de Frappe es el primer paso indispensable antes de acometer cualquier desarrollo. Frappe opera bajo una arquitectura multitenant (multiusuario), lo que significa que una única instalación del código fuente (el Bench) puede servir a múltiples bases de datos aisladas (denominadas Sitios o Sites), compartiendo los mismos ejecutables subyacentes pero aislando la información corporativa.2

## **Preparación del Entorno Operativo y Proceso de Instalación Base**

Para garantizar la estabilidad determinista en entornos de desarrollo y producción, se establece que las operaciones deben ejecutarse sobre distribuciones Linux robustas y de soporte prolongado (LTS), como Ubuntu 24.04. Como medida de seguridad fundamental y para evitar corrupciones de permisos en los sistemas de archivos, la instalación y gestión del entorno jamás debe realizarse empleando el usuario administrador (root). En su lugar, se debe proveer un usuario dedicado (típicamente denominado frappe-user) con privilegios escalables de ejecución mediante la utilidad sudo.4  
La preparación del servidor exige la instalación de dependencias del sistema operativo que abarcan bibliotecas de desarrollo, compiladores, y los motores de persistencia. La ejecución de actualizaciones de repositorios precede a la instalación de paquetes esenciales que incluyen herramientas de desarrollo de Python (Python 3.10 o superior, python3-dev, python3-venv), controladores de bases de datos relacionales (mariadb-server, mariadb-client), el servidor de estructuras de datos en memoria (redis-server), y utilidades de renderizado de documentos como wkhtmltopdf (estrictamente necesaria para la posterior generación de reportes clínicos y facturas en formato PDF).5  
El ecosistema frontend de Frappe, especialmente a partir de su versión 16, impone requerimientos específicos de Node.js, demandando la versión 24\. Para mantener el aislamiento y evitar conflictos con paquetes del sistema operativo, esta dependencia se gestiona óptimamente mediante el Node Version Manager (nvm), seguido de la instalación global del gestor de paquetes yarn y npm.4

### **Inicialización del Ecosistema Bench**

Una vez configuradas las dependencias binarias, el entorno de desarrollo se inicializa orquestando la construcción de un directorio estructurado que contendrá el código fuente de todas las aplicaciones y las configuraciones de los inquilinos. Este procedimiento se acciona ejecutando el comando bench init frappe-bench.1  
Este comando de inicialización desencadena una cascada de compilaciones automatizadas. En primer lugar, genera un entorno virtual de Python encapsulado (env) en el directorio objetivo, garantizando que las dependencias de los paquetes del framework no alteren el entorno global de Python del sistema operativo.1 En segundo lugar, clona el repositorio oficial de la aplicación base frappe y lo instala en este entorno virtual.1 Simultáneamente, emplea yarn para resolver e instalar el vasto árbol de módulos de Node.js requeridos, para culminar con la compilación de los activos estáticos (archivos CSS y JavaScript minificados) necesarios para proveer la interfaz gráfica administrativa predeterminada.1  
Es imperativo comprender que este entorno virtual de Python debe encontrarse activado explícitamente (source \~/frappe-bench/env/bin/activate) durante las fases de desarrollo o la administración interactiva del servidor, dado que la ejecución de scripts fuera de este contexto resultará invariablemente en excepciones por dependencias inexistentes.5

### **Estructura de Directorios Resultante**

El directorio frappe-bench generado posee una topología estandarizada y estricta, cuyo conocimiento es vital para el desarrollador de módulos médicos. Los componentes arquitectónicos se organizan conforme a funciones específicas dentro del ciclo de vida del software.

| Directorio / Archivo | Función Arquitectónica dentro del Framework Frappe |
| :---- | :---- |
| apps/ | Contenedor del código fuente de todas las aplicaciones instaladas. Contiene inicialmente el directorio frappe. Las aplicaciones personalizadas desarrolladas para manufactura médica residirán aquí.1 |
| sites/ | Aloja los inquilinos (tenants) del sistema. Cada subdirectorio interno representa una base de datos independiente. Contiene activos públicos/privados (assets) y la configuración de conexión (site\_config.json).1 |
| config/ | Almacena los archivos de configuración estática para los demonios de Redis, el servidor web Nginx y el gestor de procesos Supervisor.1 |
| env/ | El entorno virtual de Python gestionado por Bench, conteniendo todos los binarios y bibliotecas necesarias.1 |
| logs/ | Directorio de volcado para los registros transaccionales y de depuración provenientes de los trabajadores en segundo plano, del servidor web y de las tareas programadas.1 |
| Procfile | Archivo de manifiesto que orquesta los procesos paralelos durante la fase de desarrollo, iniciando el servidor WSGI, las instancias de Node.js para Socket.io y las colas de Redis.1 |
| apps.txt | Documento de texto plano que mantiene un registro de las aplicaciones instaladas en la instancia del Bench actual.1 |

### **Despliegue de ERPNext y Generación de Inquilinos (Sites)**

Bench permite la coexistencia simultánea de múltiples bases de datos, lo que resulta sumamente útil para mantener entornos de desarrollo, pruebas (staging) y producción en servidores paralelos. Para inicializar un entorno funcional, se requiere la creación de un sitio que actúe como contenedor lógico de la base de datos vinculada. Esto se logra mediante el comando bench new-site \[nombre-del-sitio\].5 Durante la ejecución de este mandato, el sistema interactuará con MariaDB, construirá el esquema relacional base y solicitará la definición de una contraseña criptográfica para el administrador principal del sistema.3  
Habiendo cimentado la plataforma base, se procede a integrar la capa lógica de Planificación de Recursos Empresariales. La aplicación ERPNext se descarga desde su repositorio remoto oficial mediante la instrucción bench get-app erpnext, la cual inserta el código en el directorio apps/. Para hacer que esta lógica empresarial esté disponible y genere sus correspondientes tablas en la base de datos del inquilino, se instala la aplicación en el sitio recién creado utilizando bench \--site \[nombre-del-sitio\] install-app erpnext.8 A partir de este momento, el motor ERP subyacente se encuentra operativo.

## **Metodología de Construcción: Aplicaciones Personalizadas y Módulos Específicos**

La directriz arquitectónica más crítica para adaptar ERPNext a las necesidades de una empresa fabricante de insumos médicos es preservar la integridad absoluta del código fuente principal ("core"). Alterar directamente los archivos de la aplicación erpnext o del framework frappe es una práctica universalmente desaconsejada. Esta manipulación no autorizada (conocida en la industria como "hacking core") interrumpe los canales de actualización, genera conflictos de fusión (merge conflicts) insalvables durante las actualizaciones de seguridad de versiones superiores, y compromete la validación sistémica de la herramienta.10  
La solución determinista proporcionada por el framework es el desarrollo de una Aplicación Personalizada (Custom App) separada, la cual se superpone a ERPNext actuando como una capa de inyección de código, extensión de metadatos y reescritura de comportamiento.10

### **Scaffolding de la Aplicación Médica**

Se inicia la generación de la nueva aplicación ejecutando el comando bench new-app medical\_manufacturing.3 Esta instrucción despliega automáticamente una estructura de scaffolding (andamios) estandarizada en el directorio apps/medical\_manufacturing. Esta jerarquía incluye archivos fundamentales como el manifiesto hooks.py (el epicentro de la sobreescritura de eventos), el archivo de declaración de módulos modules.txt, y subdirectorios designados para recursos estáticos (public/) y plantillas de renderizado (templates/).7  
Una vez generada la estructura física de la aplicación, el comando bench \--site \[nombre-del-sitio\] install-app medical\_manufacturing materializa la aplicación en la base de datos, registrándola como un componente activo del ecosistema.3 Desde este momento, cualquier entidad de datos nueva, esquema de formulario, o rutina de programación que se genere puede ser lógicamente enrutada y empaquetada dentro de este módulo propietario.

### **Arquitectura Orientada a DocTypes**

En el paradigma de Frappe, el diseño de la base de datos relacional, la topología de la interfaz de usuario del formulario (UI), y el controlador de lógica de servidor se abstraen y unifican bajo una entidad denominada "DocType" (Document Type).2 Para el ámbito de la manufactura médica, el sistema requerirá esquemas altamente especializados que no se encuentran en un ERP genérico.  
Para asegurar que las definiciones de estos DocTypes se serialicen y guarden como archivos físicos (JSON para metadatos, Python para controladores de backend, y JavaScript para interactividad del cliente) dentro del repositorio local de la aplicación medical\_manufacturing, es un requisito estricto habilitar el "Developer Mode" en las configuraciones del sitio operativo mediante el comando bench set-config \-g developer\_mode true.14  
El proceso de creación ocurre directamente en la interfaz administrativa ("Desk"). Al acceder al "DocType List" y crear un nuevo registro, el framework solicita la asignación de un módulo.3 Al seleccionar un módulo vinculado a la aplicación personalizada (ej., "Medical Manufacturing"), Frappe automáticamente orquesta la creación de una carpeta con el nombre del DocType en el directorio físico del servidor.7 Esta arquitectura bidireccional permite que los desarrolladores manipulen esquemas visualmente y luego versionen los archivos resultantes empleando sistemas de control de versiones como Git, garantizando entornos replicables.14  
La versatilidad del sistema permite construir entidades para soportar requisitos clínicos avanzados. Entre los DocTypes imperativos a desarrollar para una corporación médica se identifican:

* **Gestores de Especificaciones Clínicas (Clinical Specification Managers):** Un DocType estructurado para capturar y aprobar de forma iterativa requerimientos de ingeniería biomédica, esquemas de diseño y validaciones iniciales requeridas para el marcado CE o la aprobación FDA.15  
* **Registros de Historial de Dispositivos (Device History Records \- DHR):** Una entidad compleja que enlace mediante identificadores dinámicos la materia prima consumida, los tiempos de procesamiento en salas limpias (cleanrooms), los operadores involucrados y los resultados paramétricos de las inspecciones, generando una auditoría ininterrumpida.15  
* **Manejo de Acciones Correctivas y Preventivas (CAPA):** Módulos que orquesten el flujo de no conformidades, enlazando directamente hallazgos de inspecciones de calidad con investigaciones de ingeniería y planes de remediación, un pilar fundamental en cualquier auditoría médica.16

Cuando la necesidad empresarial dicta la alteración de un DocType estándar preexistente del núcleo de ERPNext (tales como la Ficha de Artículo Item o la Orden de Producción Work Order), el desarrollador no altera el archivo JSON original. En su lugar, el framework provee la figura de los "Campos Personalizados" (Custom Fields) y los "Modificadores de Propiedades" (Property Setters).19 Estas entidades actúan como capas virtuales que añaden o modifican campos en tiempo de ejecución. Estos metadatos, almacenados de forma transitoria en la base de datos, deben posteriormente exportarse hacia los archivos físicos de la aplicación médica utilizando el sistema de "Fixtures", asegurando su empaquetamiento.20

## **Lógica de Programación y Modificación Profunda del Backend**

Para dominar completamente la lógica del sistema y ajustar el flujo transaccional a los procesos empresariales médicos exactos, el equipo de ingeniería debe manipular el lado del servidor (Backend). Frappe proporciona interfaces de programación de aplicaciones (API) en Python ricas y un sistema de interceptación de eventos sumamente sofisticado.

### **Implementación de Ganchos de Eventos (Doc\_Events)**

Las alteraciones sistémicas, las validaciones de negocio personalizadas y los desencadenantes de procesos automáticos se instrumentan sin alterar el núcleo empleando directivas de interceptación, coloquialmente conocidas como "Hooks". Estos se definen en el archivo hooks.py de la aplicación personalizada.22  
Un gancho de evento permite a una función personalizada interceptar un documento durante varias fases de su ciclo de vida en el Controlador REST.24 Si el protocolo de la empresa de manufactura médica exige que el Departamento de Cumplimiento Normativo sea notificado automáticamente y apruebe cualquier desviación parametral detectada en un lote de producción, el desarrollador inyecta un "hook" de evento sobre el documento estándar de Inspección de Calidad (Quality Inspection).25

| Fase de Ciclo de Vida (Evento) | Descripción de Ejecución y Casos de Uso Médico |
| :---- | :---- |
| validate | Se ejecuta antes de guardar el documento en la base de datos. Ideal para verificar que un equipo médico posea calibración vigente antes de permitir el registro de su uso operativo.24 |
| before\_insert / after\_insert | Se dispara inmediatamente antes o después de crear el registro primario. Utilizado para generar identificadores criptográficos o asignar números de serie precalculados a lotes médicos. |
| on\_submit | Ejecutado al solidificar un documento transaccional (haciéndolo inmutable). Crucial para desencadenar transferencias de inventario o consumos de activos tras aprobar una fase de producción.25 |
| on\_cancel | Accionado al revertir un documento enviado. Requiere extrema atención para procesos regulatorios donde las cancelaciones deben generar registros de auditoría obligatorios. |

Para implementar este mecanismo, el desarrollador declara en el archivo hooks.py un mapeo jerárquico que indica el DocType afectado, el evento a interceptar y la ruta de importación de la función en Python 24:

Python  
\# Contenido de medical\_manufacturing/hooks.py  
doc\_events \= {  
    "Quality Inspection": {  
        "on\_submit": "medical\_manufacturing.compliance.events.notify\_deviation",  
        "validate": "medical\_manufacturing.compliance.events.validate\_fda\_parameters"  
    }  
}

Durante la ejecución, el servidor interrumpe la secuencia nativa del núcleo, importa el módulo especificado y ejecuta la función personalizada, enviando el objeto del documento instanciado (doc) como argumento primario. Dentro del método Python, el ingeniero puede invocar la base de datos, comparar parámetros de calidad y lanzar una interrupción dura de la transacción si se infringen normas críticas.24 El uso de la función frappe.throw("Mensaje de Error") no solo aborta la transacción relacional en MariaDB induciendo un "rollback" automático, sino que propaga la excepción formateada hacia la capa de presentación (el SPA o Desk), advirtiendo al operario con precisión milimétrica sobre la causa del fallo.24

### **Sobrescritura Integral de Controladores de Clase**

En escenarios de extrema complejidad empresarial, un simple gancho de evento pre o post ejecución resulta insuficiente. Si la mecánica central estipulada por ERPNext para el costeo de lotes, el cálculo de mermas de manufactura o la valoración de inventarios requiere una reestructuración de raíz para acomodarse a normativas médicas de contabilidad, Frappe ofrece un arma de último recurso: la sobrescritura completa del controlador Python subyacente.  
El framework permite que el desarrollador instruya al sistema para que reemplace la clase base de un DocType estándar con una nueva clase propietaria, utilizando el diccionario override\_doctype\_class definido en hooks.py.27  
El flujo de trabajo requiere que el programador cree un nuevo módulo Python dentro de la aplicación personalizada. En este módulo, se declara una nueva clase que hereda lógicamente de la clase estándar de ERPNext original (garantizando que toda la funcionalidad no reescrita siga operando).29 Posteriormente, el programador redefine métodos específicos, inyectando su algoritmo algorítmico exclusivo.

Python  
\# Importación del controlador nativo de ERPNext  
from erpnext.stock.doctype.stock\_entry.stock\_entry import StockEntry

class MedicalStockEntry(StockEntry):  
    def validate\_item\_manufacturing(self):  
        \# Lógica superpuesta: Impedir transferencias si el material no tiene certificación ISO  
        super().validate\_item\_manufacturing()  
        self.verify\_iso\_certification\_protocols()

    def verify\_iso\_certification\_protocols(self):  
        \# Lógica algorítmica específica del cliente  
        pass

Tras construir la clase, el manifiesto es actualizado para redirigir los apuntadores internos del servidor WSGI. La clave en el diccionario debe representar el nombre legible del DocType, mientras que el valor representa el "dotted path" hacia la clase sustituta.27

Python  
\# Contenido en hooks.py  
override\_doctype\_class \= {  
    "Stock Entry": "medical\_manufacturing.overrides.stock\_entry.MedicalStockEntry"  
}

Esta arquitectura de polimorfismo asegura una personalización ilimitada sin bifurcar el código matriz, logrando la coexistencia pacífica entre el ecosistema base (que continuará recibiendo parches de seguridad de los repositorios oficiales) y el comportamiento exclusivo de la entidad manufacturera.29

### **Interfaz de Programación de Aplicaciones (API REST) y Automatización**

Las operaciones modernas en salas de fabricación médica requieren instrumentación interconectada; básculas de precisión, espectrómetros y maquinarias de ensamblaje automatizado requieren emitir resultados de control de calidad directamente a la plataforma. Para este propósito, el framework expone de manera intrínseca rutas de API REST para todos los DocTypes instalados, resolviéndolos bajo patrones estandarizados (e.g., /api/resource/).31  
La autenticación para la orquestación programática a través de API rechaza las sesiones basadas en cookies (inadecuadas para interacciones servidor a servidor) y adopta una metodología de "Token". Un usuario técnico dedicado (Service Account) se genera en el administrador, desde el cual se emiten un API Key y un API Secret.31 Al concatenar estos valores separados por dos puntos (API\_KEY:API\_SECRET), se obtiene un token de acceso que se inyecta en la cabecera HTTP de "Authorization" de todas las peticiones entrantes.31  
Cada solicitud generada mediante estos tokens es registrada de manera exhaustiva bajo la identidad del usuario técnico, satisfaciendo las prerrogativas de registro inalterable (Audit Trail), un requisito absoluto para probar ante las autoridades sanitarias que la maquinaria emitió los resultados sin intervención u obstaculización humana.31 Además, los desarrolladores backend pueden crear "Whitelisted Methods", que son funciones arbitrarias de Python expuestas a través de la red como Endpoints RPC (Remote Procedure Call), decoradas con @frappe.whitelist(), facilitando operaciones atómicas sumamente complejas requeridas por sistemas robóticos de terceros.31

## **Arquitectura de Cumplimiento Normativo Médico (ISO 13485 y FDA 21 CFR Part 11\)**

El sector de la salud y la fabricación biomédica imponen restricciones draconianas sobre los flujos de software. Adoptar ERPNext como el núcleo del sistema productivo permite capitalizar su módulo de Manufactura, pero exige configuraciones precisas, modelado avanzado de datos y programación defensiva para satisfacer las auditorías institucionales y federales.

### **Trazabilidad Estricta, Lotes y Números de Serie**

La norma internacional ISO 13485 para Sistemas de Gestión de Calidad (QMS) en Dispositivos Médicos y el reglamento 21 CFR Part 820 (Quality Management System Regulation \- QMSR) de la FDA de los Estados Unidos conminan obligatoriamente a los fabricantes a implementar sistemas de identificación que garanticen la trazabilidad a lo largo del ciclo de vida integral del producto.15 El software debe poder demostrar, retrospectivamente, los orígenes de cada componente físico.35  
A nivel operativo, ERPNext soporta nativamente funciones de trazabilidad altamente estructuradas mediante "Serial and Batch tracking".35 En la configuración inicial del sistema para la empresa médica, se exige que a nivel del registro maestro "Item" (Artículo), se habiliten forzosamente las casillas de seguimiento por Lote y Número de Serie para absolutamente todos los componentes críticos que formen parte de la lista de materiales (BOM): desde la recepción de Materias Primas Activas (APIs), excipientes y envases esterilizados, hasta el ensamblaje del producto médico culminado.36  
La programación en el backend de la aplicación medical\_manufacturing debe inyectar ganchos de eventos que bloqueen la evasión de estas políticas. Cualquier transacción de inventario ("Stock Entry", "Delivery Note", "Purchase Receipt") debe vincular de manera paramétrica el identificador de lote.15 El historial ramificado de estos lotes proporciona una topografía de datos que posibilita aislamientos inmediatos y simulaciones de recuperación (recalls) a nivel nacional ante fallos de calidad críticos. Adicionalmente, el sistema maneja nativamente las fechas de manufactura y caducidad de lotes, alertando al planificador de producción sobre inventario obsoleto para evitar infracciones sanitarias.36

### **Parametrización de Inspecciones de Calidad**

Las metodologías de inspección basadas en papel o en hojas de cálculo externas generan inconsistencias endémicas en el análisis y presentan riesgos de alteración malintencionada, inaceptables en un modelo de madurez QMS.35  
El sistema ERPNext se dota de un módulo dedicado de Control de Calidad que digitaliza este proceso.18 La estructura organizacional de la empresa médica debe trazar sus directrices operativas documentales en "Plantillas de Inspección de Calidad" (Quality Inspection Templates) para su inserción en tres puntos de fricción sistémica 38:

1. **Recepción y Acopio (Inbound Quality):** Examen cruzado de Certificados de Análisis emitidos por proveedores homologados contra mediciones organolépticas o químicas locales.38  
2. **Manufactura en Curso (WIP \- Work In Progress):** Puntos de muestreo estadístico durante el ensamblaje de componentes electrónicos o inyección de polímeros plásticos.38  
3. **Certificación de Bienes Terminados (Outbound Quality):** Inspección de esterilidad, empaquetado hermético y validación de etiquetado de cumplimiento previo a la inserción en el almacén de distribución y venta al mercado clínico.38

Aunque el núcleo del framework consolida el registro de resultados, un fabricante médico invariablemente requerirá algoritmos estadísticos patentados o cálculos de tolerancia de desviaciones dinámicas. A través de *Client Scripts* interactivos en el frontend (que calculan métricas en tiempo real) y *Server Scripts* defensivos, la aplicación previene la finalización y aprobación de cualquier lote cuyos valores numéricos violen el "AQL" (Acceptable Quality Limit) configurado en el DocType, neutralizando la falibilidad o el error de transcripción de los inspectores en piso.15

### **Firmas Electrónicas y Criptografía de Auditoría (21 CFR Part 11\)**

El corpus legislativo 21 CFR Part 11 de la FDA dicta de forma unívoca los protocolos matemáticos, organizacionales y técnicos mediante los cuales una corporación puede reemplazar registros de tinta y papel por firmas y documentos electrónicos, exigiéndoles garantías absolutas de autenticidad, inmutabilidad y no repudio.39 Frappe / ERPNext, evaluado en su estado base de configuración, no cumple "out-of-the-box" con la exhaustividad estipulada para entornos altamente regulados, debido a la ausencia de bloqueos de firma y certificaciones forzadas previas a la inmutabilidad documental.18 Sin embargo, la plataforma proporciona el marco tecnológico primario (sistemas de auditoría o Audit Trails nativos al activar el flag "Track Changes") para forjar esta certificación mediante desarrollo extensivo.13  
Para erigir una arquitectura plenamente compatible con el estatuto legal, el equipo de ingeniería debe desplegar una solución que contemple:

* **Audit Trails Robustos e Informes Computarizados:** El sistema debe producir historiales generados por computadora de todas las transacciones, capturando cronológicamente el instante exacto de la inserción o alteración. Todo cambio a un parámetro de manufactura debe documentar irreversiblemente quién ejecutó el cambio, la marca de tiempo de red, el valor numérico preexistente y el nuevo vector introducido.42  
* **Manifestación y Enlace de Firma Electrónica:** La legislación es particularmente incisiva al obligar que una firma electrónica adjunta a un registro de calidad ostente visualmente: el nombre real impreso del firmante (no meramente el nombre de usuario), la marca de tiempo sincronizada, y el significado explícito asociado con el acto (ejemplo: "Autoría", "Revisión Crítica", "Aprobación de Lote").40 Además, estas firmas deben anclarse estructuralmente a sus registros para que sea computacionalmente imposible extirparlas o copiarlas para falsificar un registro alterno.40

Para cristalizar esto en el framework, los ingenieros programan una interrupción interactiva. Cuando un Supervisor de Planta presiona el botón "Enviar" (Submit) en un DocType crítico, un "Client Script" bloquea la propagación estándar y renderiza un cuadro de diálogo modal (Dialog Component). Este modal requiere que el operario escriba nuevamente su contraseña corporativa (o utilice autenticación biométrica conectada por APIs) indicando la intención formal ("Yo apruebo este lote y asumo responsabilidad").40  
Tras la emisión de los datos desde el cliente, un método "Whitelisted" en Python procesa la cadena de texto de la contraseña, comparándola matemáticamente contra los "hashes" encriptados (como PBKDF2) guardados de forma segura en la tabla profunda y aislada de base de datos denominada \_\_Auth (passlibctx.verify).44 Únicamente tras lograr el descifrado exitoso que certifica la presencia e intención humana, el sistema finaliza la operación insertando un registro en una tabla inmutable paralela a modo de certificado legal digital.44

## **Modificación de Identidad Visual, Interfaz del Escritorio y Estrategia Whitelabel**

La consolidación de un entorno de software empresarial no solo reside en su mecánica operacional, sino en su percepción de autoridad. Sustituir los logotipos genéricos del marco subyacente y alinear los lenguajes visuales con el libro de marca corporativa (brandbook) de la empresa médica eleva la confianza del usuario final y facilita su asimilación en el ecosistema organizacional.

### **Herramientas de Whitelabeling y Metadatos Visionales**

El procedimiento primario para enmascarar la procedencia técnica del ERP consiste en modificar sus activos visuales estáticos. Típicamente, esto implica el reemplazo de logotipos en las barras de navegación principales, iconos de pestañas de navegador (favicons), pantallas de carga o "splash screens", y la supresión meticulosa de referencias de texto a la marca y creadores de ERPNext u ostentaciones de "Powered by".46  
Dentro de la comunidad Frappe, el uso de aplicaciones accesorias de código abierto como erpnext\_whitelabel automatiza este ocultamiento sin obligar a los programadores a lidiar con el núcleo.46 A través de un panel de configuración estructurado en "Desk", los administradores pueden cargar vectores SVG propietarios, alterar los colores de contraste de la barra de navegación y deshabilitar elementos de soporte no deseados.

| Parámetro de Whitelabeling | Descripción y Modificación Visual |
| :---- | :---- |
| **Logotipos y Favicon** | Sustitución integral del isotipo y logotipo institucional en todos los cabezales del sistema y ventanas de inicio.46 |
| **Páginas de Bienvenida (Onboarding)** | Remoción de los tours interactivos genéricos, videos explicativos y enlaces a documentación oficial del framework que rompen la inmersión del entorno propietario.46 |
| **Ayuda y Menús Desplegables** | Supresión del menú nativo de soporte técnico e interceptación de los cuadros de diálogo de notificaciones de actualizaciones ("New Update Popup") que no competen a los usuarios corporativos.46 |

### **Inyección de Estilos en Cascada (CSS) y Alteración de Comportamiento Global**

A menudo, las empresas de manufactura médica albergan requisitos de accesibilidad visual y esquemas de contraste dictados por regulaciones de ergonomía en plantas industriales, que sobrepasan las modestas capacidades paramétricas de la interfaz base. Frappe provee una solución arquitectónicamente elegante permitiendo la inyección masiva de hojas de estilo (CSS) o rutinas lógicas de JavaScript directamente a nivel del entorno global del administrador de tareas (el "Desk").  
Este mecanismo opera desde el archivo manifiesto hooks.py. El equipo de diseño de interfaces crea un archivo de estilos consolidado que reside en el árbol jerárquico público de la aplicación, por ejemplo, medical\_manufacturing/public/css/medical\_desk.css.49 Tras construir el bloque lógico visual, se inserta una directiva en los ganchos que exige al servidor su renderizado:

Python  
\# Contenido en hooks.py  
app\_include\_css \= "/assets/medical\_manufacturing/css/medical\_desk.css"  
app\_include\_js \= "/assets/medical\_manufacturing/js/medical\_behavior.js"

El proceso culmina con el administrador ejecutando el comando de construcción bench build \--app medical\_manufacturing para que el empaquetador acople este fragmento, minificándolo en la entrega estática.51 Al momento en que un operador inicie su navegador web, la hoja de estilo alterada se anexará al final de los archivos CSS de la interfaz subyacente. Al residir al final del archivo, las reglas y definiciones impuestas por el diseñador de la aplicación médica tomarán precedencia por efecto de especificidad CSS, permitiendo redondear esquinas de botones, redimensionar la tipografía, oscurecer paneles y ensanchar campos para manipulación táctil en terminales de sala limpia, logrando una reescritura total del "look and feel" sin modificar el código original.22  
El marco conceptual también facilita el rediseño y la alteración semántica de las páginas principales del entorno "Workspace" (el panel del escritorio donde los usuarios localizan sus módulos y flujos de trabajo diarios), permitiendo su creación masiva desde los registros administrativos y asignando jerarquías y visibilidad conforme a perfiles departamentales.53

### **Interceptación de Portales y Reescritura del Acceso Principal (Login)**

La primera barrera visual y perceptiva de todo sistema cerrado es su pantalla de autenticación y acceso al sistema (Login Page). Por defecto, Frappe implementa una página aséptica que interactúa con su motor de "Portales" (el sistema de páginas web orientadas al cliente que funciona por fuera del escritorio administrativo).56 Transformar esta pantalla en un panel de control con opacidades translúcidas dinámicas, imágenes rotativas institucionales de laboratorios o notificaciones legales biomédicas en texto plano requiere una suplantación directa de las plantillas de Jinja.56  
La estructura de enrutamiento web de Frappe concede inherentemente una prioridad absoluta de renderizado a las aplicaciones personalizadas. Cuando el servidor WSGI busca resolver la solicitud para la ruta web /login, examinará el sistema de archivos del framework. Si en la aplicación médica se aloja un archivo login.html en el subdirectorio de rutas web (ej., medical\_manufacturing/www/login.html), Frappe abortará el renderizado de su página nativa e instruirá la carga total de este nuevo documento.57  
Este nuevo archivo Jinja puede heredar de bloques maestros, invocar archivos SCSS dedicados que apliquen sofisticados filtros visuales (backdrop-filter: blur(10px)), o rediseñar desde cero el esqueleto DOM HTML, integrando políticas de advertencia legal corporativas sobre el manejo de historiales médicos antes del inicio de sesión.56 Como medida aún más agresiva y definitiva, las reglas de enrutamiento web (website\_route\_rules en el archivo hooks.py) pueden invocar la interceptación estricta, redireccionando incondicionalmente cualquier tráfico que toque puntos muertos del entorno viejo hacia portales totalmente propietarios, deshabilitando enteramente las interfaces tradicionales que pongan en peligro el monopolio de acceso de la nueva arquitectura.52

## **Construcción de un Frontend Independiente Avanzado (SPA con Vue 3 y Frappe UI)**

En escenarios donde el despliegue del sistema demanda una experiencia interactiva sin precedente, interfaces ultra-reactivas e instantáneas, y un rediseño tan profundo y asíncrono que el modelo tradicional de escritorio (Desk) con recargas de página se vuelve restrictivo e insostenible, la ingeniería contemporánea exige el desarrollo de una Aplicación de Página Única (Single Page Application \- SPA). Para este acometido crítico, Frappe proporciona soporte de primera clase integrando herramientas líderes en la industria como Vue 3 y el framework de estilización utilitaria Tailwind CSS, canalizados a través de su biblioteca y marco oficial "Frappe UI".60  
Frappe UI no es meramente un compendio de componentes visuales (tales como botones accesibles, listas paginadas, paneles deslizantes y cuadros modales derivados de bibliotecas "headless"). Su valor primordial radica en la inclusión de rutinas asincrónicas y abstracciones encapsuladas para interactuar directamente y de manera limpia con las API RESTful del backend de ERPNext. Maneja nativamente el ciclo de peticiones asíncronas, el registro de cachés mutables, el control del estado y las advertencias de carga sin necesidad de engorrosas escrituras de librerías HTTP secundarias como Axios o Fetch.64

### **Orquestación de Entornos Vue dentro de Aplicaciones Frappe**

El cimiento del desarrollo de frontend independiente requiere integrar las cadenas de compilación modernas dentro de la rígida arquitectura de archivos del Bench. La inicialización del entorno Vue se orquesta habitualmente dentro de un subdirectorio designado (típicamente llamado frontend/) emplazado en la raíz de la aplicación personalizada (apps/medical\_manufacturing/frontend).66  
Las comunidades de desarrollo proveen repositorios de andamios estandarizados como frappe-ui-starter y utilidades de automatización de interfaces por línea de comandos (CLI) como Doppio, las cuales en cuestión de segundos ensamblan configuraciones sumamente densas involucrando al empaquetador ultrarrápido Vite, el gestor de estados y el sistema de ruteo de componentes (Vue Router).62  
Durante el ciclo iterativo y las fases de desarrollo y depuración local, el desarrollador despliega un servidor dev transitorio de Vite (típicamente accesible bajo el puerto :8080). Este servidor se configura magistralmente para actuar como un proxy inverso (Reverse Proxy) ciego; renderiza los componentes interactivos de Vue en pantalla, pero desvía silenciosa y transparentemente todas las peticiones de red cuyo destino contenga el patrón /api/ hacia el servidor backend en desarrollo de Frappe que aguarda en el puerto contiguo :8000. Para sortear los agresivos bloqueos y errores de validación de orígenes cruzados producidos por tokens de seguridad ausentes en entornos locales (CSRF), el administrador del sistema deshabilita provisionalmente la directriz de seguridad emitiendo el comando en consola: bench \--site \[nombre-del-sitio\] set-config ignore\_csrf 1\.66

### **Ciclo de Abstracción de Datos y Consumo de API (Resources)**

El pilar tecnológico que confiere preeminencia a Frappe UI es el concepto arquitectónico de "Resources" (Recursos), materializado a través del método inyectable createResource.64 Un Recurso conforma un contenedor reactivo polimórfico que gestiona íntegramente los estados asincrónicos de la base de datos subyacente.  
En un caso de estudio real, para programar una pantalla interactiva táctil emplazada en la pared de una sala limpia de ensamblaje (Cleanroom) que proyecte la lista de todos los lotes de catéteres pendientes de un análisis de calidad crítico sin latencia ni retardo de red, un programador de frontend utilizaría la siguiente lógica asincrónica dentro de la etiqueta dinámica de scripts de su componente de Vue:

HTML  
\<script setup\>  
import { createResource } from 'frappe-ui'

// Instancia reactiva que extrae asincrónicamente lotes médicos pendientes  
let pendingMedicalInspections \= createResource({  
    type: 'list',  
    doctype: 'Quality Inspection',  
    fields: \['name', 'item\_code', 'batch\_no', 'status', 'inspector\_assigned'\],  
    filters: { status: 'Pending Approval' },  
    auto: true,  
})  
\</script\>

Esta metodología confiere ventajas incalculables para la integridad médica. La abstracción no solo solicita la lista filtrada de inspecciones; también acata en estricta coherencia todo el intrincado laberinto de roles, niveles de acceso departamentales, permisos de registros condicionales y candados corporativos configurados previsoramente en el panel de administrador del backend de ERPNext.64 De este modo, la empresa obtiene un SPA frontend vanguardista y estéticamente fluido con un motor de backend que defiende activamente el cumplimiento legal de las transacciones.70

## **Exportación de Arquitectura, Ciclo de Vida Continuo y Despliegue en Producción**

El ciclo de desarrollo de software corporativo moderno enuncia que un producto no existe operativamente hasta que el conducto transitorio que permite el transporte ordenado e infalible desde entornos aislados de experimentación ("Sandbox" o Desarrollo), pasando por sistemas de validación de los usuarios ("Staging"), hasta los monolitos acorazados alojados en granjas de servidores en la nube pública ("Producción"), se consolide a la perfección de forma automatizable. En el modelo híbrido de metadatos de Frappe, esto impone superar el reto de trasladar datos que dictaminan el diseño de formularios en una base de datos relacional hacia el control de versiones local de texto plano.

### **Instrumentación del Sistema de Fixtures (Accesorios de Base de Datos)**

Por mandato intrínseco de Frappe, las personalizaciones drásticas como las secuencias algorítmicas de Python, el trazado DOM en plantillas Jinja HTML, y los ganchos dictados en hooks.py residen permanentemente en archivos físicos de texto en el disco y fluyen orgánicamente hacia los repositorios remotos Git. En disonancia frontal, elementos como los esquemas de campos inyectados en documentos primigenios de ERPNext ("Custom Fields") o los comportamientos asimétricos adosados a los objetos transaccionales ("Property Setters", "Client Scripts" alojados en base de datos, "Print Formats") habitan exclusivamente en las tablas de la base de datos MariaDB.19  
Para encapsular todos estos cambios operacionales dentro del paquete descargable de la aplicación de manufactura, Frappe emplea una metodología denominada "Fixtures" (Accesorios estructurales). El administrador arquitectónico estipula explícitamente en el archivo de manifiesto hooks.py un arreglo lineal que enumera qué tipos de objetos transaccionales ostentan metadatos vitales para el funcionamiento del código.20

Python  
\# Contenido instruccional del sistema de fixtures en hooks.py  
fixtures \=

Posterior a esta manifestación, la ejecución en la terminal de la instrucción bench \--site \[nombre-del-sitio\] export-fixtures orquesta una lectura masiva en los diccionarios relacionales del motor de bases de datos. Los registros solicitados se transmutan a objetos textuales, siendo comprimidos como estructuras coleccionables en diccionarios JSON dentro del subdirectorio /fixtures/ de la aplicación.21

### **Orquestación Funcional e Integración de Servidores en Producción**

Las configuraciones permisivas orientadas al rastreo de errores habilitadas en los servidores intrínsecos de desarrollo como el rudimentario servidor de puerto 8000 derivado de Werkzeug resultan inadecuadas por su carencia de tolerancia al fallo, deficiente concurrencia, estasis en la escalabilidad paralela y vulnerabilidades bajo arquitecturas asimétricas criptográficas (SSL).1  
La consolidación y blindaje de la infraestructura productiva impone que el ecosistema se fortifique y automatice apoyándose en enrutadores eficientes de la talla del servidor web de alto rendimiento Nginx y el riguroso gestor unificador de demonios en segundo plano, Supervisor.  
La consola Bench asiste al arquitecto de sistemas en este tedioso ejercicio de acoplamiento infraestructural, automatizando rutinas y enlaces simbólicos subyacentes con una instrucción sintética de superusuario: sudo bench setup production \[nombre-usuario-del-sistema\].74 El escrutinio de este proceso revela una secuencia atómica de operaciones lógicas vitales:

1. **Ensamblaje del Gateway (Proxy Inverso):** Ejecución algorítmica de la configuración bench setup nginx encargada de analizar la matriz de sitios residentes y de fabricar un bloque con directivas restrictivas (nginx.conf) que mapean dominios absolutos contra puertos locales aislados. Un enlace simbólico (ln \-s) se incrusta en los dominios del sistema operativo (e.g., /etc/nginx/conf.d/), delegando en Nginx el servicio irrestricto y veloz de archivos estáticos HTML/CSS y desviando transacciones REST complejas al núcleo WSGI Python.74  
2. **Gestión y Custodia de Procesos Transaccionales (Supervisor):** Operación de anclaje bench setup supervisor la cual emite manifiestos lógicos dirigidos al centinela. Este proceso genera configuraciones exhaustivas que ordenan el agrupamiento celular de múltiples trabajadores virtuales (Workers). A cada Worker se le asignan colas transaccionales exclusivas (corta, extensa, de emergencia) a través de clústeres aislados en el servidor caché Redis. Además asume la supervisión estricta de las sesiones asincrónicas en tiempo real (Socket.io). De surgir caídas transitorias de memoria, reinicia los elementos sin afectar a los pacientes del ERP.74

Cuando la infraestructura abarca, como se diseñó, módulos externos frontend interactivos basados en el entorno Vue, el acto productivo demanda la compilación agnóstica de dichos elementos para erradicar procesos intermedios Node en caliente. El administrador se adentra en las raíces de la aplicación cliente (e.g., cd apps/medical\_manufacturing/frontend) y demanda al acoplador global la instrucción yarn build. Tras cruzar intrincados árboles analíticos de dependencias locales, Vite consolida un paquete hermético y ultraligero de minificados JavaScript que inunda y habita pasivamente el espacio servible del portal en rutas estáticas predefinidas, evadiendo completamente procesadores intermedios propensos a fallos y garantizando el acceso robusto al portal médico para los proveedores y especialistas ajenos a las fronteras orgánicas de la corporación.68  
La inmensidad operativa generada al acoplar el vasto potencial transaccional de Frappe/ERPNext con el rigor forense electrónico mandatario en regulaciones institucionales biomédicas confiere a la empresa creadora una arquitectura corporativa superlativa. Interviniendo con precisión paramétrica en los puntos de validación del software (Hooks), erigiendo y entrelazando lógicas de datos nativas con el framework Vue UI, rediseñando el panorama visual y empaquetando cada rastro en un ciclo estandarizado y blindado de producción y migraciones atómicas locales, las fábricas de insumos sanitarios transicionan a la vanguardia indiscutible de eficiencia operacional garantizada bajo regulaciones inviolables de la gestión de la salud global.

#### **Obras citadas**

1. Install and Setup Bench \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/tutorial/install-and-setup-bench](https://docs.frappe.io/framework/user/en/tutorial/install-and-setup-bench)  
2. Directory structure \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/basics/directory-structure](https://docs.frappe.io/framework/user/en/basics/directory-structure)  
3. Create App, Site & Doctype \- UMS Docs, fecha de acceso: junio 10, 2026, [https://docs.ums.edu.my/books/iics-technical/page/create-app-site-doctype](https://docs.ums.edu.my/books/iics-technical/page/create-app-site-doctype)  
4. \[Guide\] How to install ERPNext v16 on Linux Ubuntu 24.04 (step-by-step instructions), fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/guide-how-to-install-erpnext-v16-on-linux-ubuntu-24-04-step-by-step-instructions/159255](https://discuss.frappe.io/t/guide-how-to-install-erpnext-v16-on-linux-ubuntu-24-04-step-by-step-instructions/159255)  
5. Manual Installation of Frappe & ERPNext on Ubuntu: A Complete Guide | by rashid pbi, fecha de acceso: junio 10, 2026, [https://medium.com/@rashidpbi111/manual-installation-of-frappe-erpnext-on-ubuntu-a-complete-guide-0223565730c9](https://medium.com/@rashidpbi111/manual-installation-of-frappe-erpnext-on-ubuntu-a-complete-guide-0223565730c9)  
6. How does the Frappe Framework work? | Gavin D'souza, fecha de acceso: junio 10, 2026, [https://gavv.in/blog/how-does-frappe-work/](https://gavv.in/blog/how-does-frappe-work/)  
7. Directory structure \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/basics/apps](https://docs.frappe.io/framework/user/en/basics/apps)  
8. GitHub \- frappe/bench: CLI to manage Multi-tenant deployments for Frappe apps, fecha de acceso: junio 10, 2026, [https://github.com/frappe/bench](https://github.com/frappe/bench)  
9. Production Setup \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/production-setup](https://docs.frappe.io/framework/user/en/production-setup)  
10. New doctype in existing module or in custom app? \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/new-doctype-in-existing-module-or-in-custom-app/52410](https://discuss.frappe.io/t/new-doctype-in-existing-module-or-in-custom-app/52410)  
11. ERPNext Whitelabeling \- Offtopic \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/erpnext-whitelabeling/29420](https://discuss.frappe.io/t/erpnext-whitelabeling/29420)  
12. Directory structure || Frappe bench || Application \- YouTube, fecha de acceso: junio 10, 2026, [https://www.youtube.com/watch?v=1BAVfmJPkA8](https://www.youtube.com/watch?v=1BAVfmJPkA8)  
13. Exporting Customizations to your App, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/guides/app-development/exporting-customizations](https://docs.frappe.io/framework/user/en/guides/app-development/exporting-customizations)  
14. Create a DocType \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/tutorial/create-a-doctype](https://docs.frappe.io/framework/user/en/tutorial/create-a-doctype)  
15. Medical Devices and ERPNext: Industry Fit and Insights \- ClefinCode, fecha de acceso: junio 10, 2026, [https://clefincode.com/blog/global-digital-vibes/en/medical-devices-and-erpnext-industry-fit-and-insights](https://clefincode.com/blog/global-digital-vibes/en/medical-devices-and-erpnext-industry-fit-and-insights)  
16. ISO 13485 Medical Device QMS \- 77 Docs Kit Template by RegFast | Notion Marketplace, fecha de acceso: junio 10, 2026, [https://www.notion.com/en-gb/templates/iso-13485-medical-device-qms-77-docs-kit](https://www.notion.com/en-gb/templates/iso-13485-medical-device-qms-77-docs-kit)  
17. Quality Management System Regulation – Frequently Asked Questions \- FDA, fecha de acceso: junio 10, 2026, [https://www.fda.gov/medical-devices/quality-management-system-regulation-qmsr/quality-management-system-regulation-frequently-asked-questions](https://www.fda.gov/medical-devices/quality-management-system-regulation-qmsr/quality-management-system-regulation-frequently-asked-questions)  
18. QMS for a Medical Device Company \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/qms-for-a-medical-device-company/148023](https://discuss.frappe.io/t/qms-for-a-medical-device-company/148023)  
19. Customizing DocTypes \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/basics/doctypes/customize](https://docs.frappe.io/framework/user/en/basics/doctypes/customize)  
20. Custom App: Understanding Fixtures? \- ERPNext \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/custom-app-understanding-fixtures/115794](https://discuss.frappe.io/t/custom-app-understanding-fixtures/115794)  
21. Export Customizations vs Fixtures \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/export-customizations-vs-fixtures/31051](https://discuss.frappe.io/t/export-customizations-vs-fixtures/31051)  
22. Hooks \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/python-api/hooks](https://docs.frappe.io/framework/user/en/python-api/hooks)  
23. 23\. Frappe Hooks: tap into functionality and events \- ERPNext \- YouTube, fecha de acceso: junio 10, 2026, [https://www.youtube.com/watch?v=GGdWRe-aoxA](https://www.youtube.com/watch?v=GGdWRe-aoxA)  
24. How Do Doc Hooks Work? \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/how-do-doc-hooks-work/140744](https://discuss.frappe.io/t/how-do-doc-hooks-work/140744)  
25. Need Help on Document Event Hooks for Standard DocTypes \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/need-help-on-document-event-hooks-for-standard-doctypes/98010](https://discuss.frappe.io/t/need-help-on-document-event-hooks-for-standard-doctypes/98010)  
26. Handling Exceptions in Frappe: Tips and Tricks | by Alaa Alsalehi | Medium, fecha de acceso: junio 10, 2026, [https://alaa-alsalehi.medium.com/handling-exceptions-in-frappe-tips-and-tricks-58ac713a1c0b](https://alaa-alsalehi.medium.com/handling-exceptions-in-frappe-tips-and-tricks-58ac713a1c0b)  
27. Overriding Doctype Class hook \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/overriding-doctype-class-hook/95120](https://discuss.frappe.io/t/overriding-doctype-class-hook/95120)  
28. Override\_doctype\_class hook not working \- ERPNext \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/override-doctype-class-hook-not-working/105436](https://discuss.frappe.io/t/override-doctype-class-hook-not-working/105436)  
29. Overriding ERPNext Doctype Logic | by Jurin Liyun \- Medium, fecha de acceso: junio 10, 2026, [https://jurin.medium.com/overriding-erpnext-doctype-logic-c4bbac0619a7](https://jurin.medium.com/overriding-erpnext-doctype-logic-c4bbac0619a7)  
30. How can override a class method in controller ERPNext 14 \- Stack Overflow, fecha de acceso: junio 10, 2026, [https://stackoverflow.com/questions/76906122/how-can-override-a-class-method-in-controller-erpnext-14](https://stackoverflow.com/questions/76906122/how-can-override-a-class-method-in-controller-erpnext-14)  
31. REST API \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/api/rest](https://docs.frappe.io/framework/user/en/api/rest)  
32. Authenticating python api \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/authenticating-python-api/50806](https://discuss.frappe.io/t/authenticating-python-api/50806)  
33. How to Authenticate and Login to ERPNext or Frappe With an API \- YouTube, fecha de acceso: junio 10, 2026, [https://www.youtube.com/watch?v=OTaq\_L2BZFA](https://www.youtube.com/watch?v=OTaq_L2BZFA)  
34. FDA's Quality Management System Regulation for Medical Devices \- Exponent, fecha de acceso: junio 10, 2026, [https://www.exponent.com/article/fdas-quality-management-system-regulation-medical-devices](https://www.exponent.com/article/fdas-quality-management-system-regulation-medical-devices)  
35. Improving Quality Control & End-to-End Traceability in Manufacturing with ERPNext, fecha de acceso: junio 10, 2026, [https://www.ksolves.com/case-studies/erpnext/manufacturing-quality-traceability](https://www.ksolves.com/case-studies/erpnext/manufacturing-quality-traceability)  
36. Serial and Batch \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/erpnext/serial-and-batch](https://docs.frappe.io/erpnext/serial-and-batch)  
37. Mastering Serial and Batch Numbers in ERPNext: A Complete Guide to Inventory Tracking, fecha de acceso: junio 10, 2026, [https://codewithkarani.com/2025/03/18/mastering-serial-and-batch-numbers-in-erpnext-a-complete-guide-to-inventory-tracking/](https://codewithkarani.com/2025/03/18/mastering-serial-and-batch-numbers-in-erpnext-a-complete-guide-to-inventory-tracking/)  
38. How to Apply QA & QC in ERPNext | Pharma Industry Quality Management \- YouTube, fecha de acceso: junio 10, 2026, [https://www.youtube.com/watch?v=0W11wow88wI](https://www.youtube.com/watch?v=0W11wow88wI)  
39. CFR21 Part 11 / GAMP5 normatives \- ERPNext \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/cfr21-part-11-gamp5-normatives/34458](https://discuss.frappe.io/t/cfr21-part-11-gamp5-normatives/34458)  
40. 21 CFR Part 11 \-- Electronic Records; Electronic Signatures \- eCFR, fecha de acceso: junio 10, 2026, [https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-11](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-11)  
41. Guidance on Use of Electronic Signatures in Research and Title 21 CFR Part 11 Compliance \- Penn IRB \- University of Pennsylvania, fecha de acceso: junio 10, 2026, [https://irb.upenn.edu/wp-content/uploads/2023/02/Guidance-on-Use-of-Electronic-Signatures-.pdf](https://irb.upenn.edu/wp-content/uploads/2023/02/Guidance-on-Use-of-Electronic-Signatures-.pdf)  
42. 21 CFR Part 11 Audit Trail Requirements | Remington-Davis, fecha de acceso: junio 10, 2026, [https://www.remdavis.com/news/21-cfr-part-11-audit-trail-requirements](https://www.remdavis.com/news/21-cfr-part-11-audit-trail-requirements)  
43. QUESTIONS TO ASK ABOUT THE APPLICATION OF 21 CFR PART 11 IN YOUR OPERATIONS, fecha de acceso: junio 10, 2026, [https://www.golighthouse.com/en/wp-content/uploads/2022/10/Questions\_to\_ask\_about\_the\_application\_of\_21\_CFR\_Part\_11\_DIGITAL.pdf](https://www.golighthouse.com/en/wp-content/uploads/2022/10/Questions_to_ask_about_the_application_of_21_CFR_Part_11_DIGITAL.pdf)  
44. Verify Password of Selected User | new password function on mariadb? \- Frappe Framework, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/verify-password-of-selected-user-new-password-function-on-mariadb/50307](https://discuss.frappe.io/t/verify-password-of-selected-user-new-password-function-on-mariadb/50307)  
45. frappe/frappe/utils/password.py at develop \- GitHub, fecha de acceso: junio 10, 2026, [https://github.com/frappe/frappe/blob/develop/frappe/utils/password.py](https://github.com/frappe/frappe/blob/develop/frappe/utils/password.py)  
46. Whitelabel | Frappe Cloud Marketplace, fecha de acceso: junio 10, 2026, [https://cloud.frappe.io/marketplace/apps/whitelabel](https://cloud.frappe.io/marketplace/apps/whitelabel)  
47. bhavesh95863/whitelabel: Whitelabel ERPNext \- GitHub, fecha de acceso: junio 10, 2026, [https://github.com/bhavesh95863/whitelabel](https://github.com/bhavesh95863/whitelabel)  
48. ERPNext Whitelabel: Build Your Own Branded ERP SaaS Solution \- Infintrix Technologies, fecha de acceso: junio 10, 2026, [https://infintrixtech.com/blog/erpnext-whitelabel-branded-erp-saas](https://infintrixtech.com/blog/erpnext-whitelabel-branded-erp-saas)  
49. Styling Quick Menu \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/styling-quick-menu/138534](https://discuss.frappe.io/t/styling-quick-menu/138534)  
50. Custom Css-override core apps css in my custom app \- ERPNext \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/custom-css-override-core-apps-css-in-my-custom-app/105257](https://discuss.frappe.io/t/custom-css-override-core-apps-css-in-my-custom-app/105257)  
51. Override erpnext CSS using Custom App \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/override-erpnext-css-using-custom-app/108191](https://discuss.frappe.io/t/override-erpnext-css-using-custom-app/108191)  
52. hooks.py \- frappe/erpnext\_com \- GitHub, fecha de acceso: junio 10, 2026, [https://github.com/frappe/erpnext\_com/blob/master/erpnext\_com/hooks.py](https://github.com/frappe/erpnext_com/blob/master/erpnext_com/hooks.py)  
53. Customization \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/desk/workspace/customization](https://docs.frappe.io/framework/user/en/desk/workspace/customization)  
54. Adding Custom Workspaces in Your Frappe App \- Yokesh K.S, fecha de acceso: junio 10, 2026, [https://www.yokesh.in/blog/adding-custom-workspaces-in-your-frappe-app](https://www.yokesh.in/blog/adding-custom-workspaces-in-your-frappe-app)  
55. How to Customize Workspace Look and Feel \- ERPNext \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/how-to-customize-workspace-look-and-feel/119911](https://discuss.frappe.io/t/how-to-customize-workspace-look-and-feel/119911)  
56. Editing the Login Page \- ERPNext \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/editing-the-login-page/124243](https://discuss.frappe.io/t/editing-the-login-page/124243)  
57. Frappe Login/Signup Override \- Details \- GitHub Gist, fecha de acceso: junio 10, 2026, [https://gist.github.com/esafwan/5b2fac345a5f7f37c22b17c33c772228](https://gist.github.com/esafwan/5b2fac345a5f7f37c22b17c33c772228)  
58. Portal Pages \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/portal-pages](https://docs.frappe.io/framework/user/en/portal-pages)  
59. How to Replace Default Frappe Login Page with Custom React Login and Disable Original Login \- App Development, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/how-to-replace-default-frappe-login-page-with-custom-react-login-and-disable-original-login/160802](https://discuss.frappe.io/t/how-to-replace-default-frappe-login-page-with-custom-react-login-and-disable-original-login/160802)  
60. 66\. Connect VUEJS to Frappe Portal ERPNExt \- YouTube, fecha de acceso: junio 10, 2026, [https://www.youtube.com/watch?v=fdkl9JJ9ZYA](https://www.youtube.com/watch?v=fdkl9JJ9ZYA)  
61. Creating a new page in ERPNext \- Credence Analytics, fecha de acceso: junio 10, 2026, [https://erp.credenceanalytics.com/erp-development/create-new-page](https://erp.credenceanalytics.com/erp-development/create-new-page)  
62. Create a Guide on Custom Frontend Dev \- ERPNext \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/create-a-guide-on-custom-frontend-dev/94396](https://discuss.frappe.io/t/create-a-guide-on-custom-frontend-dev/94396)  
63. Integrate frappe with vuejs, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/integrate-frappe-with-vuejs/131725](https://discuss.frappe.io/t/integrate-frappe-with-vuejs/131725)  
64. What is Frappe UI?, fecha de acceso: junio 10, 2026, [https://ui.frappe.io/docs/introduction](https://ui.frappe.io/docs/introduction)  
65. GitHub \- NagariaHussain/doppio\_frappeui\_starter: A Vite \+ Vue 3 \+ TailwindCSS \+ Frappe UI starter template for building frontends for Frappe Apps, fecha de acceso: junio 10, 2026, [https://github.com/NagariaHussain/doppio\_frappeui\_starter](https://github.com/NagariaHussain/doppio_frappeui_starter)  
66. Getting Started \- Frappe UI, fecha de acceso: junio 10, 2026, [https://ui.frappe.io/docs/getting-started](https://ui.frappe.io/docs/getting-started)  
67. Using Doppio – Nextra \- Frappe React SDK, fecha de acceso: junio 10, 2026, [https://frappe-react.vercel.app/setup/doppio](https://frappe-react.vercel.app/setup/doppio)  
68. How Can i connect vue with frappe, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/how-can-i-connect-vue-with-frappe/99339](https://discuss.frappe.io/t/how-can-i-connect-vue-with-frappe/99339)  
69. Frappe Frontend Development | Claude Code Skills, fecha de acceso: junio 10, 2026, [https://claudemarketplaces.com/skills/lubusin/agent-skills/frappe-frontend-development](https://claudemarketplaces.com/skills/lubusin/agent-skills/frappe-frontend-development)  
70. VueJS, TailwindCSS & FrappeUI Training \- Day 3 \- YouTube, fecha de acceso: junio 10, 2026, [https://www.youtube.com/watch?v=Ik-Y6zN3Bkw](https://www.youtube.com/watch?v=Ik-Y6zN3Bkw)  
71. How to customize frontend Vue app, i..e, hrms employee self service, helpdesk, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/how-to-customize-frontend-vue-app-i-e-hrms-employee-self-service-helpdesk/121181](https://discuss.frappe.io/t/how-to-customize-frontend-vue-app-i-e-hrms-employee-self-service-helpdesk/121181)  
72. How to Export Custom created solution to import on another system \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/how-to-export-custom-created-solution-to-import-on-another-system/108079](https://discuss.frappe.io/t/how-to-export-custom-created-solution-to-import-on-another-system/108079)  
73. How to export default data from any doc type to custom app in frappe? | by Prasant Pant, fecha de acceso: junio 10, 2026, [https://medium.com/@prasantpant/how-to-export-default-data-from-any-doc-type-to-custom-app-in-frappe-280e88420b98](https://medium.com/@prasantpant/how-to-export-default-data-from-any-doc-type-to-custom-app-in-frappe-280e88420b98)  
74. Setup Production \- Documentation for Frappe Apps, fecha de acceso: junio 10, 2026, [https://docs.frappe.io/framework/user/en/bench/guides/setup-production](https://docs.frappe.io/framework/user/en/bench/guides/setup-production)  
75. ERPNext For Production Via Linux OS Step By Step ( Frappe ) \- DevOps.dev, fecha de acceso: junio 10, 2026, [https://blog.devops.dev/erpnext-for-production-via-linux-os-step-by-step-frappe-fa36d0ed061e](https://blog.devops.dev/erpnext-for-production-via-linux-os-step-by-step-frappe-fa36d0ed061e)  
76. How to Manage Nginx Service for Frappe and ERPNext \- Finbyz Tech, fecha de acceso: junio 10, 2026, [https://finbyz.tech/erpnext/wiki/nginx-service](https://finbyz.tech/erpnext/wiki/nginx-service)  
77. Complete DevOps Guide for Frappe Framework and ERPNext v15 : r/django \- Reddit, fecha de acceso: junio 10, 2026, [https://www.reddit.com/r/django/comments/1i9rs3q/complete\_devops\_guide\_for\_frappe\_framework\_and/](https://www.reddit.com/r/django/comments/1i9rs3q/complete_devops_guide_for_frappe_framework_and/)  
78. Tutorial for Nginx and Production configuration steps by step \- Frappe Forum, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/tutorial-for-nginx-and-production-configuration-steps-by-step/129232](https://discuss.frappe.io/t/tutorial-for-nginx-and-production-configuration-steps-by-step/129232)  
79. Deploying Frappe UI Frontend on Self-Hosted Server \- App Development, fecha de acceso: junio 10, 2026, [https://discuss.frappe.io/t/deploying-frappe-ui-frontend-on-self-hosted-server/129019](https://discuss.frappe.io/t/deploying-frappe-ui-frontend-on-self-hosted-server/129019)