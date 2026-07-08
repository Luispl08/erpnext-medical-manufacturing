import frappe

def run():
    frappe.init(site="erp.localhost")
    frappe.connect()

    print("Fetching Onboarding Steps...")
    steps = frappe.get_all("Onboarding Step", fields=["name", "title", "description"])
    for step in steps:
        if "Item" in step.title or "Customer" in step.title or "Let's begin" in step.title:
            print(f"STEP: {step.name}")
            print(f"TITLE: {step.title}")
            print(f"DESC: {step.description}")
            print("---")

    print("Fetching Workspaces...")
    workspaces = frappe.get_all("Workspace", fields=["name", "title", "label"])
    for w in workspaces:
        if "Stock" in w.name or "Stock" in str(w.get("title")) or "Stock" in str(w.get("label")):
            print(f"WORKSPACE: {w.name} | TITLE: {w.get('title')} | LABEL: {w.get('label')}")

    frappe.destroy()

if __name__ == "__main__":
    run()
