import sys
import os

sys.path.insert(0, '/home/frappe-user/mi-bench/apps/frappe')
import frappe

USER_ALLOWED_MODULES = {
    "gerente.prod@kdmedical.test": ["Manufacturing", "Stock", "Core", "Setup"],
    "operario1@kdmedical.test": ["Manufacturing", "Core"],
    "operario2@kdmedical.test": ["Manufacturing", "Core"],
    "calidad.jefe@kdmedical.test": ["Quality Management", "Stock", "Core"],
    "calidad.insp@kdmedical.test": ["Quality Management", "Core"],
    "compras@kdmedical.test": ["Buying", "Stock", "Core"],
    "ventas@kdmedical.test": ["Selling", "Core"],
    "almacen@kdmedical.test": ["Stock", "Core"],
    "contabilidad@kdmedical.test": ["Accounts", "Core"],
    "rrhh@kdmedical.test": ["HR", "Core"],
    "ingenieria@kdmedical.test": ["Manufacturing", "Stock", "Quality Management", "Core"],
}

def main():
    frappe.init(site="erp.localhost", sites_path="/home/frappe-user/mi-bench/sites")
    frappe.connect()
    
    try:
        all_modules = [m.name for m in frappe.get_all("Module Def")]
        
        for email, allowed in USER_ALLOWED_MODULES.items():
            if frappe.db.exists("User", email):
                user = frappe.get_doc("User", email)
                
                # Vaciar módulos bloqueados actuales
                user.set("block_modules", [])
                
                # Bloquear todos excepto los permitidos
                for mod in all_modules:
                    if mod not in allowed:
                        user.append("block_modules", {"module": mod})
                
                user.save(ignore_permissions=True)
                print(f"Restringidos módulos para {email}")
        
        frappe.db.commit()
        print("Hecho.")
    except Exception as e:
        print(e)
    finally:
        frappe.destroy()

if __name__ == "__main__":
    main()
