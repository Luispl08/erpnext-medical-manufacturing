import sys
import os

sys.path.insert(0, '/home/frappe-user/mi-bench/apps/frappe')
import frappe

def main():
    frappe.init(site="erp.localhost", sites_path="/home/frappe-user/mi-bench/sites")
    frappe.connect()
    
    try:
        workspaces = frappe.get_all("Workspace", fields=["name", "title", "module"])
        for w in workspaces:
            print(f"Workspace: {w.name} - Title: {w.title} - Module: {w.module}")
    finally:
        frappe.destroy()

if __name__ == "__main__":
    main()
