#!/usr/bin/env python3
"""Auditoria completa de la base de datos ERPNext/Frappe para KDMedical."""
import subprocess
import sys

DB_NAME = "_dce9e7267f874cda"
DB_USER = "_dce9e7267f874cda"
DB_PASS = "pkTg3dl0TynZrtIB"

def run_sql(query):
    cmd = ["mysql", "-u", DB_USER, "-p" + DB_PASS, "-N", "-e", query]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"SQL_ERROR: {result.stderr.strip()}", file=sys.stderr)
        return ""
    return result.stdout.strip()

print("=" * 80)
print("AUDITORIA COMPLETA DE BASE DE DATOS - KDMedical ERPNext")
print("=" * 80)

# 1. Total de tablas
print("\n## 1. RESUMEN GENERAL DE LA BASE DE DATOS")
total = run_sql(f"SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='{DB_NAME}';")
print(f"Total de tablas: {total}")

size = run_sql(f"SELECT CONCAT(ROUND(SUM(data_length + index_length) / 1024 / 1024, 2), ' MB') FROM information_schema.tables WHERE table_schema='{DB_NAME}';")
print(f"Tamano total: {size}")

# 2. Top 30 tablas mas grandes
print("\n## 2. TOP 30 TABLAS MAS GRANDES (por filas)")
output = run_sql(f"SELECT CONCAT(table_name, '|', table_rows, '|', ROUND((data_length + index_length)/1024/1024,2), ' MB') FROM information_schema.tables WHERE table_schema='{DB_NAME}' AND table_rows > 0 ORDER BY table_rows DESC LIMIT 30;")
if output:
    for line in output.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) == 3:
                print(f"  {parts[0]:<60} {parts[1]:<12} {parts[2]}")

# 3. Todas las tablas
print("\n## 3. LISTADO COMPLETO DE TABLAS")
tables = run_sql(f"SELECT table_name FROM information_schema.tables WHERE table_schema='{DB_NAME}' ORDER BY table_name;")
if tables:
    for t in tables.split("\n"):
        if t.strip():
            print(f"  {t.strip()}")

# 4. Roles del sistema
print("\n## 4. ROLES DEL SISTEMA")
roles = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(disabled,0)) FROM tabRole ORDER BY name;")
if roles:
    for line in roles.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            estado = "DESHABILITADO" if parts[1] == "1" else "Activo"
            print(f"  {parts[0]:<50} {estado}")

# 5. Usuarios del sistema
print("\n## 5. USUARIOS DEL SISTEMA")
users = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(full_name,''), '|', IFNULL(user_type,''), '|', enabled, '|', IFNULL(role_profile_name,'')) FROM tabUser ORDER BY name;")
if users:
    for line in users.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 4:
                estado = "Activo" if parts[3] == "1" else "Inactivo"
                perfil = parts[4] if len(parts) > 4 else ""
                print(f"  {parts[0]:<40} {parts[1]:<25} {parts[2]:<15} {estado:<10} {perfil}")

# 6. Roles asignados por usuario
print("\n## 6. ROLES ASIGNADOS POR USUARIO")
user_roles = run_sql(f"USE {DB_NAME}; SELECT CONCAT(parent, '|', role) FROM `tabHas Role` WHERE parenttype='User' ORDER BY parent, role;")
if user_roles:
    current_user = ""
    for line in user_roles.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if parts[0] != current_user:
                current_user = parts[0]
                print(f"\n  Usuario: {current_user}")
            print(f"    - {parts[1]}")

# 7. DocTypes del sistema
print("\n## 7. DOCTYPES DEL SISTEMA (Tipos de Documento)")
doctypes = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(module,''), '|', IFNULL(document_type,''), '|', is_submittable, '|', istable, '|', issingle, '|', custom) FROM tabDocType ORDER BY module, name;")
if doctypes:
    current_module = ""
    dt_count = 0
    for line in doctypes.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 7:
                mod = parts[1]
                if mod != current_module:
                    current_module = mod
                    print(f"\n  === MODULO: {current_module} ===")
                dt_count += 1
                flags = []
                if parts[3] == "1": flags.append("Submittable")
                if parts[4] == "1": flags.append("ChildTable")
                if parts[5] == "1": flags.append("Single")
                if parts[6] == "1": flags.append("Custom")
                flag_str = ", ".join(flags) if flags else ""
                print(f"    {parts[0]:<55} {parts[2]:<15} {flag_str}")
    print(f"\n  Total DocTypes: {dt_count}")

# 8. Modulos del sistema
print("\n## 8. MODULOS DEL SISTEMA")
modules_list = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(module_name,''), '|', IFNULL(app_name,'')) FROM `tabModule Def` ORDER BY app_name, name;")
if modules_list:
    for line in modules_list.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 3:
                print(f"  [{parts[2]:<25}] {parts[0]}")

# 9. Workspaces
print("\n## 9. WORKSPACES (Espacios de Trabajo)")
workspaces = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(title,''), '|', IFNULL(module,''), '|', IFNULL(category,''), '|', public) FROM tabWorkspace ORDER BY module, name;")
if workspaces:
    for line in workspaces.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 5:
                public = "Publico" if parts[4] == "1" else "Privado"
                print(f"  [{parts[2]:<20}] {parts[0]:<35} ({parts[1]}) - {parts[3]} - {public}")

# 10. Print Formats
print("\n## 10. FORMATOS DE IMPRESION")
pf = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(doc_type,''), '|', IFNULL(print_format_type,''), '|', standard) FROM `tabPrint Format` ORDER BY doc_type;")
if pf:
    for line in pf.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 4:
                std = "Estandar" if parts[3] == "Yes" else "Custom"
                print(f"  {parts[0]:<40} DocType: {parts[1]:<30} {parts[2]:<15} {std}")

# 11. Custom Fields
print("\n## 11. CAMPOS PERSONALIZADOS (Custom Fields)")
cf = run_sql(f"USE {DB_NAME}; SELECT CONCAT(dt, '|', COUNT(*)) FROM `tabCustom Field` GROUP BY dt ORDER BY COUNT(*) DESC;")
if cf:
    for line in cf.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            print(f"  {parts[0]:<50} Campos custom: {parts[1]}")
else:
    print("  No hay campos personalizados.")

# 12. Scheduled Jobs
print("\n## 12. TRABAJOS PROGRAMADOS (top 50)")
jobs = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(method,''), '|', IFNULL(frequency,''), '|', stopped) FROM `tabScheduled Job Type` ORDER BY frequency, name LIMIT 50;")
if jobs:
    for line in jobs.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 4:
                stopped = "Detenido" if parts[3] == "1" else "Activo"
                print(f"  [{parts[2]:<15}] {parts[0]:<55} {stopped}")

# 13. Permisos por DocType
print("\n## 13. PERMISOS POR DOCTYPE (DocPerm)")
perms = run_sql(f"USE {DB_NAME}; SELECT CONCAT(parent, '|', role, '|', `read`, '|', `write`, '|', `create`, '|', submit, '|', cancel, '|', `delete`, '|', amend) FROM tabDocPerm ORDER BY parent, role;")
if perms:
    current_dt = ""
    for line in perms.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 9:
                dt = parts[0]
                if dt != current_dt:
                    current_dt = dt
                    print(f"\n  DocType: {current_dt}")
                flags = []
                if parts[2] == "1": flags.append("Leer")
                if parts[3] == "1": flags.append("Escribir")
                if parts[4] == "1": flags.append("Crear")
                if parts[5] == "1": flags.append("Enviar")
                if parts[6] == "1": flags.append("Cancelar")
                if parts[7] == "1": flags.append("Eliminar")
                if parts[8] == "1": flags.append("Enmendar")
                print(f"    {parts[1]:<35} -> {', '.join(flags)}")

# 14. Campos Link (relaciones)
print("\n## 14. CAMPOS TIPO LINK - RELACIONES ENTRE DOCTYPES (top 200)")
links = run_sql(f"USE {DB_NAME}; SELECT CONCAT(parent, '|', fieldname, '|', options) FROM tabDocField WHERE fieldtype='Link' ORDER BY parent, fieldname LIMIT 200;")
if links:
    for line in links.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 3:
                print(f"  {parts[0]:<40} .{parts[1]:<30} -> {parts[2]}")

# 15. Naming Series
print("\n## 15. SERIES DE NOMENCLATURA")
ns = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(naming_series,''), '|', IFNULL(autoname,'')) FROM tabDocType WHERE (naming_series IS NOT NULL AND naming_series != '') OR (autoname IS NOT NULL AND autoname != '') ORDER BY module, name;")
if ns:
    for line in ns.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 3:
                print(f"  {parts[0]:<40} Series: {parts[1]:<40} Auto: {parts[2]}")

# 16. Workflows
print("\n## 16. WORKFLOWS")
wf = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(document_type,''), '|', is_active) FROM tabWorkflow ORDER BY name;")
if wf:
    for line in wf.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 3:
                activo = "Activo" if parts[2] == "1" else "Inactivo"
                print(f"  {parts[0]:<40} DocType: {parts[1]:<30} {activo}")
else:
    print("  No hay workflows configurados.")

# 17. Companies
print("\n## 17. EMPRESAS CONFIGURADAS")
companies = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(default_currency,''), '|', IFNULL(country,''), '|', IFNULL(domain,'')) FROM tabCompany;")
if companies:
    for line in companies.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            print(f"  {parts[0]:<30} Moneda: {parts[1]:<10} Pais: {parts[2]:<15} Dominio: {parts[3] if len(parts)>3 else ''}")
else:
    print("  No hay empresas configuradas.")

# 18. Fiscal Years
print("\n## 18. ANIOS FISCALES")
fy = run_sql(f"USE {DB_NAME}; SELECT name FROM `tabFiscal Year` ORDER BY name;")
if fy:
    for line in fy.split("\n"):
        if line.strip():
            print(f"  {line.strip()}")

# 19. Currencies
print("\n## 19. MONEDAS HABILITADAS")
curr = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(symbol,''), '|', enabled) FROM tabCurrency WHERE enabled=1;")
if curr:
    for line in curr.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            print(f"  {parts[0]:<20} Simbolo: {parts[1]}")

# 20. Estructura detallada de tablas clave
print("\n## 20. ESTRUCTURA DETALLADA DE TABLAS CLAVE")
key_tables = [
    "tabItem", "tabCustomer", "tabSupplier",
    "tabSales Order", "tabPurchase Order",
    "tabStock Entry", "tabBOM", "tabWork Order",
    "tabQuality Inspection", "tabBatch",
    "tabSerial No", "tabWarehouse",
    "tabUser", "tabRole", "tabHas Role",
    "tabDocType"
]
for table in key_tables:
    cols = run_sql(f"SELECT CONCAT(COLUMN_NAME, '|', COLUMN_TYPE, '|', IS_NULLABLE, '|', IFNULL(COLUMN_DEFAULT,'NULL')) FROM information_schema.columns WHERE table_schema='{DB_NAME}' AND table_name='{table}' ORDER BY ORDINAL_POSITION;")
    if cols:
        print(f"\n  ### {table}")
        print(f"  {'Columna':<40} {'Tipo':<25} {'Nullable':<10} {'Default'}")
        print(f"  {'-'*90}")
        for line in cols.split("\n"):
            if line.strip() and "|" in line:
                parts = line.strip().split("|")
                if len(parts) >= 4:
                    print(f"  {parts[0]:<40} {parts[1]:<25} {parts[2]:<10} {parts[3]}")

# 21. Role Profiles
print("\n## 21. PERFILES DE ROL")
rp = run_sql(f"USE {DB_NAME}; SELECT name FROM `tabRole Profile` ORDER BY name;")
if rp:
    for line in rp.split("\n"):
        if line.strip():
            print(f"  Perfil: {line.strip()}")
            # Get roles in this profile
            rp_roles = run_sql(f"USE {DB_NAME}; SELECT role FROM `tabHas Role` WHERE parenttype='Role Profile' AND parent='{line.strip()}' ORDER BY role;")
            if rp_roles:
                for r in rp_roles.split("\n"):
                    if r.strip():
                        print(f"    - {r.strip()}")
else:
    print("  No hay perfiles de rol configurados.")

# 22. Web Forms
print("\n## 22. WEB FORMS")
wf2 = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(doc_type,''), '|', published) FROM `tabWeb Form` ORDER BY name;")
if wf2:
    for line in wf2.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            pub = "Publicado" if len(parts) >= 3 and parts[2] == "1" else "No publicado"
            print(f"  {parts[0]:<40} DocType: {parts[1]:<30} {pub}")
else:
    print("  No hay Web Forms.")

# 23. Reports
print("\n## 23. REPORTES PERSONALIZADOS")
reports = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(ref_doctype,''), '|', IFNULL(report_type,''), '|', IFNULL(module,'')) FROM tabReport WHERE is_standard='No' ORDER BY module, name;")
if reports:
    for line in reports.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 4:
                print(f"  [{parts[3]}] {parts[0]:<40} DocType: {parts[1]:<25} Tipo: {parts[2]}")
else:
    print("  No hay reportes personalizados.")

# 24. Notification / Alert
print("\n## 24. NOTIFICACIONES / ALERTAS")
notif = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(document_type,''), '|', IFNULL(event,''), '|', enabled) FROM tabNotification ORDER BY name;")
if notif:
    for line in notif.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 4:
                en = "Activo" if parts[3] == "1" else "Inactivo"
                print(f"  {parts[0]:<40} DocType: {parts[1]:<25} Evento: {parts[2]:<15} {en}")
else:
    print("  No hay notificaciones configuradas.")

# 25. Server Scripts
print("\n## 25. SERVER SCRIPTS")
ss = run_sql(f"USE {DB_NAME}; SELECT CONCAT(name, '|', IFNULL(script_type,''), '|', IFNULL(reference_doctype,''), '|', disabled) FROM `tabServer Script` ORDER BY name;")
if ss:
    for line in ss.split("\n"):
        if line.strip() and "|" in line:
            parts = line.strip().split("|")
            if len(parts) >= 4:
                dis = "Deshabilitado" if parts[3] == "1" else "Activo"
                print(f"  {parts[0]:<40} Tipo: {parts[1]:<15} DocType: {parts[2]:<25} {dis}")
else:
    print("  No hay server scripts.")

print("\n" + "=" * 80)
print("FIN DE AUDITORIA")
print("=" * 80)
