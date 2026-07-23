# ERPNext Medical Manufacturing (ISO 13485 & FDA 21 CFR Part 11)

Sistema ERP Open Source personalizado para manufactura de insumos médicos. Este proyecto extiende ERPNext para cumplir con estrictas normativas internacionales de la industria médica, como ISO 13485 y FDA 21 CFR Part 11 (Firmas Electrónicas y Trazabilidad).

## 🚀 Visión del Proyecto

Resolver el desafío de digitalizar la cadena de producción de dispositivos médicos mediante un ERP moderno, escalable y auditable. El sistema permite la gestión del Device History Record (DHR), acciones preventivas y correctivas (CAPA) y cumplimiento normativo integrado, reduciendo los riesgos regulatorios y optimizando las operaciones de manufactura clínica.

## 🏗️ Topología Visual y Arquitectura

El sistema está construido sobre el framework Frappe, utilizando una arquitectura multi-tenant.

```mermaid
graph TD
    UI[Frontend / Desk UI] -->|REST API / RPC| Web[Gunicorn Web Server]
    Web --> App[Frappe Framework / ERPNext]
    App -->|Custom App| Med[medical_manufacturing App]
    App --> DB[(MariaDB - Multi-tenant)]
    App --> Cache[Redis Cache/Queue]
    Web -.-> Socket[Socket.IO - Realtime]
```

## 🛠️ Stack Tecnológico

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Frappe](https://img.shields.io/badge/Frappe-15.x-orange.svg)
![ERPNext](https://img.shields.io/badge/ERPNext-15.x-blue.svg)
![MariaDB](https://img.shields.io/badge/MariaDB-10.6+-lightgrey.svg)
![Redis](https://img.shields.io/badge/Redis-Cache-red.svg)

## 📦 Guía Determinista de Instalación

El entorno está optimizado para WSL (Ubuntu 24.04).

1. **Requisitos Previos:**
   - WSL2 con Ubuntu 24.04.
   - Frappe Bench instalado.

2. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/luispl08/erpnext-medical-manufacturing.git
   cd erpnext-medical-manufacturing
   ```

3. **Instalación en Frappe Bench:**
   ```bash
   bench get-app medical_manufacturing https://github.com/luispl08/erpnext-medical-manufacturing.git
   bench --site erp.localhost install-app medical_manufacturing
   bench --site erp.localhost migrate
   ```

4. **Arranque de Servicios (Windows/WSL):**
   Ejecutar el script provisto en la raíz del repositorio:
   ```powershell
   ./start_erpnext_services.ps1
   ```

## 🔐 Gestión de Secretos (.env.example)

Para integraciones externas, el proyecto utiliza variables de entorno administradas en la configuración del sitio o en archivos `.env` (si aplica integraciones externas).
Ejemplo de `site_config.json` (no commiteado):
```json
{
  "db_name": "_1a2b3c4d5e",
  "db_password": "secure_password",
  "developer_mode": 1
}
```

## 🛡️ Capa de Persistencia y Seguridad (RLS)

La aplicación utiliza la capa de abstracción de datos de Frappe (DocTypes), implementando permisos a nivel de rol (Role Permissions) y a nivel de usuario (User Permissions), garantizando que operadores de calidad solo vean los registros de su línea de producción y que los auditores tengan acceso de solo lectura.

## 🧪 Pruebas Asistidas

El repositorio cuenta con scripts de inicialización de datos de prueba (ej. `setup_test_data.py`) y generación de usuarios (`create_test_users.py`) para facilitar la auditoría y simulación de flujos de manufactura médica.

## 📜 Licencia y Mantenimiento

Distribuido bajo la Licencia MIT.
**Estado:** Activo (Desarrollo Continuo)
