// Copyright (c) 2026, al_sahel_medical and contributors
// For license information, please see license.txt

frappe.ui.form.on("Service Contract Management", {
	refresh(frm) {

	},

	status: function(frm) {
		if (frm.doc.status === "Active"){

			frappe.call({

				method: "al_sahel_medical.al_sahel_medical.doctype.service_contract_management.service_contract_management.create_maintenance_schedules",
				args: {
					contract_name: frm.doc.name
				},
				callback: function(r) {
					if (r.message) {
						frappe.show_alert({message: __("Action completed successfully"), indicator: 'green'});
					}
				}
			});

		} 
	}

});



frappe.ui.form.on("Equipment", {
    equipment_item(frm, cdt, cdn) {

        const row = locals[cdt][cdn];
        if (!row.equipment_item) return;

        console.log("Fetching Serial No for ", row.equipment_item);
        

        frappe.db.get_list("Serial No", {
            filters: {
                item_code: row.equipment_item,
                
            },
            fields: ["name","warranty_expiry_date","amc_expiry_date","maintenance_status"],
            limit: 1
        }).then(res => {

            


            if (res.length) {
                frappe.model.set_value(
                    cdt,
                    cdn,
                    "serial_number",
                    res[0].name
                );

                frappe.model.set_value(cdt, cdn, "warranty_expiry_date", res[0].warranty_expiry_date);
                frappe.model.set_value(cdt, cdn, "amc_expiry_date", res[0].amc_expiry_date);
                frappe.model.set_value(cdt, cdn, "maintenance_status", res[0].maintenance_status);
            }
        });
    }
});
