# Auditoría de Funciones del Sistema - KDMedical ERPNext

## 1. Resumen del Sistema

| Propiedad | Valor |
|---|---|
| **Total de módulos** | 33 (12 Frappe + 21 ERPNext) |
| **Total de DocTypes** | 769 |
| **DocTypes Submittable** | ~80 (documentos transaccionales) |
| **DocTypes Single** | ~50 (configuraciones globales) |
| **DocTypes Child Table** | ~300 (sub-tablas) |
| **DocTypes Document** | ~340 (documentos independientes) |
| **Reportes estándar** | 189 |
| **Formatos de impresión** | 17 estándar |
| **Trabajos programados** | 89 |
| **Web Forms** | 6 |
| **Workflows** | 0 (ninguno configurado) |
| **Server Scripts** | 0 (ninguno) |
| **Reportes custom** | 0 (ninguno) |

---

## 2. Módulos del Framework Frappe (Base)

### 2.1 Core
**Propósito:** Motor central del framework. Gestión de DocTypes, usuarios, permisos, archivos.

| Función | DocTypes Clave | Descripción |
|---|---|---|
| Gestión de esquemas | DocType, DocField, DocPerm | Define estructura de datos |
| Usuarios y acceso | User, Role, Has Role, User Permission | Control de acceso completo |
| Archivos | File | Upload, storage, attachment |
| Data Import/Export | Data Import, Data Export | Importación masiva CSV/Excel |
| Server Scripts | Server Script | Scripts Python en runtime |
| Client Scripts | Client Script | Scripts JS en el navegador |
| Audit Trail | Version, Activity Log, View Log | Historial de cambios |
| Scheduled Jobs | Scheduled Job Type | Tareas en background |
| Document Naming | Document Naming Rule | Nomenclatura de documentos |
| Prepared Reports | Prepared Report | Reportes pre-calculados |

### 2.2 Desk
**Propósito:** Interfaz de usuario del backend (escritorio administrativo).

| Función | DocTypes Clave | Descripción |
|---|---|---|
| Workspaces | Workspace | Espacios de trabajo personalizables |
| Dashboards | Dashboard, Dashboard Chart | Gráficos y KPIs |
| Number Cards | Number Card | Contadores en tiempo real |
| Kanban Boards | Kanban Board | Tableros visuales |
| Calendario | Calendar View, Event | Vista calendario + eventos |
| Notas | Note | Notas internas |
| ToDo | ToDo | Tareas pendientes |
| Notifications | Notification Log | Centro de notificaciones |
| Form Tours | Form Tour | Tutoriales guiados |
| Onboarding | Module Onboarding | Asistente de inicio |
| Búsqueda Global | Global Search Settings | Búsqueda unificada |
| Tags | Tag, Tag Link | Etiquetado de documentos |

### 2.3 Automation
**Propósito:** Automatización de procesos sin código.

| Función | DocTypes Clave | Descripción |
|---|---|---|
| Assignment Rules | Assignment Rule | Auto-asignación de tareas |
| Auto Repeat | Auto Repeat | Documentos recurrentes |
| Milestones | Milestone Tracker | Seguimiento de hitos |
| Reminders | Reminder | Recordatorios automáticos |

### 2.4 Workflow
**Propósito:** Flujos de trabajo con estados y transiciones.

| Función | DocTypes Clave | Descripción |
|---|---|---|
| Workflow Engine | Workflow | Definición de flujos |
| States | Workflow State | Estados del workflow |
| Transitions | Workflow Transition | Transiciones entre estados |
| Actions | Workflow Action | Acciones pendientes |

> **Estado actual:** No hay workflows configurados. Para manufactura médica, se necesitan workflows obligatorios para BOM Approval, Quality Inspection, CAPA, etc.

### 2.5 Email
**Propósito:** Gestión de correo electrónico integrado.

| Función | DocTypes Clave | Descripción |
|---|---|---|
| Email Accounts | Email Account | Cuentas IMAP/SMTP |
| Email Templates | Email Template | Plantillas de correo |
| Newsletters | Newsletter | Envío masivo |
| Notifications | Notification | Alertas por email |
| Auto Email Reports | Auto Email Report | Reportes por email |

### 2.6 Website
**Propósito:** Portal web público/de clientes.

| Función | DocTypes Clave | Descripción |
|---|---|---|
| Web Pages | Web Page | Páginas estáticas |
| Blog | Blog Post, Blog Category | Sistema de blog |
| Web Forms | Web Form | Formularios públicos |
| Portal Settings | Portal Settings | Configuración del portal |
| Knowledge Base | Help Article, Help Category | Base de conocimientos |
| GDPR | Personal Data Deletion/Download Request | Cumplimiento GDPR |

### 2.7 Otros Módulos Frappe

| Módulo | Función |
|---|---|
| Custom | Personalización sin código (Custom Fields, Property Setter) |
| Printing | Formatos de impresión, Letter Heads |
| Integrations | OAuth, Webhooks, Google services, LDAP |
| Contacts | Direcciones y Contactos |
| Geo | Países, Monedas |
| Social | Energy Points (gamificación) |

---

## 3. Módulos de ERPNext (Negocio)

### 3.1 Stock (Inventario)
**Propósito:** Gestión completa de inventario con trazabilidad.

#### DocTypes Principales

| DocType | Tipo | Descripción |
|---|---|---|
| **Item** | Master Data | Producto, materia prima, servicio |
| **Item Group** | Tree | Categorización jerárquica de items |
| **Warehouse** | Tree | Almacenes (jerarquía) |
| **Stock Entry** | Submittable | Movimientos de inventario |
| **Purchase Receipt** | Submittable | Recepción de compras |
| **Delivery Note** | Submittable | Nota de entrega/despacho |
| **Material Request** | Submittable | Solicitud de material |
| **Stock Reconciliation** | Submittable | Ajuste de inventario |
| **Batch** | Master Data | Lotes de producción |
| **Serial No** | Master Data | Números de serie |
| **Serial and Batch Bundle** | Submittable | Grupos de series/lotes |
| **Quality Inspection** | Submittable | Inspección de calidad |
| **Bin** | Auto | Stock actual por item/warehouse |
| **Stock Ledger Entry** | Auto | Ledger de movimientos |
| **Price List** | Master Data | Listas de precios |
| **Item Price** | Master Data | Precios por item |
| **Landed Cost Voucher** | Submittable | Costos de importación |
| **Pick List** | Submittable | Lista de picking |
| **Packing Slip** | Submittable | Slip de empaque |
| **Delivery Trip** | Submittable | Viajes de entrega |
| **Putaway Rule** | Setup | Reglas de ubicación |
| **Inventory Dimension** | Setup | Dimensiones extra de inventario |

#### Funciones de Stock

| Función | Descripción | Relevancia Médica |
|---|---|---|
| **Trazabilidad por Lote** | has_batch_no en Item | ⭐ CRÍTICO (ISO 13485) |
| **Trazabilidad por Serie** | has_serial_no en Item | ⭐ CRÍTICO (UDI) |
| **Fecha de Expiración** | has_expiry_date + shelf_life | ⭐ CRÍTICO |
| **Inspección de Calidad** | Antes de compra/entrega | ⭐ CRÍTICO |
| **Variantes de Item** | Atributos configurables | Útil para versiones |
| **Punto de Reorden** | Material Request automático | Importante |
| **Múltiples UOM** | Conversiones entre unidades | Importante |
| **Valoración** | FIFO, Moving Average, LIFO | Estándar |
| **Stock Reservado** | Para Sales Orders | Opcional |
| **Multi-Warehouse** | Estructura jerárquica | Importante |

#### Tipos de Stock Entry

| Tipo | Descripción |
|---|---|
| Material Receipt | Recepción de material |
| Material Issue | Salida de material |
| Material Transfer | Transferencia entre almacenes |
| Manufacture | Consumo + producción (desde Work Order) |
| Repack | Re-empaque |
| Send to Subcontractor | Envío a maquila |

---

### 3.2 Manufacturing (Manufactura)
**Propósito:** Planificación y ejecución de producción.

#### DocTypes Principales

| DocType | Tipo | Descripción |
|---|---|---|
| **BOM (Bill of Materials)** | Submittable | Lista de materiales |
| **BOM Item** | Child Table | Componentes de la BOM |
| **BOM Operation** | Child Table | Operaciones de la BOM |
| **BOM Scrap Item** | Child Table | Material de scrap |
| **Work Order** | Submittable | Orden de trabajo |
| **Job Card** | Submittable | Tarjeta de trabajo (por operación) |
| **Job Card Time Log** | Child Table | Registro de tiempos |
| **Production Plan** | Submittable | Plan de producción |
| **Operation** | Master Data | Catálogo de operaciones |
| **Workstation** | Master Data | Estaciones de trabajo |
| **Workstation Type** | Master Data | Tipos de estación |
| **Routing** | Master Data | Secuencia de operaciones |
| **BOM Creator** | Submittable | Creador visual de BOMs |
| **Plant Floor** | View | Vista de piso de planta |
| **Downtime Entry** | Document | Registro de tiempo muerto |
| **Blanket Order** | Submittable | Orden marco |

#### Funciones de Manufactura

| Función | Descripción | Relevancia Médica |
|---|---|---|
| **BOM Multi-nivel** | BOMs anidadas | ⭐ CRÍTICO |
| **Operaciones con Tiempos** | Tiempo estándar por operación | Importante |
| **Job Cards** | Control a nivel operación | ⭐ CRÍTICO (DHR) |
| **Registro de Tiempos** | Clock-in/clock-out | Importante |
| **Material Consumption** | Consumo real vs estándar | ⭐ CRÍTICO |
| **Scrap Tracking** | Material de desperdicio | Importante |
| **Production Plan** | Planificación por SO/MR | Importante |
| **Sub-Assembly** | Producción de sub-ensambles | ⭐ CRÍTICO |
| **Workstation Scheduling** | Capacidad de estaciones | Útil |
| **Downtime Tracking** | Registro de paros | Útil |
| **BOM Costing** | Costeo automático | Importante |
| **Multi-Level BOM** | Explosión de materiales | ⭐ CRÍTICO |

#### Flujo de Manufactura

```
Sales Order (opcional)
    │
    ▼
Production Plan ──→ Material Request ──→ Purchase Order
    │
    ▼
Work Order ──→ Stock Entry (Material Transfer for Manufacture)
    │
    ├──→ Job Card 1 (Operación 1) ──→ Time Log
    ├──→ Job Card 2 (Operación 2) ──→ Time Log
    └──→ Job Card N (Operación N) ──→ Time Log
    │
    ▼
Stock Entry (Manufacture) ──→ Finished Goods
    │
    ▼
Quality Inspection (si requerida)
    │
    ▼
Delivery Note ──→ Sales Invoice
```

---

### 3.3 Quality Management (Calidad)
**Propósito:** Gestión de calidad con inspecciones, acciones y objetivos.

#### DocTypes Principales

| DocType | Tipo | Descripción |
|---|---|---|
| **Quality Inspection** | Submittable | Inspección con parámetros |
| **Quality Inspection Template** | Master Data | Plantilla de inspección |
| **Quality Inspection Parameter** | Master Data | Parámetros (ej: pH, dimensión) |
| **Quality Inspection Parameter Group** | Master Data | Grupos de parámetros |
| **Quality Inspection Reading** | Child Table | Lecturas/mediciones |
| **Quality Action** | Document | Acciones correctivas/preventivas |
| **Quality Feedback** | Document | Retroalimentación de calidad |
| **Quality Goal** | Document | Objetivos de calidad |
| **Quality Meeting** | Document | Reuniones de calidad |
| **Quality Procedure** | Document | Procedimientos documentados |
| **Quality Review** | Document | Revisiones de calidad |
| **Non Conformance** | Document | No conformidades |

#### Funciones de Calidad

| Función | Descripción | Estado | Brecha para Médico |
|---|---|---|---|
| Inspección con parámetros | Valores numéricos con rangos | ✅ Funcional | Falta firma electrónica |
| Inspección por lote | Vinculada a batch_no | ✅ Funcional | OK |
| Templates reutilizables | Plantillas de inspección | ✅ Funcional | OK |
| Resultado Accept/Reject | Aprobación de inspección | ✅ Funcional | Falta workflow de aprobación |
| Non Conformance | Registro de NC | ✅ Funcional | Falta CAPA completo |
| Quality Action | Acciones correctivas | ✅ Básico | Falta seguimiento ISO |
| Quality Goals | Objetivos medibles | ✅ Básico | OK |
| Quality Procedures | Documentos de proceso | ✅ Básico | Falta control de versiones |
| **CAPA** | Acciones Correctivas y Preventivas | ❌ No existe | **BRECHA CRÍTICA** |
| **DHR** | Device History Record | ❌ No existe | **BRECHA CRÍTICA** |
| **Electronic Signatures** | 21 CFR Part 11 | ❌ No existe | **BRECHA CRÍTICA** |
| **Audit Trail Inmutable** | Historial no editable | ⚠️ Parcial | **BRECHA IMPORTANTE** |
| **Calibración de equipos** | Control de instrumentos | ❌ No existe | Brecha |
| **Control de cambios** | Change Control | ❌ No existe | Brecha |

---

### 3.4 Buying (Compras)
**Propósito:** Ciclo completo de compras.

#### Flujo de Compras

```
Material Request (solicitud)
    │
    ▼
Request for Quotation (cotización a proveedores)
    │
    ▼
Supplier Quotation (respuesta del proveedor)
    │
    ▼
Purchase Order (orden de compra)
    │
    ▼
Purchase Receipt (recepción) ──→ Quality Inspection
    │
    ▼
Purchase Invoice (factura) ──→ Payment Entry (pago)
```

#### DocTypes de Compras

| DocType | Descripción |
|---|---|
| Supplier | Proveedores |
| Purchase Order | Orden de compra |
| Request for Quotation | Solicitud de cotización |
| Supplier Quotation | Cotización del proveedor |
| Supplier Scorecard | Evaluación de proveedores |
| Buying Settings | Configuración del módulo |

---

### 3.5 Selling (Ventas)
**Propósito:** Ciclo completo de ventas.

#### Flujo de Ventas

```
Lead (prospecto) ──→ Opportunity (oportunidad)
    │
    ▼
Quotation (cotización)
    │
    ▼
Sales Order (pedido)
    │
    ├──→ Delivery Note (entrega) ──→ Sales Invoice (factura)
    └──→ Work Order (si se manufactura bajo pedido)
```

#### DocTypes de Ventas

| DocType | Descripción |
|---|---|
| Customer | Clientes |
| Quotation | Cotizaciones |
| Sales Order | Pedidos |
| Delivery Note | Notas de entrega |
| Sales Invoice | Facturas |
| Product Bundle | Paquetes de productos |
| Installation Note | Notas de instalación |

---

### 3.6 Accounts (Contabilidad)
**Propósito:** Contabilidad financiera completa.

#### Funciones Contables

| Función | DocTypes | Descripción |
|---|---|---|
| Plan de Cuentas | Account | Estructura de árbol |
| Asientos | GL Entry, Journal Entry | Partida doble |
| Pagos | Payment Entry | Cobros y pagos |
| Facturación | Sales/Purchase Invoice | Facturación completa |
| Centros de Costo | Cost Center | Estructura jerárquica |
| Presupuestos | Budget | Control presupuestal |
| Años Fiscales | Fiscal Year | Períodos contables |
| Impuestos | Tax Rule, Tax Category | Reglas tributarias |
| Conciliación Bancaria | Bank Transaction | Conciliación automática |
| POS | POS Invoice, POS Profile | Punto de venta |
| Activos Fijos | Asset, Depreciation Schedule | Depreciación |

---

### 3.7 CRM
**Propósito:** Gestión de relaciones con clientes.

| DocType | Descripción |
|---|---|
| Lead | Prospectos |
| Opportunity | Oportunidades de venta |
| Appointment | Citas |
| Campaign | Campañas de marketing |
| Contract | Contratos |
| Prospect | Empresas prospecto |
| Email Campaign | Campañas por email |

---

### 3.8 Projects (Proyectos)
**Propósito:** Gestión de proyectos y tareas.

| DocType | Descripción |
|---|---|
| Project | Proyectos |
| Task | Tareas con dependencias |
| Timesheet | Hojas de tiempo |
| Activity Type | Tipos de actividad |
| Project Template | Plantillas de proyecto |

---

### 3.9 Support (Soporte)
**Propósito:** Tickets de soporte y SLAs.

| DocType | Descripción |
|---|---|
| Issue | Tickets de soporte |
| Service Level Agreement | SLAs |
| Warranty Claim | Reclamos de garantía |

---

### 3.10 Maintenance (Mantenimiento)
**Propósito:** Programación de mantenimiento preventivo.

| DocType | Descripción |
|---|---|
| Maintenance Schedule | Programa de mantenimiento |
| Maintenance Visit | Visitas de mantenimiento |

---

### 3.11 Assets (Activos Fijos)
**Propósito:** Gestión completa del ciclo de vida de activos.

| DocType | Descripción |
|---|---|
| Asset | Activos fijos |
| Asset Category | Categorías |
| Asset Depreciation Schedule | Depreciación |
| Asset Maintenance | Mantenimiento de activos |
| Asset Movement | Movimientos de activos |
| Asset Repair | Reparaciones |
| Location | Ubicaciones físicas |

---

### 3.12 Subcontracting (Maquila)
**Propósito:** Gestión de subcontratación/maquila.

| DocType | Descripción |
|---|---|
| Subcontracting Order | Orden de maquila |
| Subcontracting Receipt | Recepción de maquila |
| Subcontracting BOM | BOM para maquila |

---

### 3.13 Otros Módulos ERPNext

| Módulo | Descripción | Relevancia |
|---|---|---|
| Portal | Portal web para clientes/proveedores | Media |
| Regional | Configuraciones por país (impuestos) | Media |
| Telephony | Integración telefónica | Baja |
| EDI | Intercambio electrónico de datos | Baja |
| Bulk Transaction | Transacciones masivas | Baja |
| ERPNext Integrations | Plaid (bancaria) | Baja |

---

## 4. Formatos de Impresión

| Formato | DocType | Tipo |
|---|---|---|
| Dunning Letter | Dunning | Jinja |
| Credit Note | Journal Entry | Jinja |
| Cheque Printing Format | Journal Entry | Jinja |
| Payment Receipt Voucher | Journal Entry | Jinja |
| Journal Auditing Voucher | Journal Entry | Jinja |
| Bank and Cash Payment Voucher | Payment Entry | Jinja |
| Pick List | Pick List | Jinja |
| POS Invoice | POS Invoice | Jinja |
| Return POS Invoice | POS Invoice | Jinja |
| Purchase eInvoice | Purchase Invoice | Jinja |
| Purchase Auditing Voucher | Purchase Invoice | Jinja |
| Drop Shipping Format | Purchase Order | Jinja |
| Purchase Receipt Serial/Batch | Purchase Receipt | Jinja |
| Tax Invoice | Sales Invoice | Jinja |
| Sales Invoice Print | Sales Invoice | Jinja |
| Detailed Tax Invoice | Sales Invoice | Jinja |
| Sales Invoice Return | Sales Invoice | Jinja |
| Sales Auditing Voucher | Sales Invoice | Jinja |
| Simplified Tax Invoice | Sales Invoice | Jinja |
| IRS 1099 Form | Supplier | Custom/Jinja |

> **Para el sistema nuevo:** Se necesitan formatos adicionales:
> - Certificado de Conformidad
> - Etiqueta de producto con UDI/GTIN
> - Reporte de inspección de calidad
> - Device History Record (DHR)
> - Orden de trabajo con instrucciones
> - Certificado de análisis (CoA)

---

## 5. Notificaciones y Alertas

| Notificación | DocType | Evento | Estado |
|---|---|---|---|
| Material Request Receipt | Material Request | Value Change | ✅ Activo |
| Notification for new fiscal year | Fiscal Year | New | ✅ Activo |

> **Para el sistema nuevo:** Se necesitan alertas adicionales:
> - Lote próximo a vencer
> - Inspección de calidad pendiente
> - Work Order retrasada
> - Material por debajo del punto de reorden
> - CAPA vencida
> - Calibración de equipo próxima
> - Aprobación de BOM pendiente

---

## 6. Análisis de Brechas para Manufactura Médica

### 6.1 Funciones que ERPNext SÍ tiene y son útiles

| Función | Módulo | Adecuación |
|---|---|---|
| Gestión de Items con lotes y series | Stock | ⭐ Excelente |
| BOM multinivel | Manufacturing | ⭐ Excelente |
| Órdenes de trabajo con operaciones | Manufacturing | ✅ Buena |
| Inspecciones de calidad | Quality/Stock | ✅ Buena (pero incompleta) |
| Trazabilidad de inventario | Stock | ✅ Buena |
| Ciclo completo de compras | Buying | ✅ Buena |
| Ciclo completo de ventas | Selling | ✅ Buena |
| Contabilidad integrada | Accounts | ✅ Buena |
| Gestión de activos | Assets | ✅ Buena |
| Sistema de permisos por rol | Core | ✅ Buena |
| Workflows configurables | Workflow | ✅ Buena (sin configurar) |
| Portal web | Website | ✅ Buena |

### 6.2 Funciones que ERPNext NO tiene (Brechas Críticas)

| Función Requerida | Norma | Prioridad | Impacto |
|---|---|---|---|
| **CAPA (Corrective & Preventive Action)** | ISO 13485 §8.5 | ⭐ CRÍTICA | Sin esto no hay certificación |
| **Device History Record (DHR)** | FDA 21 CFR 820.184 | ⭐ CRÍTICA | Requerimiento FDA |
| **Electronic Signatures** | 21 CFR Part 11 | ⭐ CRÍTICA | Requerimiento FDA |
| **Audit Trail Inmutable** | 21 CFR Part 11 | ⭐ CRÍTICA | Los cambios deben ser inalterables |
| **Control de Cambios (ECN/ECO)** | ISO 13485 §7.3.9 | ⭐ CRÍTICA | Control de modificaciones |
| **Validación de Procesos** | ISO 13485 §7.5.6 | Alta | IQ/OQ/PQ documentado |
| **Gestión de Riesgos** | ISO 14971 | Alta | Análisis de riesgo integrado |
| **Calibración de Equipos** | ISO 13485 §7.6 | Alta | Control metrológico |
| **Control de Documentos** | ISO 13485 §4.2.4 | Alta | Versiones + aprobaciones |
| **Capacitación Controlada** | ISO 13485 §6.2 | Media | Registro de formación |
| **Quejas/Vigilancia** | ISO 13485 §8.2.2 | Media | Seguimiento post-mercado |
| **Etiquetado UDI** | FDA UDI Rule | Media | Identificación única |
| **Evaluación de Proveedores ISO** | ISO 13485 §7.4.1 | Media | Calificación formal |

### 6.3 Funciones que ERPNext tiene pero son inadecuadas

| Función | Problema | Solución |
|---|---|---|
| Quality Inspection | Sin firma electrónica, sin workflow de aprobación | Rediseñar con 21 CFR Part 11 |
| Non Conformance | Muy básico, sin seguimiento CAPA | Integrar con CAPA completo |
| Version History | Editable, no inmutable | Audit trail con integridad criptográfica |
| Document Control | Sin control de versiones formal | Sistema de revisiones con aprobación |
| Supplier Scorecard | Solo puntaje, sin evaluación ISO | Evaluación formal con criterios ISO |

---

## 7. Cosas que NO gustan del ERPNext (Problemas Comunes)

### 7.1 Interfaz de Usuario

| Problema | Descripción |
|---|---|
| **UI genérica** | No está diseñada para manufactura médica |
| **Demasiados campos** | Formularios sobrecargados con campos innecesarios |
| **Navegación confusa** | 600+ DocTypes en los menús |
| **Sin interfaz de operario** | No hay vista simplificada para piso de planta |
| **Workspace limitados** | Personalización visual limitada |
| **Mobile deficiente** | La app móvil es básica |

### 7.2 Arquitectura

| Problema | Descripción |
|---|---|
| **Monolítico** | Todo está acoplado, no se puede usar solo manufactura |
| **~700 tablas** | Para usar 30, se cargan 700 |
| **Actualizaciones riesgosas** | `bench update` puede romper customizaciones |
| **Patches al core** | Cambios directos en Frappe se pierden |
| **Performance** | Lento con volúmenes altos |
| **Sin API GraphQL** | Solo REST API |

### 7.3 Funcionalidad

| Problema | Descripción |
|---|---|
| **Sin CAPA** | Crítico para manufactura médica |
| **Sin DHR** | Crítico para FDA |
| **Sin firma electrónica** | Crítico para 21 CFR Part 11 |
| **Calidad básica** | Inspecciones sin flujos de aprobación |
| **Sin MES** | No hay Manufacturing Execution System real |
| **Sin SPC** | No hay Statistical Process Control |
| **Job Cards limitados** | Sin instrucciones de trabajo detalladas |

---

## 8. Resumen Ejecutivo

### Lo que se conserva del ERPNext

1. **Modelo de datos para inventario** (Item, Batch, Serial No, Warehouse)
2. **Estructura de BOM** (multinivel, con operaciones)
3. **Ciclo de compras** (RFQ → PO → Receipt → Invoice)
4. **Ciclo de ventas** (Quotation → SO → DN → Invoice)
5. **Contabilidad** (Plan de cuentas, GL, pagos)
6. **Concepto de DocType** (metadata-driven, pero mejorado)
7. **Sistema de permisos por rol** (mejorado con granularidad)
8. **Workflows** (mejorados con firma electrónica)

### Lo que se reemplaza completamente

1. **Framework Frappe** → Framework moderno personalizado
2. **Interfaz de usuario** → UI/UX diseñada para manufactura médica
3. **Sistema de calidad** → Módulo completo ISO 13485
4. **Trazabilidad** → DHR + UDI + audit trail inmutable
5. **Firma electrónica** → 21 CFR Part 11 nativo
6. **Job Cards** → MES con instrucciones de trabajo
7. **Reporting** → Dashboards ejecutivos personalizados
8. **Mobile** → App nativa para operarios

### Módulos del Sistema Nuevo (Propuestos)

| # | Módulo | Basado en | Prioridad |
|---|---|---|---|
| 1 | **Core / Framework** | Frappe (reescrito) | P0 |
| 2 | **Usuarios y Permisos** | Frappe Core | P0 |
| 3 | **Items y Maestros** | ERPNext Stock | P0 |
| 4 | **BOM / Ingeniería** | ERPNext Manufacturing | P0 |
| 5 | **Manufactura (MES)** | ERPNext Manufacturing | P0 |
| 6 | **Calidad ISO 13485** | Nuevo | P0 |
| 7 | **CAPA** | Nuevo | P0 |
| 8 | **DHR (Device History Record)** | Nuevo | P0 |
| 9 | **Firma Electrónica** | Nuevo (21 CFR Part 11) | P0 |
| 10 | **Inventario** | ERPNext Stock | P1 |
| 11 | **Compras** | ERPNext Buying | P1 |
| 12 | **Ventas** | ERPNext Selling | P1 |
| 13 | **Contabilidad** | ERPNext Accounts | P1 |
| 14 | **Control de Documentos** | Nuevo (ISO 13485 §4.2.4) | P1 |
| 15 | **Calibración** | Nuevo (ISO 13485 §7.6) | P2 |
| 16 | **Capacitación** | Nuevo (ISO 13485 §6.2) | P2 |
| 17 | **Gestión de Riesgos** | Nuevo (ISO 14971) | P2 |
| 18 | **Portal de Clientes** | Frappe Website | P2 |
| 19 | **Reportes / BI** | Nuevo | P2 |
| 20 | **RRHH** | ERPNext Setup | P3 |
