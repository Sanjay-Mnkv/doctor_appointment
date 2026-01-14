// Copyright (c) 2025, Sanjay and contributors
// For license information, please see license.txt

frappe.ui.form.on('Doctor', {
	// refresh: function(frm) {

	// }
});
frappe.ui.form.on("Doctor", {
    refresh(frm) {
        if (frm.doc.status === "Inactive") {
            frm.set_intro("⚠ This doctor is currently inactive", "orange");
        }

        if (frm.doc.status === "Active") {
            frm.set_intro("✅ Doctor is active and available for appointments", "green");
        }
    },

    phone_number(frm) {
        if (frm.doc.phone_number && frm.doc.phone_number.length !== 10) {
            frappe.msgprint("Phone number must be 10 digits");
        }
    }
});
