# **Guía de ERPNext para Windows (WSL2) y Antigravity IDE**

Esta guía está diseñada para desarrolladores que operan en Windows y utilizan Antigravity IDE. Dado que Frappe/ERPNext no se instala de forma nativa en Windows, utilizaremos **WSL2 (Windows Subsystem for Linux)** para crear un entorno Ubuntu nativo y conectaremos Antigravity IDE a este entorno.

## **FASE 1: Instalación en Windows mediante WSL2**

### **1\. Activar WSL2 e Instalar Ubuntu**

Abre PowerShell en Windows como Administrador y ejecuta:

wsl \--install \-d Ubuntu-24.04

Reinicia tu computadora si el sistema lo solicita. Una vez reiniciado, abre la aplicación "Ubuntu" desde el menú de inicio de Windows. Te pedirá crear un usuario UNIX y una contraseña (este será tu usuario sudo en Linux, guárdalo bien).

**Importante:** *Todos los comandos a partir de este punto deben ejecutarse dentro de la terminal de Ubuntu (WSL), o en la terminal integrada de Antigravity IDE si la configuras para usar WSL.*

### **2\. Preparación del Sistema (Dentro de Ubuntu/WSL)**

Actualiza el subsistema e instala las dependencias:

sudo apt update && sudo apt upgrade \-y  
sudo apt install software-properties-common curl git python3-dev python3-pip redis-server mariadb-server mariadb-client xvfb libfontconfig wkhtmltopdf \-y

### **3\. Configuración de MariaDB**

Frappe requiere configuraciones específicas. En WSL, los servicios a veces deben iniciarse manualmente.

Edita el archivo de configuración:

sudo nano /etc/mysql/mariadb.conf.d/50-server.cnf

Añade este bloque al final del archivo:

\[mysqld\]  
character-set-client-handshake \= FALSE  
character-set-server \= utf8mb4  
collation-server \= utf8mb4\_unicode\_ci

\[mysql\]  
default-character-set \= utf8mb4

Inicia el servicio y asegura la base de datos:

sudo service mariadb start  
sudo mysql\_secure\_installation \# Configura tu contraseña root y responde 'Y' a todo

### **4\. Instalación de Node.js y Yarn**

curl \-fsSL https://deb.nodesource.com/setup\_18.x | sudo \-E bash \-  
sudo apt install \-y nodejs  
sudo npm install \-g yarn

### **5\. Instalación de Frappe Bench e Inicialización**

En WSL, trabajaremos directamente con tu usuario de Ubuntu (no necesitamos crear uno nuevo llamado "frappe").

\# Instalar bench CLI  
sudo pip3 install frappe-bench

\# Inicializar bench (descarga el framework)  
bench init mi-bench \--frappe-branch version-15  
cd mi-bench

\# Crear un nuevo sitio  
bench new-site erp.localhost

\# Descargar e instalar ERPNext  
bench get-app erpnext \--branch version-15  
bench \--site erp.localhost install-app erpnext

Para iniciar el servidor de desarrollo, primero asegúrate de que Redis y MariaDB estén corriendo:

sudo service redis-server start  
sudo service mariadb start  
bench start

*Accede a http://localhost:8000 en tu navegador web de Windows.*

## **FASE 2: Testing (Pruebas)**

Al acceder por primera vez a localhost:8000, verás el **Setup Wizard**. Complétalo y realiza estas pruebas:

1. **Pruebas Funcionales Básicas:**  
   * Ve a *Inventario \> Artículo*. Crea un producto de prueba.  
   * Crea un *Cliente*.  
   * Completa un ciclo de ventas básico: *Cotización \-\> Orden de Venta \-\> Factura \-\> Pago*.  
2. **Pruebas Automatizadas (Unit Testing):**  
   Para verificar que tu entorno local procesa bien el código del framework (ideal antes de programar):  
   bench \--site erp.localhost run-tests \--app erpnext \--module accounts

## **FASE 3: Personalización con Antigravity IDE**

Para desarrollar cómodamente en Windows sin modificar el núcleo de ERPNext, combinaremos las capacidades de tu entorno con Antigravity IDE.

### **1\. Conectar Antigravity IDE a WSL**

Para editar tu código, no uses el explorador de archivos tradicional de Windows directamente.

Abre **Antigravity IDE** y busca la opción de "Abrir Carpeta". La ruta de red para acceder a los archivos de tu Ubuntu en WSL es:

\\\\wsl$\\Ubuntu\\home\\TU\_USUARIO\_UBUNTU\\mi-bench

*Tip: Si Antigravity IDE soporta conexiones remotas a WSL (similar a VS Code), utiliza esa extensión para que la terminal integrada del IDE se abra directamente en Linux.*

### **2\. Creación de una Custom App (Desarrollo en el IDE)**

Dado que usas un IDE avanzado, la mejor práctica es concentrar tus personalizaciones en una "Custom App". Nunca edites los archivos de ERPNext originales.

Ve a la terminal (en WSL o en Antigravity) y crea tu app:

cd mi-bench  
bench new-app mi\_empresa\_core  
bench \--site erp.localhost install-app mi\_empresa\_core

### **3\. Editando con Antigravity IDE**

En el árbol de archivos de Antigravity, ve a mi-bench/apps/mi\_empresa\_core. Aquí realizarás todo tu trabajo:

* **hooks.py:** Este es el centro de control. Ábrelo en Antigravity. Aquí puedes interceptar eventos. Por ejemplo, puedes escribir código para que se valide algo antes de guardar un documento:  
  doc\_events \= {  
      "Sales Invoice": {  
          "before\_save": "mi\_empresa\_core.validaciones.validar\_factura"  
      }  
  }

* **Client Scripts / Server Scripts UI:** Aunque puedes escribirlos en la web, si prefieres usar Antigravity IDE para aprovechar el autocompletado, puedes crear la lógica en tus propios archivos Python y enlazarlos mediante hooks.py o APIs personalizadas (@frappe.whitelist()).

### **4\. Control de Versiones y Fixtures**

Para no perder las personalizaciones hechas en la web (como campos nuevos o formatos de impresión), impórtalos a tu código para manejarlos en Antigravity.

En el archivo hooks.py de tu app (editando desde el IDE), añade:

fixtures \= \[  
    "Custom Field",  
    "Print Format",  
    "Client Script"  
\]

Ve a la terminal y ejecuta:

bench export-fixtures

Ahora, si refrescas el explorador de Antigravity IDE, verás una nueva carpeta fixtures/ con archivos JSON. Ahora puedes hacer un git commit y subir toda tu Custom App a GitHub/GitLab directamente desde tu entorno Windows.