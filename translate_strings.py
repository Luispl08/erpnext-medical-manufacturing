import frappe

def run():
    frappe.init(site="erp.localhost")
    frappe.connect()

    translations = {
        "Let's begin your journey with ERPNext": "Comencemos tu viaje con ERPNext",
        "Item, Customer, Supplier and Quotation": "Artículo, Cliente, Proveedor y Cotización",
        "Create an Item": "Crear un Artículo",
        "Create a Customer": "Crear un Cliente",
        "Create Your First Sales Invoice": "Crea Tu Primera Factura de Venta",
        "Stock": "Inventario",
        "Item is a product or a service offered by your company, or something you buy as a part of your supplies or raw materials.": "Un artículo es un producto o servicio ofrecido por su empresa, o algo que compra como parte de sus suministros o materias primas.",
        "Items are integral to everything you do in ERPNext - from billing, purchasing to managing inventory. Everything you buy or sell, whether it is a physical product or a service is an Item. Items can be stock, non-stock, variants, serialized, batched, assets, etc.": "Los artículos son parte integral de todo lo que hace en ERPNext: desde la facturación y las compras hasta la gestión del inventario. Todo lo que compra o vende, ya sea un producto físico o un servicio, es un Artículo. Los artículos pueden ser de inventario, sin inventario, variantes, serializados, por lotes, activos, etc."
    }

    # Add to Custom Translation
    for source, target in translations.items():
        if not frappe.db.exists("Translation", {"source_text": source, "language": "es"}):
            doc = frappe.new_doc("Translation")
            doc.language = "es"
            doc.source_text = source
            doc.translated_text = target
            doc.insert(ignore_permissions=True)
            print(f"Added translation for '{source}'")
        else:
            frappe.db.set_value("Translation", {"source_text": source, "language": "es"}, "translated_text", target)
            print(f"Updated translation for '{source}'")

    # Update Onboarding Step text directly
    steps_to_translate = {
        "Create an Item": {
            "title": "Crear un Artículo",
            "description": "# Crear un Artículo\n\nUn artículo es un producto o servicio ofrecido por su empresa, o algo que compra como parte de sus suministros o materias primas.\n\nLos artículos son parte integral de todo lo que hace en ERPNext - desde la facturación y las compras hasta la gestión del inventario. Todo lo que compra o vende, ya sea un producto físico o un servicio, es un Artículo. Los artículos pueden ser de inventario, sin inventario, variantes, serializados, por lotes, activos, etc."
        },
        "Create a Customer": {
            "title": "Crear un Cliente",
            "description": "# Crear un Cliente\n\nEl maestro de Clientes está en el corazón de sus transacciones de ventas. Los clientes están vinculados en Cotizaciones, Órdenes de Venta, Facturas y Pagos. Los clientes pueden estar numerados o identificados por nombre (por lo general, haría esto según la cantidad de clientes que tenga).\n\nA través del maestro de Clientes, puede realizar un seguimiento eficaz de aspectos esenciales como:\n - Múltiples direcciones y contactos del Cliente\n - Cuentas por Cobrar\n - Límite de Crédito y Período de Crédito"
        },
        "Create Your First Sales Invoice": {
            "title": "Crea Tu Primera Factura de Venta",
        }
    }

    for step_name, data in steps_to_translate.items():
        if frappe.db.exists("Onboarding Step", step_name):
            frappe.db.set_value("Onboarding Step", step_name, "title", data.get("title"))
            if "description" in data:
                frappe.db.set_value("Onboarding Step", step_name, "description", data.get("description"))

    # Also update Workspace names
    workspaces = frappe.get_all("Workspace", filters={"name": "Stock"})
    if workspaces:
        frappe.db.set_value("Workspace", "Stock", "label", "Inventario")
        frappe.db.set_value("Workspace", "Stock", "title", "Inventario")

    # Module Onboarding
    modules_onboarding = frappe.get_all("Module Onboarding", fields=["name", "title", "subtitle"])
    for m in modules_onboarding:
        if m.title == "Let's begin your journey with ERPNext":
            frappe.db.set_value("Module Onboarding", m.name, "title", "Comencemos tu viaje con ERPNext")
        if m.subtitle == "Item, Customer, Supplier and Quotation":
            frappe.db.set_value("Module Onboarding", m.name, "subtitle", "Artículo, Cliente, Proveedor y Cotización")

    # Commit changes
    frappe.db.commit()
    print("Translations added successfully.")
    frappe.destroy()

if __name__ == "__main__":
    run()
