# Auditoría de Base de Datos - KDMedical ERPNext

## 1. Resumen de la Base de Datos

| Propiedad | Valor |
|---|---|
| **Motor** | MariaDB (InnoDB) |
| **Nombre BD** | `_dce9e7267f874cda` |
| **Usuario BD** | `_dce9e7267f874cda` |
| **Tamaño total** | 45.05 MB |
| **Total de tablas** | 700 |
| **Total DocTypes** | 769 |
| **Encoding** | UTF-8 (utf8mb4) |

> **Nota importante:** El nombre de la base de datos es un hash generado automáticamente por Frappe al crear el site. En un sistema personalizado, se debería usar un nombre descriptivo.

---

## 2. Arquitectura de Datos de Frappe/ERPNext

### 2.1 Modelo de Datos Fundamental

Frappe usa un modelo **metadata-driven** donde todo gira alrededor del concepto de **DocType**:

```
DocType (Definición) ──→ tabDocType (metadata)
    │                     tabDocField (campos)
    │                     tabDocPerm (permisos)
    │
    └──→ tab{DocType} (tabla de datos reales)
```

**Convención de nombres de tablas:**
- Todas las tablas de datos usan el prefijo `tab` + nombre del DocType
- Ejemplo: DocType "Item" → tabla `tabItem`
- Tablas del sistema: `__Auth`, `__global_search`, `__UserSettings`
- Secuencias: `*_id_seq` (para auto-incremento de ciertos DocTypes)

### 2.2 Columnas Estándar (Presentes en TODAS las tablas)

Cada tabla creada por Frappe incluye automáticamente estas columnas:

| Columna | Tipo | Descripción |
|---|---|---|
| `name` | varchar(140/255) | **Clave primaria** (NO es autoincrement, es un string) |
| `creation` | datetime(6) | Fecha/hora de creación (microsegundos) |
| `modified` | datetime(6) | Última modificación |
| `modified_by` | varchar(140) | Email del último usuario que modificó |
| `owner` | varchar(140) | Email del creador |
| `docstatus` | int(1) | **Estado del documento:** 0=Borrador, 1=Enviado, 2=Cancelado |
| `idx` | int(8) | Índice de ordenamiento (para child tables) |
| `_user_tags` | text | Tags del usuario (JSON) |
| `_comments` | text | Comentarios (JSON) |
| `_assign` | text | Asignaciones (JSON) |
| `_liked_by` | text | Likes (JSON) |

> **Punto crítico para el sistema nuevo:** El campo `name` como VARCHAR primary key en vez de INTEGER autoincrement tiene implicaciones de rendimiento. En un sistema personalizado, se recomienda evaluar el uso de IDs numéricos.

### 2.3 Tipos de DocType y Cómo Almacenan Datos

| Tipo | Tabla Propia | Tabla Padre | Descripción |
|---|---|---|---|
| **Document** | `tab{Name}` | - | Documento independiente con su propia tabla |
| **Child Table** | `tab{Name}` | Referencia vía `parent`, `parentfield`, `parenttype` | Filas de un documento padre |
| **Single** | NO | `tabSingles` | Configuraciones globales (1 sola instancia) |
| **Virtual** | NO | - | Sin persistencia, calculado en runtime |

**Child Tables** tienen 3 columnas adicionales:
- `parent` → name del documento padre
- `parentfield` → nombre del campo en el padre
- `parenttype` → DocType del padre

**Singles** almacenan todo en `tabSingles` como pares clave-valor:
```
doctype | field    | value
--------|----------|------
Stock Settings | auto_indent | 1
```

### 2.4 Sistema de Naming (Nomenclatura)

Frappe genera el `name` (primary key) de varias formas:

| Método | Ejemplo | Uso |
|---|---|---|
| **Naming Series** | `SO-2024-00001` | Documentos transaccionales |
| **autoname = hash** | `a1b2c3d4e5` | Registros internos |
| **autoname = field:fieldname** | Valor del campo | Items, Clientes |
| **autoname = prompt** | El usuario lo ingresa | Warehouses |
| **autoname = format:...** | Formato personalizado | Especiales |

---

## 3. Las 30 Tablas Más Grandes (por filas)

| Tabla | Filas | Tamaño |
|---|---|---|
| tabDocField | 13,540 | 11.58 MB |
| tabSingles | 1,013 | 0.20 MB |
| tabDocPerm | 938 | 0.31 MB |
| tabDocType | 696 | 0.44 MB |
| tabPatch Log | 677 | 0.22 MB |
| tabHas Role | 648 | 0.19 MB |
| tabWorkspace Link | 613 | 0.27 MB |
| tabBlock Module | 347 | 0.13 MB |
| tabCountry | 250 | 0.09 MB |
| tabUOM | 239 | 0.08 MB |
| tabUOM Conversion Factor | 235 | 0.08 MB |
| tabReport | 189 | 0.14 MB |
| tabAccount | 163 | 0.20 MB |
| tabComment | 159 | 0.09 MB |
| tabWeb Template Field | 153 | 0.08 MB |
| tabCurrency | 149 | 0.08 MB |
| tabDeleted Document | 122 | 0.08 MB |
| tabForm Tour Step | 110 | 0.08 MB |
| tabWorkspace Shortcut | 110 | 0.06 MB |
| tabScheduled Job Log | 105 | 0.06 MB |

> **Observación:** Las tablas más grandes son de metadata (DocField, DocPerm, DocType), no de datos transaccionales. Esto indica que el sistema está en estado inicial con poca carga de datos reales.

---

## 4. Tablas Agrupadas por Área Funcional

### 4.1 Tablas del Framework Frappe (Infraestructura)

| Categoría | Tablas | Propósito |
|---|---|---|
| **Metadata** | tabDocType, tabDocField, tabDocPerm | Definición de esquemas |
| **Usuarios** | tabUser, tabRole, tabHas Role, tabUser Permission | Control de acceso |
| **Sistema** | tabSingles, tabDefaultValue, tabSessions | Configuración global |
| **Archivos** | tabFile | Almacenamiento de archivos adjuntos |
| **Comunicación** | tabCommunication, tabComment, tabEmail Queue | Mensajería |
| **Automatización** | tabScheduled Job Type, tabScheduled Job Log | Tareas programadas |
| **Auditoría** | tabVersion, tabActivity Log, tabView Log | Historial de cambios |
| **Workflow** | tabWorkflow, tabWorkflow State, tabWorkflow Transition | Flujos de trabajo |
| **Website** | tabWeb Page, tabWeb Form, tabBlog Post | Portal web |

### 4.2 Tablas de ERPNext (Negocio)

#### Inventario/Stock (20+ tablas)
```
tabItem                    → Productos/materias primas
├── tabItem Default        → Configuraciones por defecto del item
├── tabItem Barcode        → Códigos de barra
├── tabItem Attribute      → Atributos para variantes
├── tabItem Price          → Precios por lista
├── tabItem Reorder        → Niveles de reorden
├── tabItem Supplier       → Proveedores del item
└── tabItem Tax            → Impuestos aplicables

tabWarehouse               → Almacenes
tabBatch                   → Lotes de producción
tabSerial No               → Números de serie
tabBin                     → Stock actual por warehouse/item
tabStock Entry             → Movimientos de inventario
├── tabStock Entry Detail  → Líneas del movimiento
tabStock Ledger Entry      → Ledger de inventario (histórico)
tabStock Reconciliation    → Ajustes de inventario
```

#### Manufactura (15+ tablas)
```
tabBOM                     → Lista de Materiales (Bill of Materials)
├── tabBOM Item            → Componentes de la BOM
├── tabBOM Operation       → Operaciones de la BOM
├── tabBOM Scrap Item      → Material de scrap
tabWork Order              → Órdenes de Trabajo
├── tabWork Order Item     → Items de la orden
├── tabWork Order Operation → Operaciones de la orden
tabJob Card                → Tarjetas de trabajo (por operación)
├── tabJob Card Time Log   → Registro de tiempo
├── tabJob Card Item       → Items consumidos
tabOperation               → Catálogo de operaciones
tabWorkstation             → Estaciones de trabajo
tabRouting                 → Ruteos de manufactura
tabProduction Plan         → Planes de producción
tabPlant Floor             → Piso de planta (visual)
```

#### Compras (10+ tablas)
```
tabSupplier                → Proveedores
tabPurchase Order          → Órdenes de Compra
├── tabPurchase Order Item → Líneas de la OC
tabPurchase Receipt        → Recepción de mercancía
├── tabPurchase Receipt Item
tabPurchase Invoice        → Factura de compra
├── tabPurchase Invoice Item
tabRequest for Quotation   → Solicitud de cotización
tabSupplier Quotation      → Cotización del proveedor
tabMaterial Request        → Solicitud de material
```

#### Ventas (10+ tablas)
```
tabCustomer                → Clientes
tabQuotation               → Cotizaciones
├── tabQuotation Item
tabSales Order             → Órdenes de Venta
├── tabSales Order Item
tabDelivery Note           → Nota de entrega
├── tabDelivery Note Item
tabSales Invoice           → Factura de venta
├── tabSales Invoice Item
```

#### Contabilidad (20+ tablas)
```
tabAccount                 → Plan de cuentas (árbol)
tabGL Entry                → Asientos contables (ledger)
tabJournal Entry           → Pólizas contables
tabPayment Entry           → Pagos
tabPayment Ledger Entry    → Ledger de pagos
tabFiscal Year             → Años fiscales
tabCost Center             → Centros de costo (árbol)
tabBudget                  → Presupuestos
```

#### Calidad (15+ tablas)
```
tabQuality Inspection      → Inspecciones de calidad
├── tabQuality Inspection Reading → Lecturas
tabQuality Inspection Template → Plantillas de inspección
tabQuality Inspection Parameter → Parámetros
tabQuality Inspection Parameter Group → Grupos
tabQuality Action          → Acciones de calidad
tabQuality Feedback        → Retroalimentación
tabQuality Goal            → Objetivos de calidad
tabQuality Meeting         → Reuniones de calidad
tabQuality Procedure       → Procedimientos
tabQuality Review          → Revisiones
tabNon Conformance         → No conformidades
```

---

## 5. Estructura Detallada de Tablas Clave

### 5.1 tabItem (Productos)

Columnas más relevantes para manufactura médica:

| Columna | Tipo | Descripción |
|---|---|---|
| name | varchar(140) | PK - Código del item |
| item_code | varchar(140) | Código del producto |
| item_name | varchar(140) | Nombre del producto |
| item_group | varchar(140) | Link → Item Group |
| stock_uom | varchar(140) | Unidad de medida base |
| has_batch_no | int(1) | ¿Usa lotes? (CRÍTICO para médico) |
| has_serial_no | int(1) | ¿Usa números de serie? |
| has_expiry_date | int(1) | ¿Tiene fecha de expiración? |
| shelf_life_in_days | int(11) | Vida útil en días |
| is_stock_item | int(1) | ¿Es item de inventario? |
| include_item_in_manufacturing | int(1) | ¿Se usa en manufactura? |
| default_bom | varchar(140) | Link → BOM por defecto |
| inspection_required_before_purchase | int(1) | Inspección antes de compra |
| inspection_required_before_delivery | int(1) | Inspección antes de entrega |
| quality_inspection_template | varchar(140) | Link → Plantilla QI |
| is_purchase_item | int(1) | ¿Se compra? |
| is_sales_item | int(1) | ¿Se vende? |

### 5.2 tabBOM (Lista de Materiales)

| Columna | Tipo | Descripción |
|---|---|---|
| name | varchar(140) | PK (ej: BOM-ITEM-001) |
| item | varchar(140) | Link → Item |
| quantity | decimal(21,9) | Cantidad producida |
| is_active | int(1) | ¿BOM activa? |
| is_default | int(1) | ¿Es la BOM por defecto? |
| docstatus | int(1) | 0=Borrador, 1=Enviada |
| with_operations | int(1) | ¿Incluye operaciones? |
| company | varchar(140) | Link → Company |

### 5.3 tabWork Order (Orden de Trabajo)

| Columna | Tipo | Descripción |
|---|---|---|
| name | varchar(140) | PK (ej: MFG-WO-2024-001) |
| production_item | varchar(140) | Link → Item a producir |
| bom_no | varchar(140) | Link → BOM |
| qty | decimal(21,9) | Cantidad a producir |
| produced_qty | decimal(21,9) | Cantidad producida |
| status | varchar(140) | Not Started/In Process/Completed/Stopped |
| sales_order | varchar(140) | Link → Sales Order |
| fg_warehouse | varchar(140) | Almacén de producto terminado |
| wip_warehouse | varchar(140) | Almacén WIP |

### 5.4 tabQuality Inspection (Inspección de Calidad)

| Columna | Tipo | Descripción |
|---|---|---|
| name | varchar(140) | PK |
| inspection_type | varchar(140) | Incoming/Outgoing/In Process |
| reference_type | varchar(140) | Purchase Receipt/Delivery Note/Stock Entry |
| reference_name | varchar(140) | Link al documento de referencia |
| item_code | varchar(140) | Link → Item |
| batch_no | varchar(140) | Link → Batch |
| status | varchar(140) | Accepted/Rejected |
| inspected_by | varchar(140) | Link → User |
| quality_inspection_template | varchar(140) | Link → Template |

---

## 6. Sistema de Relaciones (Links)

Frappe NO usa foreign keys de MySQL. Las relaciones se manejan a nivel de aplicación:

### 6.1 Patrón de Relaciones

```
Tipo "Link": Campo que referencia otro DocType
  → Se almacena como VARCHAR con el 'name' del registro destino
  → NO hay constraint de integridad referencial en la BD
  → La validación se hace en el ORM de Python

Tipo "Dynamic Link": Referencia polimórfica
  → Un campo tiene el DocType destino
  → Otro campo tiene el name del registro
  → Ejemplo: party_type = "Customer", party = "CUST-001"
```

### 6.2 Relaciones Clave del Sistema

```
Sales Order → Customer, Sales Order Item → Item
Purchase Order → Supplier, Purchase Order Item → Item
Work Order → BOM → Item
Stock Entry → Warehouse, Stock Entry Detail → Item
Quality Inspection → Item, Batch, Purchase Receipt/Delivery Note
Payment Entry → Customer/Supplier (Dynamic Link)
GL Entry → Account, Cost Center
Job Card → Work Order, Workstation, Operation
```

### 6.3 Implicaciones para Sistema Nuevo

> **RIESGO CRÍTICO:** La ausencia de foreign keys a nivel de base de datos significa que:
> 1. Se pueden crear registros huérfanos si se manipula la BD directamente
> 2. No hay cascade delete automático
> 3. La integridad depende 100% del ORM de Frappe
> 4. En un sistema personalizado, se DEBEN implementar foreign keys reales

---

## 7. Almacenamiento Especial

### 7.1 Singles (Configuraciones Globales)

Tabla `tabSingles` almacena 1,013 registros de configuración:
- Stock Settings, Manufacturing Settings, Selling Settings
- Accounts Settings, Buying Settings
- System Settings, etc.

### 7.2 Archivos Adjuntos

- Almacenados en `tabFile` con referencia al DocType/name
- Archivos físicos en `sites/erp.localhost/private/files/` o `public/files/`

### 7.3 Historial de Cambios (Versioning)

- `tabVersion`: 53 registros de historial
- Almacena diff JSON del antes/después de cada cambio
- `track_changes = 1` en el DocType habilita este tracking

### 7.4 Campos Personalizados

| DocType Extendido | Campos Custom |
|---|---|
| Print Settings | 3 |
| Address | 2 |
| Contact | 1 |
| Email Account | 1 |
| Communication | 1 |

---

## 8. Trabajos Programados (89 jobs)

### Frecuencias

| Frecuencia | Cantidad | Ejemplos |
|---|---|---|
| All (cada request) | 4 | Sync calendar, flush monitor |
| Cron | 11 | Pull emails, sync global search |
| Daily | 3 | Send digests, trigger alerts |
| Daily Maintenance | 31 | Auto-create fiscal year, reorder items, depreciation |

### Jobs Críticos para Manufactura

- `bom_update_tool.auto_update_latest_price_in_all_boms` - Actualiza costos en BOMs
- `reorder_item.reorder_item` - Genera Material Requests automáticos
- `serial_no.update_maintenance_status` - Actualiza estado de números de serie
- `quality_review.review` - Revisa objetivos de calidad
- `asset.update_maintenance_status` - Actualiza estado de mantenimiento de activos

---

## 9. Recomendaciones para el Sistema Nuevo

### 9.1 Base de Datos

| Aspecto | ERPNext Actual | Recomendación |
|---|---|---|
| Primary Keys | VARCHAR (strings) | INTEGER autoincrement + UUID |
| Foreign Keys | Ninguna (a nivel BD) | Implementar FK reales con constraints |
| Índices | Básicos por Frappe | Índices compuestos optimizados |
| Naming | Hash o Series | Naming series personalizado + ID numérico |
| Engine | InnoDB | InnoDB (mantener) |
| Encoding | utf8mb4 | utf8mb4 (mantener) |

### 9.2 Esquema

1. **Separar metadata de datos**: No mezclar definiciones de esquema con datos en la misma BD
2. **Normalización**: Muchos campos JSON en TEXT (tags, comments, assign) deberían ser tablas propias
3. **Auditoría nativa**: Usar triggers de BD para audit trail, no solo a nivel de aplicación
4. **Particionamiento**: Para tablas de alto volumen (GL Entry, Stock Ledger Entry)
5. **Vistas materializadas**: Para reportes frecuentes

### 9.3 Datos a Migrar

| Prioridad | Datos | Tablas |
|---|---|---|
| Alta | Items, BOMs, Warehouses | tabItem, tabBOM, tabWarehouse |
| Alta | Clientes, Proveedores | tabCustomer, tabSupplier |
| Alta | Plan de cuentas | tabAccount |
| Media | Templates de calidad | tabQuality Inspection Template |
| Media | Configuraciones | tabSingles (selectivo) |
| Baja | Datos transaccionales | Stock Entries, Orders, Invoices |

---

## 10. Diagrama Entidad-Relación (Flujo Principal de Manufactura)

```
Customer ──→ Sales Order ──→ Work Order ──→ Job Card
                │                │              │
                ▼                ▼              ▼
           Sales Invoice    BOM ──→ Item    Workstation
                │           │ │
                ▼           │ ▼
           Payment Entry    │ BOM Item ──→ Item (componente)
                            │
                            ▼
                      BOM Operation ──→ Operation
                            │
                            ▼
Purchase Order ◄── Material Request ◄── Production Plan
    │
    ▼
Purchase Receipt ──→ Stock Entry (Material Receipt)
    │                     │
    ▼                     ▼
Quality Inspection    Stock Ledger Entry ──→ Bin (stock actual)
    │
    ▼
Batch / Serial No

Delivery Note ──→ Stock Entry (Material Issue)
```
