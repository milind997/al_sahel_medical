frappe.ui.form.on("Delivery Note", {
    refresh(frm) {

        // show only after submit
        if (frm.doc.docstatus !== 1) return;

        frm.add_custom_button(
            __("Warranty Claim"),
            function () {
                frappe.model.open_mapped_doc({
                    method: "al_sahel_medical.al_sahel_medical.api.warranty.create_warranty_claim",
                    frm: frm
                });
            },
            __("Create")   // inside Create menu
        );
    }
});









