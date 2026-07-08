import frappe

def run():
    frappe.init(site="erp.localhost")
    frappe.connect()

    logo_url = "/assets/medical_manufacturing/images/kdmedical_logo.svg"

    # Update Navbar Settings
    try:
        navbar_settings = frappe.get_doc("Navbar Settings")
        navbar_settings.app_logo = logo_url
        navbar_settings.save(ignore_permissions=True)
        print("Updated Navbar Settings logo")
    except Exception as e:
        print(f"Error updating Navbar Settings: {e}")

    # Update Website Settings
    try:
        website_settings = frappe.get_doc("Website Settings")
        website_settings.app_logo = logo_url
        website_settings.banner_image = logo_url
        website_settings.app_name = "KDMedical"
        website_settings.save(ignore_permissions=True)
        print("Updated Website Settings logo")
    except Exception as e:
        print(f"Error updating Website Settings: {e}")
        
    # Update System Settings app name
    try:
        sys_settings = frappe.get_doc("System Settings")
        sys_settings.app_name = "KDMedical"
        sys_settings.save(ignore_permissions=True)
        print("Updated System Settings app name")
    except Exception as e:
        print(f"Error updating System Settings: {e}")

    frappe.db.commit()
    print("Logo configuration applied successfully.")
    frappe.destroy()

if __name__ == "__main__":
    run()
