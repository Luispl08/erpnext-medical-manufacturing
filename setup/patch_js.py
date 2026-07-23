import os

def replace_in_file(filepath, replacements):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for old, new in replacements:
        content = content.replace(old, new)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
        
base_dir = '/home/frappe-user/mi-bench/apps/frappe/frappe/public/js/frappe'

# router.js replacements
router_path = os.path.join(base_dir, 'router.js')
replace_in_file(router_path, [
    ('frappe.router.slug(workspace.title)', 'frappe.router.slug(workspace.name)'),
    ('frappe.router.slug(new_workspace.title)', 'frappe.router.slug(new_workspace.name)')
])

# workspace.js replacements
workspace_path = os.path.join(base_dir, 'views/workspace/workspace.js')
replace_in_file(workspace_path, [
    ('frappe.router.slug(item.title)', 'frappe.router.slug(item.name)'),
    ('frappe.router.slug(values.title)', 'frappe.router.slug(values.name || values.title)'),
    ('frappe.router.slug(new_page.title)', 'frappe.router.slug(new_page.name || new_page.title)')
])

print("Patched router.js and workspace.js")
