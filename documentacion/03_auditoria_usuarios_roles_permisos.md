# Auditoría de Usuarios, Roles y Permisos - KDMedical ERPNext

## 1. Resumen del Sistema de Permisos

ERPNext/Frappe implementa un sistema de permisos basado en **Roles** con múltiples capas:

```
Usuario (User)
  └── tiene → Roles (Has Role) [N roles por usuario]
        └── cada Rol tiene → DocPerm [permisos por DocType]
              └── cada DocPerm define → Leer/Escribir/Crear/Enviar/Cancelar/Eliminar/Enmendar

+ User Permissions (restricciones adicionales por registro específico)
+ Role Profile (agrupación de roles para asignación rápida)
+ Module Profile (acceso a módulos por usuario)
+ Block Module (bloqueo de módulos por usuario)
```

---

## 2. Usuarios del Sistema

### 2.1 Listado Completo

| Email | Nombre | Tipo | Estado | Descripción Funcional |
|---|---|---|---|---|
| `Administrator` | Administrator | System User | ✅ Activo | Super usuario con todos los permisos |
| `almacen@kdmedical.test` | Isabel Moreno | System User | ✅ Activo | Encargada de almacén/inventario |
| `calidad.insp@kdmedical.test` | Pedro Ramírez | System User | ✅ Activo | Inspector de calidad |
| `calidad.jefe@kdmedical.test` | María Fernández | System User | ✅ Activo | Jefa de calidad |
| `compras@kdmedical.test` | Laura García | System User | ✅ Activo | Encargada de compras |
| `contabilidad@kdmedical.test` | Fernando Ruiz | System User | ✅ Activo | Contador |
| `gerente.prod@kdmedical.test` | Carlos Méndez | System User | ✅ Activo | Gerente de producción |
| `Guest` | Guest | Website User | ✅ Activo | Usuario anónimo del portal web |
| `ingenieria@kdmedical.test` | Alejandro Vega | System User | ✅ Activo | Ingeniero (Items + Manufactura) |
| `operario1@kdmedical.test` | Ana López | System User | ✅ Activo | Operaria de manufactura |
| `operario2@kdmedical.test` | Roberto Sánchez | System User | ✅ Activo | Operario de manufactura |
| `rrhh@kdmedical.test` | Patricia Herrera | System User | ✅ Activo | Recursos Humanos |
| `ventas@kdmedical.test` | Diego Torres | System User | ✅ Activo | Encargado de ventas |

### 2.2 Tipos de Usuario

| Tipo | Descripción | Acceso |
|---|---|---|
| **System User** | Usuarios internos del sistema | Acceso completo a Desk (backend) |
| **Website User** | Usuarios del portal web | Solo portal público, sin Desk |

> **Para el sistema nuevo:** Considerar agregar tipos como: `API User`, `Mobile User`, `Auditor Externo`, `Cliente Portal`.

---

## 3. Roles del Sistema

### 3.1 Todos los Roles (51 roles)

#### Roles Administrativos
| Rol | Estado | Descripción |
|---|---|---|
| Administrator | ✅ | Super usuario, acceso total |
| System Manager | ✅ | Gestión del sistema, configuración |
| All | ✅ | Permisos básicos para todos |
| Guest | ✅ | Acceso anónimo mínimo |
| Desk User | ✅ | Acceso básico al escritorio |

#### Roles de Manufactura
| Rol | Estado | Descripción |
|---|---|---|
| Manufacturing Manager | ✅ | Gestión completa de manufactura |
| Manufacturing User | ✅ | Operaciones de manufactura |
| Item Manager | ✅ | Gestión de productos/items |

#### Roles de Calidad
| Rol | Estado | Descripción |
|---|---|---|
| Quality Manager | ✅ | Gestión completa de calidad |
| Quality Inspector | ✅ | Inspecciones de calidad |

#### Roles de Inventario
| Rol | Estado | Descripción |
|---|---|---|
| Stock Manager | ✅ | Gestión completa de inventario |
| Stock User | ✅ | Operaciones de inventario |

#### Roles de Compras
| Rol | Estado | Descripción |
|---|---|---|
| Purchase Manager | ✅ | Gestión completa de compras |
| Purchase Master Manager | ✅ | Datos maestros de compras |
| Purchase User | ✅ | Operaciones de compras |

#### Roles de Ventas
| Rol | Estado | Descripción |
|---|---|---|
| Sales Manager | ✅ | Gestión completa de ventas |
| Sales Master Manager | ✅ | Datos maestros de ventas |
| Sales User | ✅ | Operaciones de ventas |

#### Roles de Contabilidad
| Rol | Estado | Descripción |
|---|---|---|
| Accounts Manager | ✅ | Gestión contable completa |
| Accounts User | ✅ | Operaciones contables |
| Auditor | ✅ | Solo lectura para auditoría |

#### Roles de Logística
| Rol | Estado | Descripción |
|---|---|---|
| Delivery Manager | ✅ | Gestión de entregas |
| Delivery User | ✅ | Operaciones de entrega |
| Fulfillment User | ✅ | Cumplimiento de pedidos |
| Fleet Manager | ✅ | Gestión de flota/vehículos |

#### Roles de RRHH
| Rol | Estado | Descripción |
|---|---|---|
| HR Manager | ✅ | Gestión completa de RRHH |
| HR User | ✅ | Operaciones de RRHH |
| Employee | ✅ | Empleado (autoservicio) |

#### Roles de Proyectos
| Rol | Estado | Descripción |
|---|---|---|
| Projects Manager | ✅ | Gestión de proyectos |
| Projects User | ✅ | Operaciones de proyectos |

#### Roles de Soporte
| Rol | Estado | Descripción |
|---|---|---|
| Support Team | ✅ | Equipo de soporte |

#### Roles de Mantenimiento
| Rol | Estado | Descripción |
|---|---|---|
| Maintenance Manager | ✅ | Gestión de mantenimiento |
| Maintenance User | ✅ | Operaciones de mantenimiento |

#### Roles de Sistema/Web
| Rol | Estado | Descripción |
|---|---|---|
| Website Manager | ✅ | Gestión del sitio web |
| Workspace Manager | ✅ | Gestión de workspaces |
| Dashboard Manager | ✅ | Gestión de dashboards |
| Newsletter Manager | ✅ | Gestión de newsletters |
| Blogger | ✅ | Publicación en blog |
| Report Manager | ✅ | Gestión de reportes |
| Script Manager | ✅ | Gestión de scripts |
| Translator | ✅ | Traducciones |
| Inbox User | ✅ | Acceso a bandeja de entrada |
| Knowledge Base Contributor | ✅ | Contribuir a KB |
| Knowledge Base Editor | ✅ | Editar KB |
| Prepared Report User | ✅ | Usar reportes preparados |
| Analytics | ✅ | Acceso a analíticas |

#### Roles de Portal
| Rol | Estado | Descripción |
|---|---|---|
| Customer | ✅ | Portal de cliente |
| Supplier | ✅ | Portal de proveedor |

#### Roles No Utilizados (de otros dominios)
| Rol | Estado | Descripción |
|---|---|---|
| Academics User | ✅ | Educación (no aplica) |
| Agriculture Manager | ✅ | Agricultura (no aplica) |
| Agriculture User | ✅ | Agricultura (no aplica) |

---

## 4. Roles Asignados por Usuario

### 4.1 Mapa Visual

```
┌─────────────────────────────────────────────────────────────────────┐
│                        MAPA DE ROLES POR USUARIO                    │
├──────────────────────┬──────────────────────────────────────────────┤
│ Administrator        │ TODOS los roles (47 roles)                  │
├──────────────────────┼──────────────────────────────────────────────┤
│ gerente.prod         │ Manufacturing Manager, Manufacturing User    │
│ (Carlos Méndez)      │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ ingenieria           │ Item Manager, Manufacturing Manager          │
│ (Alejandro Vega)     │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ operario1            │ Manufacturing User                           │
│ (Ana López)          │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ operario2            │ Manufacturing User                           │
│ (Roberto Sánchez)    │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ calidad.jefe         │ Quality Inspector, Quality Manager           │
│ (María Fernández)    │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ calidad.insp         │ Quality Inspector                            │
│ (Pedro Ramírez)      │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ almacen              │ Stock Manager, Stock User                    │
│ (Isabel Moreno)      │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ compras              │ Purchase Manager, Purchase User              │
│ (Laura García)       │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ ventas               │ Sales Manager, Sales User                    │
│ (Diego Torres)       │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ contabilidad         │ Accounts Manager, Accounts User              │
│ (Fernando Ruiz)      │                                              │
├──────────────────────┼──────────────────────────────────────────────┤
│ rrhh                 │ HR Manager, HR User                          │
│ (Patricia Herrera)   │                                              │
└──────────────────────┴──────────────────────────────────────────────┘
```

### 4.2 Análisis de Cobertura

| Área | Manager | User/Inspector | ¿Cubierto? |
|---|---|---|---|
| Manufactura | gerente.prod, ingenieria | operario1, operario2 | ✅ |
| Calidad | calidad.jefe | calidad.insp | ✅ |
| Inventario | almacen | almacen | ✅ |
| Compras | compras | compras | ✅ |
| Ventas | ventas | ventas | ✅ |
| Contabilidad | contabilidad | contabilidad | ✅ |
| RRHH | rrhh | rrhh | ✅ |
| Mantenimiento | ❌ Sin asignar | ❌ Sin asignar | ❌ |
| Proyectos | ❌ Sin asignar | ❌ Sin asignar | ❌ |
| Soporte | ❌ Sin asignar | ❌ Sin asignar | ❌ |
| Logística | ❌ Sin asignar | ❌ Sin asignar | ❌ |

---

## 5. Perfiles de Rol (Role Profiles)

Los perfiles permiten asignar conjuntos de roles de forma rápida:

| Perfil | Roles Incluidos |
|---|---|
| **Accounts** | Accounts Manager, Accounts User |
| **Inventory** | Item Manager, Stock Manager, Stock User |
| **Manufacturing** | Manufacturing Manager, Manufacturing User, Stock User |
| **Purchase** | Item Manager, Purchase Manager, Purchase User, Stock User |
| **Sales** | Sales Manager, Sales User, Stock User |

> **Para el sistema nuevo:** Crear perfiles adicionales:
> - **Quality**: Quality Manager, Quality Inspector
> - **Engineering**: Item Manager, Manufacturing Manager, Quality Manager
> - **Warehouse Operator**: Stock User (solo)
> - **Production Operator**: Manufacturing User (solo)
> - **Executive**: Todos los Manager + Analytics + Dashboard Manager
> - **Auditor**: Auditor + lectura en todos los módulos

---

## 6. Permisos por DocType (Resumen de los más relevantes)

### 6.1 Manufactura

| DocType | Rol | Leer | Escribir | Crear | Enviar | Cancelar | Eliminar |
|---|---|---|---|---|---|---|---|
| **BOM** | Manufacturing Manager | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| | Manufacturing User | ✅ | ✅ | ✅ | ✅ | | |
| | Stock User | ✅ | | | | | |
| **Work Order** | Manufacturing Manager | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| | Manufacturing User | ✅ | ✅ | ✅ | ✅ | ✅ | |
| **Job Card** | Manufacturing Manager | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| | Manufacturing User | ✅ | ✅ | ✅ | ✅ | | |
| **Production Plan** | Manufacturing Manager | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| | Manufacturing User | ✅ | ✅ | ✅ | ✅ | ✅ | |

### 6.2 Calidad

| DocType | Rol | Leer | Escribir | Crear | Enviar | Cancelar | Eliminar |
|---|---|---|---|---|---|---|---|
| **Quality Inspection** | Quality Manager | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| | Quality Inspector | ✅ | ✅ | ✅ | ✅ | | |
| | Stock Manager | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| | Stock User | ✅ | ✅ | ✅ | ✅ | | |
| **Quality Action** | Quality Manager | ✅ | ✅ | ✅ | | | ✅ |
| **Non Conformance** | Quality Manager | ✅ | ✅ | ✅ | | | ✅ |

### 6.3 Inventario

| DocType | Rol | Leer | Escribir | Crear | Enviar | Cancelar | Eliminar |
|---|---|---|---|---|---|---|---|
| **Item** | Item Manager | ✅ | ✅ | ✅ | | | ✅ |
| | Stock Manager | ✅ | ✅ | ✅ | | | ✅ |
| | Stock User | ✅ | ✅ | ✅ | | | |
| **Stock Entry** | Stock Manager | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| | Stock User | ✅ | ✅ | ✅ | ✅ | | |
| | Manufacturing User | ✅ | ✅ | ✅ | ✅ | | |
| **Warehouse** | Stock Manager | ✅ | ✅ | ✅ | | | ✅ |
| | Stock User | ✅ | | | | | |
| **Batch** | Stock Manager | ✅ | ✅ | ✅ | | | ✅ |
| | Stock User | ✅ | ✅ | ✅ | | | |

### 6.4 Compras y Ventas

| DocType | Rol | Leer | Escribir | Crear | Enviar | Cancelar | Eliminar |
|---|---|---|---|---|---|---|---|
| **Purchase Order** | Purchase Manager | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| | Purchase User | ✅ | ✅ | ✅ | ✅ | ✅ | |
| **Sales Order** | Sales Manager | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| | Sales User | ✅ | ✅ | ✅ | ✅ | | |

---

## 7. Mecanismos de Control de Acceso Adicionales

### 7.1 User Permission

Restricciones a nivel de registro específico:
```python
# Ejemplo: Laura García solo puede ver compras de la empresa "KDMedical"
User Permission:
  user: compras@kdmedical.test
  allow: Company
  for_value: KDMedical
```

### 7.2 Block Module

347 registros de bloqueo de módulos. Se usa para ocultar módulos del sidebar:
```python
# Ejemplo: Ocultar CRM para operarios
Block Module:
  parent: operario1@kdmedical.test
  module: CRM
```

### 7.3 Document Status (docstatus)

Control de flujo de documentos transaccionales:
```
0 (Draft)    → Borrador, editable
1 (Submitted) → Enviado, solo lectura (requiere permiso 'Submit')
2 (Cancelled) → Cancelado, solo lectura (requiere permiso 'Cancel')
```

---

## 8. Recomendaciones para el Sistema Nuevo

### 8.1 Roles Propuestos para Manufactura Médica

| Rol Nuevo | Basado en ERPNext | Mejoras |
|---|---|---|
| **Super Admin** | Administrator | Separar de System Manager |
| **Gerente General** | - (nuevo) | Vista ejecutiva, dashboards, KPIs |
| **Gerente de Producción** | Manufacturing Manager | + Acceso a mantenimiento y calidad |
| **Ingeniero de Producto** | Item Manager + Manufacturing Manager | + Gestión de especificaciones clínicas |
| **Operador de Producción** | Manufacturing User | Interfaz simplificada, solo Job Cards |
| **Jefe de Calidad** | Quality Manager | + CAPA, DHR, auditorías |
| **Inspector de Calidad** | Quality Inspector | + Firma electrónica (21 CFR Part 11) |
| **Jefe de Almacén** | Stock Manager | + Trazabilidad completa |
| **Auxiliar de Almacén** | Stock User | Solo recepción y despacho |
| **Jefe de Compras** | Purchase Manager | + Evaluación de proveedores |
| **Auxiliar de Compras** | Purchase User | Solo requisiciones |
| **Jefe de Ventas** | Sales Manager | + CRM integrado |
| **Ejecutivo de Ventas** | Sales User | Solo cotizaciones y pedidos |
| **Contador** | Accounts Manager | + Reportes fiscales |
| **Auxiliar Contable** | Accounts User | Solo data entry |
| **Jefe de RRHH** | HR Manager | + Capacitaciones ISO |
| **Auditor Interno** | Auditor | Solo lectura + reportes de auditoría |
| **Auditor Externo** | - (nuevo) | Solo lectura limitada, temporal |
| **Cliente Portal** | Customer | Portal web de seguimiento |
| **Proveedor Portal** | Supplier | Portal web de documentos |

### 8.2 Mejoras de Seguridad

1. **Autenticación de dos factores (2FA)** obligatoria para managers
2. **Sesiones con expiración** configurable por rol
3. **Audit trail inmutable** (requerimiento 21 CFR Part 11)
4. **Firma electrónica** con motivo documentado
5. **Política de contraseñas** estricta (min 12 chars, rotación 90 días)
6. **IP whitelisting** para acceso administrativo
7. **Registro de intentos fallidos** con bloqueo automático

### 8.3 Permisos Granulares

ERPNext solo tiene 7 niveles de permiso (RWCSDEA). Para el sistema nuevo:

| Permiso | ERPNext | Sistema Nuevo |
|---|---|---|
| Leer | ✅ | ✅ + filtrado por campos |
| Escribir | ✅ | ✅ + protección por campo individual |
| Crear | ✅ | ✅ |
| Enviar (Submit) | ✅ | ✅ + con firma electrónica |
| Cancelar | ✅ | ✅ + con motivo obligatorio |
| Eliminar | ✅ | ❌ Nunca eliminar, solo marcar inactivo |
| Enmendar | ✅ | ✅ + con trazabilidad completa |
| **Exportar** | ❌ | ✅ Nuevo permiso |
| **Imprimir** | ❌ | ✅ Nuevo permiso |
| **Aprobar** | ❌ | ✅ Para workflows de aprobación |
| **Firmar** | ❌ | ✅ Firma electrónica (21 CFR Part 11) |
