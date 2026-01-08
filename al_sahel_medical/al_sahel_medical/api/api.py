import frappe
from frappe.utils import getdate, today


@frappe.whitelist()
def get_schedules():
    if not frappe.has_permission("Maintenance Schedule", "read"):
        frappe.throw("Not permitted")

    schedules = frappe.get_all(
        "Maintenance Schedule",
        filters={
            "docstatus": 1,
            "custom_next_visit_date": ["is", "set"]
        },
        fields=[
            "name",
            "customer",
            "company",
            "custom_next_visit_date",
            "status"
        ],
        order_by="custom_next_visit_date asc"
    )

    return {
        "count": len(schedules),
        "data": schedules
    }




@frappe.whitelist()
def get_visits_by_schedule(maintenance_schedule):
    schedule = frappe.get_doc("Maintenance Schedule", maintenance_schedule)

    if not schedule.has_permission("read"):
        frappe.throw("Not permitted")

    visits = frappe.get_all(
        "Maintenance Visit",
        filters={
            "maintenance_schedule": maintenance_schedule,
            "docstatus": 1
        },
        fields=[
            "name",
            "mntc_date",
            "status",
            "customer",
            "company"
        ],
        order_by="mntc_date asc"
    )

    return {
        "maintenance_schedule": maintenance_schedule,
        "count": len(visits),
        "visits": visits
    }









@frappe.whitelist()
def update_visit_status(visit, completion_status):
    allowed_status = (
        "Partially Completed",
        "Fully Completed"
    )

    if completion_status not in allowed_status:
        frappe.throw("Invalid completion status")

    doc = frappe.get_doc("Maintenance Visit", visit)

    if not doc.has_permission("write"):
        frappe.throw("Not permitted")

    # block update once fully completed
    if doc.completion_status == "Fully Completed":
        frappe.throw("Visit is already fully completed")

    # update status
    doc.completion_status = completion_status

    

    doc.save()
    frappe.db.commit()

    return {
        "success": True,
        "visit": doc.name,
        "completion_status": doc.completion_status
    }






@frappe.whitelist()
def get_equipment_history(item_code=None, serial_no=None):
    if not frappe.has_permission("Maintenance Visit", "read"):
        frappe.throw("Not permitted")

    if not item_code and not serial_no:
        frappe.throw("item_code or serial_no is required")

    filters = {"parenttype": "Maintenance Visit"}

    if item_code:
        filters["item_code"] = item_code

    if serial_no:
        filters["serial_no"] = serial_no

    items = frappe.get_all(
        "Maintenance Visit Purpose",
        filters=filters,
        fields=[
            "parent",
            "item_code",
            "serial_no"
        ]
    )

    history = []

    for item in items:
        visit = frappe.get_doc("Maintenance Visit", item.parent)

        if visit.docstatus != 1:
            continue

        history.append({
            "visit": visit.name,
            "visit_date": visit.mntc_date,
            "status": visit.completion_status,
            "customer": visit.customer,
            "item_code": item.item_code,
            "serial_no": item.serial_no
        })

    return {
        "count": len(history),
        "history": history
    }

