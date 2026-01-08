import frappe
from frappe.utils import getdate, nowdate

def set_amc_from_serial(doc, method):
    """
    Fetch AMC / Warranty details from Serial No
    and set them into Maintenance Visit Item child table
    """

    if not doc.purposes:
        return

    for row in doc.purposes:
        if not row.serial_no:
            continue

        serial = frappe.db.get_value(
            "Serial No",
            row.serial_no,
            [
                "warranty_expiry_date",
                "amc_expiry_date",
                "maintenance_status"
            ],
            as_dict=True
        )
        if not serial:
            continue

        # -------------------------
        # SET CHILD TABLE VALUES
        # -------------------------
        row.custom_amc_expiry_date = serial.get('amc_expiry_date')
        row.custom_maintenance_status = serial.get('maintenance_status')
        row.custom_warranty_expiry_date = serial.get('warranty_expiry_date')



def update_next_visit_dates():
    """
    Update next_visit_date on submitted Maintenance Schedule
    based on child Schedule rows with:
    - Pending
    - Partially Completed
    """
    schedules = frappe.get_all(
        "Maintenance Schedule",
        filters={"docstatus": 1},
        fields=["name"]
    )

    for s in schedules:
        doc = frappe.get_doc("Maintenance Schedule", s.name)

        valid_dates = []

        for row in doc.schedules:
            if (
                row.scheduled_date
                and row.completion_status in ("Pending", "Partially Completed")
            ):
                valid_dates.append(getdate(row.scheduled_date))

        next_date = min(valid_dates) if valid_dates else None

        if doc.custom_next_visit_date != next_date:
            frappe.db.set_value(
                "Maintenance Schedule",
                doc.name,
                "custom_next_visit_date",
                next_date,
                update_modified=False
            )
