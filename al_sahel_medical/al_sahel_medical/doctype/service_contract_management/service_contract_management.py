import frappe
from frappe.model.document import Document

class ServiceContractManagement(Document):

    def validate(self):
        if self.status != "Active":
            return

      
        
   

@frappe.whitelist()
def create_maintenance_schedules(contract_name):
    contract = frappe.get_doc("Service Contract Management", contract_name)

    if not contract.equipment:
        return

    for eq in contract.equipment:

        # ---------------------------------
        # Avoid duplicate Maintenance Schedule
        # ---------------------------------
        exists = frappe.db.exists(
            "Maintenance Schedule",
            {
                "customer": contract.customer,
                "company": contract.company,
                "transaction_date": contract.contract_start_date,
                "custom_equipment_row": eq.name   # ✅ IMPORTANT (custom field)
            }
        )
        if exists:
            continue

        ms = frappe.new_doc("Maintenance Schedule")
        ms.customer = contract.customer
        ms.company = contract.company
        ms.transaction_date = contract.contract_start_date
        ms.status = "Draft"


        ms.custom_service_contract_management = contract.name

        # 🔗 link back to equipment row (recommended)
        ms.custom_equipment_row = eq.name

        # -------------------------
        # ITEMS TABLE (MANDATORY)
        # -------------------------
        item_row = ms.append("items", {})
        item_row.item_code = eq.equipment_item
        item_row.item_name = frappe.db.get_value(
            "Item", eq.equipment_item, "item_name"
        )
        item_row.description = item_row.item_name
        item_row.start_date = contract.contract_start_date
        item_row.end_date = contract.contract_end_date
        item_row.no_of_visits = contract.no_of_visit
        item_row.periodicity = contract.periodicity
        
        item_row.serial_no = eq.serial_number

        # -------------------------
        # SCHEDULES TABLE (MANDATORY)
        # -------------------------
        sched_row = ms.append("schedules", {})
        sched_row.item_code = eq.equipment_item
        sched_row.item_name = item_row.item_name
        sched_row.scheduled_date = contract.contract_end_date
        sched_row.completion_status = "Pending"

        ms.insert(ignore_permissions=True)

    return "Maintenance Schedules Created"

