# Contexto Completo del Proyecto KDMedical

## ¿Qué es este proyecto?

KDMedical es un sistema ERP para una empresa de **manufactura de insumos médicos** (dispositivos médicos). Actualmente se está usando **ERPNext v15.111.0** (un ERP open source basado en el framework **Frappe**) como base de referencia, con la intención de construir un **sistema completamente nuevo y personalizado** que tome lo mejor de ERPNext pero elimine todo lo que no funciona o no aplica.

El sistema debe cumplir con las normas:
- **ISO 13485** (Sistema de Gestión de Calidad para Dispositivos Médicos)
- **FDA 21 CFR Part 11** (Registros Electrónicos y Firmas Electrónicas)
- **FDA 21 CFR Part 820** (Quality System Regulation)
- **ISO 14971** (Gestión de Riesgos para Dispositivos Médicos)

---

## ¿Dónde está todo?

### Entorno de Desarrollo

```
WINDOWS (Host)
├── IDE: Antigravity IDE
├── Proyecto: c:\Users\luisa\OneDrive - MSFT\Desktop\proyectos en antigravity\KDMedical\
│   ├── documentacion/         ← Documentación de auditoría (ESTA CARPETA)
│   ├── setup/                 ← Scripts de configuración y auditoría
│   ├── *.md                   ← Guías y documentación general
│   ├── *.py                   ← Scripts de utilidad (traducción, logos, etc.)
│   ├── *.ps1                  ← Script para iniciar servicios
│   └── kdmedical_project.json ← Configuración del proyecto
│
└── WSL2 (Ubuntu 24.04)
    └── /home/frappe-user/mi-bench/   ← Frappe Bench (ERPNext instalado)
        ├── apps/
        │   ├── frappe/               ← Framework Frappe v15.111.0
        │   ├── erpnext/              ← ERPNext v15.111.0
        │   └── medical_manufacturing/ ← App custom (planificada, no implementada)
        ├── sites/
        │   └── erp.localhost/        ← Site activo
        │       └── site_config.json  ← Credenciales de BD
        ├── env/                      ← Python virtualenv
        └── logs/                     ← Logs del sistema
```

### Acceso al Sistema

| Recurso | URL/Datos |
|---|---|
| ERPNext Web | http://localhost:8000 |
| Admin User | Administrator / admin |
| Base de datos | MariaDB (nombre: `_dce9e7267f874cda`) |
| DB User | `_dce9e7267f874cda` / `pkTg3dl0TynZrtIB` |
| SSH a WSL | 127.0.0.1:2222 (usuario: frappe-user) |
| WSL Path desde Windows | `\\wsl.localhost\Ubuntu-24.04\home\frappe-user\mi-bench` |

---

## ¿Qué se hizo? (Cronología)

### Fase 1: Instalación y Configuración del ERPNext

Se instaló ERPNext v15.111.0 sobre Frappe en WSL2 Ubuntu 24.04 como entorno de referencia y pruebas. Se crearon:

1. **Scripts de automatización:**
   - `start_erpnext_services.ps1` — Inicia todos los servicios (MariaDB, Redis, Frappe) desde Windows
   - `translate_strings.py` — Traduce la interfaz al español
   - `set_logo.py` — Configura logos y branding de KDMedical
   - `fetch_onboarding.py` — Inspecciona pasos de onboarding

2. **Scripts de setup:**
   - `setup/restrict_workspaces.py` — Restringe módulos visibles por usuario
   - `setup/patch_js.py` — Parcha archivos JS del core de Frappe (anti-patrón)
   - `setup/check_workspaces.py` — Lista workspaces del sistema
   - `setup/query.sql` — Query de diagnóstico

3. **Documentación inicial:**
   - `ERP Open Source para Manufactura Médica.md` — Documento extenso de referencia
   - `Guía Completa ERPNext Personalizado Fabricación Médica.md` — Guía de personalización
   - `Guía Completa de ERPNext_ Instalación, Pruebas y Personalización.md` — Guía de instalación

4. **Custom App planificada:** `medical_manufacturing` con 5 módulos:
   - Clinical Specification Manager
   - Device History Record (DHR)
   - CAPA (Corrective and Preventive Action)
   - Electronic Signatures (21 CFR Part 11)
   - Quality Inspection Extensions

5. **Usuarios de prueba configurados:** 11 usuarios con roles específicos para cada área (producción, calidad, almacén, compras, ventas, contabilidad, RRHH, ingeniería).

### Fase 2: Auditoría Completa del Sistema

Se realizó una auditoría exhaustiva del sistema ERPNext para documentar todo lo que tiene, cómo funciona, y qué se necesita para el sistema nuevo. Se consultó directamente la base de datos MariaDB y se exploraron los archivos fuente de Frappe y ERPNext.

#### Documentos de auditoría generados:

| # | Archivo | Contenido |
|---|---|---|
| 01 | `01_auditoria_general.md` | Stack tecnológico, arquitectura, hallazgos, fortalezas y debilidades |
| 02 | `02_auditoria_base_de_datos.md` | 700 tablas, esquemas, relaciones, estructura de tablas clave, patrones de datos |
| 03 | `03_auditoria_usuarios_roles_permisos.md` | 13 usuarios, 51 roles, perfiles, mapa de permisos, propuesta de roles nuevos |
| 04 | `04_auditoria_funciones_sistema.md` | 33 módulos, 769 DocTypes, brechas ISO/FDA, propuesta de 20 módulos |
| 05 | `05_contexto_completo.md` | **Este archivo** — Contexto general de todo lo realizado |

#### Script de auditoría:

- `setup/audit_db.py` — Script Python que consulta MariaDB directamente y extrae toda la información
- `setup/audit_output.txt` — Output crudo de la auditoría (5,022 líneas, 283 KB)

---

## ¿Qué se encontró? (Hallazgos Clave)

### El sistema ERPNext actual tiene:

| Métrica | Valor |
|---|---|
| Tablas en la base de datos | 700 |
| DocTypes (tipos de documento) | 769 |
| Módulos del framework (Frappe) | 12 |
| Módulos del ERP (ERPNext) | 21 |
| Roles del sistema | 51 |
| Usuarios configurados | 13 |
| Perfiles de rol | 5 |
| Trabajos programados | 89 |
| Reportes estándar | 189 |
| Formatos de impresión | 17 |
| Campos personalizados | 8 |
| Workflows configurados | 0 |
| Server Scripts | 0 |
| Reportes custom | 0 |

### Lo bueno de ERPNext (para conservar):

1. **Modelo de datos para inventario** — Items con lotes, series, expiración, inspección
2. **BOM multinivel** — Lista de materiales con operaciones
3. **Ciclo completo de compras** — RFQ → PO → Receipt → Invoice → Payment
4. **Ciclo completo de ventas** — Quotation → SO → DN → Invoice → Payment
5. **Contabilidad integrada** — Plan de cuentas, GL, partida doble
6. **Sistema de permisos por rol** — Granular por DocType
7. **Trazabilidad de inventario** — Stock Ledger, Bin, valuación
8. **Módulo de calidad** — Inspecciones con parámetros y plantillas

### Lo malo de ERPNext (para eliminar o rehacer):

1. **700 tablas para usar ~30** — Demasiado overhead
2. **Sin foreign keys reales** — La integridad depende del ORM, no de la BD
3. **Primary keys son VARCHAR** — Debería ser INTEGER autoincrement
4. **UI genérica** — No está diseñada para manufactura médica
5. **Patches al core se pierden** — `bench update` destruye personalizaciones
6. **Monolítico** — No se puede usar solo manufactura sin arrastrar todo
7. **Sin CAPA, DHR, firma electrónica** — Brechas críticas para certificación
8. **Audit trail editable** — No cumple 21 CFR Part 11
9. **Sin MES real** — Job Cards son muy básicos para manufactura médica
10. **Mobile deficiente** — App básica

### Brechas críticas para manufactura médica:

| # | Función Faltante | Norma | Impacto |
|---|---|---|---|
| 1 | **CAPA** (Acciones Correctivas y Preventivas) | ISO 13485 §8.5 | Sin certificación posible |
| 2 | **DHR** (Device History Record) | FDA 21 CFR 820.184 | Requerimiento FDA obligatorio |
| 3 | **Firma Electrónica** | 21 CFR Part 11 | Requerimiento FDA obligatorio |
| 4 | **Audit Trail Inmutable** | 21 CFR Part 11 | Registros deben ser inalterables |
| 5 | **Control de Cambios** (ECN/ECO) | ISO 13485 §7.3.9 | Control de modificaciones |
| 6 | **Validación de Procesos** (IQ/OQ/PQ) | ISO 13485 §7.5.6 | Documentación de validación |
| 7 | **Gestión de Riesgos** | ISO 14971 | Análisis de riesgo integrado |
| 8 | **Calibración de Equipos** | ISO 13485 §7.6 | Control metrológico |
| 9 | **Control de Documentos** | ISO 13485 §4.2.4 | Versiones con aprobación |
| 10 | **Quejas / Vigilancia Post-Mercado** | ISO 13485 §8.2.2 | Seguimiento obligatorio |

---

## ¿Hacia dónde vamos? (Plan del Sistema Nuevo)

### Decisión Principal

Construir un **sistema ERP personalizado desde cero** para manufactura de dispositivos médicos, tomando como referencia la lógica de negocio de ERPNext pero con:

- Framework moderno (no Frappe)
- Base de datos correctamente diseñada (FK reales, IDs numéricos, auditoría nativa)
- Interfaz de usuario diseñada específicamente para manufactura médica
- Cumplimiento nativo de ISO 13485 y 21 CFR Part 11
- Solo los módulos que se necesitan (no 700 tablas)

### Módulos Propuestos (20 módulos, 4 prioridades)

#### Prioridad 0 (Core — Imprescindible)
1. Core / Framework
2. Usuarios y Permisos
3. Items y Maestros
4. BOM / Ingeniería
5. Manufactura (MES)
6. Calidad ISO 13485
7. CAPA
8. DHR (Device History Record)
9. Firma Electrónica (21 CFR Part 11)

#### Prioridad 1 (Operación Diaria)
10. Inventario
11. Compras
12. Ventas
13. Contabilidad
14. Control de Documentos

#### Prioridad 2 (Complementarios)
15. Calibración de Equipos
16. Capacitación
17. Gestión de Riesgos
18. Portal de Clientes
19. Reportes / BI

#### Prioridad 3 (Secundarios)
20. RRHH

### Usuarios Propuestos para el Sistema Nuevo

| Rol | Nombre Actual | Función |
|---|---|---|
| Super Admin | Administrator | Administración total |
| Gerente General | (nuevo) | Vista ejecutiva, KPIs |
| Gerente de Producción | Carlos Méndez | Gestión de manufactura |
| Ingeniero de Producto | Alejandro Vega | BOM, especificaciones, validación |
| Operador de Producción | Ana López, Roberto Sánchez | Job Cards, registro de tiempo |
| Jefa de Calidad | María Fernández | CAPA, inspecciones, auditorías |
| Inspector de Calidad | Pedro Ramírez | Inspecciones con firma electrónica |
| Jefa de Almacén | Isabel Moreno | Recepción, despacho, trazabilidad |
| Jefa de Compras | Laura García | OC, evaluación de proveedores |
| Ejecutivo de Ventas | Diego Torres | Cotizaciones, pedidos |
| Contador | Fernando Ruiz | Contabilidad, reportes fiscales |
| Jefa de RRHH | Patricia Herrera | Personal, capacitaciones ISO |
| Auditor Interno | (nuevo) | Solo lectura, reportes de auditoría |
| Auditor Externo | (nuevo) | Acceso temporal, solo lectura |
| Cliente Portal | (nuevo) | Portal web de seguimiento |
| Proveedor Portal | (nuevo) | Portal web de documentos |

---

## Archivos Importantes del Proyecto

### En `KDMedical/` (raíz)

| Archivo | Propósito |
|---|---|
| `kdmedical_project.json` | Configuración del proyecto (credenciales, rutas, versiones) |
| `start_erpnext_services.ps1` | Script PowerShell para iniciar todos los servicios |
| `translate_strings.py` | Traduce la UI de ERPNext al español |
| `set_logo.py` | Configura logos y branding |
| `fetch_onboarding.py` | Debug de onboarding steps |
| `ERP Open Source para Manufactura Médica.md` | Documento de referencia extenso |
| `Guía Completa ERPNext Personalizado...md` | Guía de personalización |
| `Guía Completa de ERPNext_ Instalación...md` | Guía de instalación |

### En `KDMedical/setup/`

| Archivo | Propósito |
|---|---|
| `audit_db.py` | Script de auditoría de la base de datos |
| `audit_output.txt` | Output crudo de la auditoría (5,022 líneas) |
| `restrict_workspaces.py` | Restringe módulos por usuario |
| `patch_js.py` | Parcha archivos JS de Frappe (anti-patrón) |
| `check_workspaces.py` | Lista workspaces |
| `query.sql` | Query de diagnóstico |

### En `KDMedical/documentacion/`

| Archivo | Propósito |
|---|---|
| `01_auditoria_general.md` | Auditoría general: stack, arquitectura, hallazgos |
| `02_auditoria_base_de_datos.md` | Auditoría de BD: tablas, esquemas, relaciones |
| `03_auditoria_usuarios_roles_permisos.md` | Auditoría de usuarios, roles y permisos |
| `04_auditoria_funciones_sistema.md` | Auditoría de funciones y módulos del sistema |
| `05_contexto_completo.md` | **Este archivo** — Contexto de todo lo realizado |

### En WSL2 (ERPNext)

| Ruta | Propósito |
|---|---|
| `/home/frappe-user/mi-bench/apps/frappe/` | Framework Frappe (12 módulos) |
| `/home/frappe-user/mi-bench/apps/erpnext/` | ERPNext (21 módulos) |
| `/home/frappe-user/mi-bench/apps/medical_manufacturing/` | App custom (planificada) |
| `/home/frappe-user/mi-bench/sites/erp.localhost/` | Site activo |

---

## Datos Técnicos de Referencia Rápida

### Para conectar a la base de datos desde WSL:

```bash
mysql -u _dce9e7267f874cda -ppkTg3dl0TynZrtIB _dce9e7267f874cda
```

### Para iniciar ERPNext desde PowerShell:

```powershell
.\start_erpnext_services.ps1
```

### Para ejecutar comandos de Frappe bench:

```bash
# Desde WSL
cd /home/frappe-user/mi-bench
bench --site erp.localhost console     # Consola Python interactiva
bench --site erp.localhost mariadb     # Consola MariaDB
bench --site erp.localhost list-apps   # Listar apps instaladas
bench --site erp.localhost backup      # Hacer backup
```

### Para acceder a archivos de WSL desde Windows:

```
\\wsl.localhost\Ubuntu-24.04\home\frappe-user\mi-bench\
```

---

## Próximos Pasos

1. **Definir el stack tecnológico** del sistema nuevo (¿qué framework? ¿qué BD? ¿qué frontend?)
2. **Diseñar el esquema de base de datos** tomando como referencia la auditoría
3. **Priorizar los módulos** y empezar por los P0
4. **Diseñar la UI/UX** específica para manufactura médica
5. **Implementar el Core** (usuarios, permisos, DocTypes, firma electrónica)
6. **Migrar datos maestros** (Items, BOMs, Clientes, Proveedores, Plan de Cuentas)
