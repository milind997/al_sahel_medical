import frappe
from frappe.model.mapper import get_mapped_doc
from frappe.utils import today

@frappe.whitelist()
def create_warranty_claim(source_name, target_doc=None):

    # prevent duplicate
    if frappe.db.exists("Warranty Claim", {"delivery_note": source_name}):
        frappe.throw("Warranty Claim already exists for this Delivery Note")

    def postprocess(source, target):
        target.delivery_note = source.name
        target.complaint_date = today()
        target.status = "Open"

        # 🔑 IMPORTANT: map FIRST Delivery Note item to parent
        if source.items:
            item = source.items[0]
            target.item_code = item.item_code
            target.item_name = item.item_name
            target.description = item.description
            target.serial_no = item.serial_no

    return get_mapped_doc(
        "Delivery Note",
        source_name,
        {
            "Delivery Note": {
                "doctype": "Warranty Claim",
                "field_map": {
                    "customer": "customer",
                    "company": "company",
                }
            }
        },
        target_doc,
        postprocess=postprocess,
        ignore_permissions=True
    )

