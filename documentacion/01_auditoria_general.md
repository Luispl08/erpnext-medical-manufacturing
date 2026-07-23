# Auditoría General del Proyecto KDMedical

## 1. Resumen Ejecutivo

**Proyecto:** KDMedical - ERPNext para Manufactura Médica  
**ERP Base:** ERPNext v15.111.0 sobre Frappe Framework v15.111.0  
**Propósito:** Sistema ERP personalizado para manufactura de insumos médicos con cumplimiento ISO 13485 / FDA 21 CFR Part 11  
**Estado actual:** Entorno de desarrollo configurado con Custom App `medical_manufacturing` planificada

---

## 2. Stack Tecnológico Identificado

### Backend
| Componente | Tecnología | Versión |
|---|---|---|
| Framework | Frappe | v15.111.0 |
| ERP | ERPNext | v15.111.0 |
| Lenguaje servidor | Python | 3.10+ |
| Base de datos | MariaDB | default Frappe |
| Caché / Colas | Redis | Sistema + Bench (cache:13000, queue:11000) |
| Servidor WSGI | Werkzeug (dev) / Gunicorn (prod) | - |
| Tareas asíncronas | Redis Queue (RQ) | - |
| WebSocket | Socket.io (Node.js) | - |

### Frontend
| Componente | Tecnología |
|---|---|
| SPA Framework | Vue 3 (Frappe UI) |
| Empaquetador | Vite |
| Estilos | Tailwind CSS / CSS vanilla |
| Templates | Jinja2 (server-side rendering) |
| Client Scripts | JavaScript nativo (Frappe Desk) |

### Infraestructura
| Componente | Tecnología |
|---|---|
| SO Host | Windows 10/11 |
| Virtualización | WSL2 (Ubuntu 24.04) |
| Servidor Web (prod) | Nginx |
| Gestor de procesos | Supervisor |
| Control de versiones | Git |
| IDE | Antigravity IDE |
| Conexión remota | SSH (puerto 2222) / SSHFS |

---

## 3. Arquitectura del Sistema

```
WINDOWS HOST
├── Antigravity IDE (desarrollo)
│   └── SSHFS mount → WSL2
├── Browser → http://localhost:8000
│
└── WSL2 - Ubuntu 24.04
    └── Frappe Bench (/home/frappe-user/mi-bench)
        ├── apps/
        │   ├── frappe/          ← Framework base
        │   ├── erpnext/         ← ERP open source
        │   └── medical_manufacturing/ ← Custom App
        ├── sites/
        │   └── erp.localhost/   ← Site activo (MariaDB)
        ├── config/
        │   ├── redis_cache.conf (puerto 13000)
        │   └── redis_queue.conf (puerto 11000)
        ├── env/                 ← Python venv
        └── logs/
    
    Servicios:
    ├── MariaDB              ← Base de datos relacional
    ├── Redis Server          ← Cache del sistema
    ├── Redis Cache (13000)   ← Cache del bench
    ├── Redis Queue (11000)   ← Cola de tareas
    └── SSH Server (2222)     ← Acceso remoto desde Windows
```

---

## 4. Hallazgos de la Auditoría

### 4.1 Fortalezas

- **Licenciamiento correcto:** ERPNext es 100% open source (GPL v3), sin costos recurrentes
- **Stack Python moderno:** Facilita extensibilidad con amplio ecosistema
- **Arquitectura de Custom Apps:** Separación correcta entre core y personalización
- **Infraestructura WSL2:** Solución pragmática para desarrollo en Windows
- **Scripts de automatización:** Setup automatizado para servicios, traducciones, branding
- **Documentación exhaustiva:** Tres documentos de referencia bien estructurados
- **Cumplimiento normativo planificado:** ISO 13485 y FDA 21 CFR Part 11 identificados
- **Sistema de permisos:** Script de restricción por módulos según rol de usuario

### 4.2 Debilidades y Riesgos

1. **Dependencia del core de ERPNext:** Trae mas de 600 DocTypes, se usan menos de 30. Actualizaciones pueden romper personalizaciones.
2. **Patches al código core:** `patch_js.py` modifica directamente `router.js` y `workspace.js` de Frappe. Se pierde con cada `bench update`.
3. **Credenciales en texto plano:** `kdmedical_project.json` contiene passwords visibles.
4. **Paths hardcoded:** Todos los scripts usan rutas absolutas sin variables de entorno.
5. **Sin CI/CD:** Sin pipeline, tests propios ni deployment automatizado.
6. **Sin Docker:** Instalación manual sin reproducibilidad garantizada.
7. **Complejidad heredada:** Frappe es altamente acoplado, curva empinada.

### 4.3 Problemas Críticos

1. Contraseña de Admin = "admin"
2. Parches directos al core de Frappe rompen mantenibilidad
3. Sin backups automatizados
4. Sin HTTPS en desarrollo

---

## 5. Inventario de Archivos

| Archivo | Propósito | Estado |
|---|---|---|
| `kdmedical_project.json` | Config del proyecto y credenciales | Credenciales expuestas |
| `start_erpnext_services.ps1` | Inicio de servicios en WSL | Funcional |
| `set_logo.py` | Configura logos/branding | Funcional |
| `translate_strings.py` | Traduce UI al español | Funcional |
| `fetch_onboarding.py` | Inspecciona onboarding steps | Debug |
| `setup/check_workspaces.py` | Lista workspaces del sistema | Debug |
| `setup/patch_js.py` | Parcha archivos JS del core | Anti-patron |
| `setup/restrict_workspaces.py` | Restringe módulos por usuario | Seguridad |
| `setup/query.sql` | Query diagnóstico de workspaces | Utilidad |

---

## 6. Custom App Planificada: medical_manufacturing

### Módulos Planificados
1. **Clinical Specification Manager** - Gestión de especificaciones clínicas
2. **Device History Record (DHR)** - Registro de historial de dispositivos
3. **CAPA** - Acciones Correctivas y Preventivas
4. **Electronic Signatures (21 CFR Part 11)** - Firmas electrónicas
5. **Quality Inspection Extensions** - Extensiones de inspección de calidad

### Estado: Planificado pero no implementado como código funcional
