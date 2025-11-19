import re
import frappe
from frappe.utils import now_datetime, add_to_date


def normalize_mobile(mobile_number):
    # Remove all non-digit characters
    cleaned_digits = re.sub(r"\D", "", mobile_number or "")

    # Always return the last 10 digits if valid
    if len(cleaned_digits) >= 10:
        return cleaned_digits[-10:]
    return ""



def validate(doc, event):
    normalized_mobile = normalize_mobile(doc.mobile_no)

    if not doc.company_name:
        frappe.throw("Company Name is required.")

    if len(normalized_mobile) != 10:
        frappe.throw("Enter a valid 10-digit Mobile Number.")

    # Normalize and save before querying so DB always holds clean data
    doc.mobile_no = normalized_mobile

    last_24_hours = add_to_date(now_datetime(), hours=-24)

    # Check company_name duplicate within 24 hours 
    company_exists = frappe.db.exists(
        "Lead",
        {
            "name": ["!=", doc.name],
            "docstatus": ["!=", 2],
            "creation": [">", last_24_hours],
            "company_name": doc.company_name,
        }
    )

    if company_exists:
        frappe.throw("A Lead with this Company Name was created within the last 24 hours.")

    # Check mobile duplicate within 24 hours
    mobile_exists = frappe.db.exists(
        "Lead",
        {
            "name": ["!=", doc.name],
            "docstatus": ["!=", 2],
            "creation": [">", last_24_hours],
            "mobile_no": normalized_mobile,
        }
    )

    if mobile_exists:
        frappe.throw("A Lead with this Mobile exists within the last 24 hours.")
