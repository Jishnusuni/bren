import frappe


@frappe.whitelist(allow_guest=True)
def create_lead(first_name=None, last_name=None, mobile_no=None, email_id=None, project_name=None, source_name=None):
    frappe.flags.ignore_permissions = True

    if not first_name:
        frappe.throw("first_name is required.")
    if not mobile_no:
        frappe.throw("mobile_no is required.")
    if not project_name:
        frappe.throw("company_name is required.")


    lead_doc = frappe.get_doc({
        "doctype": "Lead",
        "first_name": first_name,
        "last_name": last_name,
        "mobile_no": mobile_no,
        "email_id": email_id,
        "company_name": project_name,
        "source": source_name,
    })

    lead_doc.insert(ignore_permissions=True)
    return {"status": "success", "lead_name": lead_doc.name}
