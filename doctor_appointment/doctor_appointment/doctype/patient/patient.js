frappe.ui.form.on("Patient", {

    refresh(frm) {
        // Header badge
        if (frm.doc.status === "Active") {
            frm.set_indicator("Active", "green");
        } else {
            frm.set_indicator("Inactive", "red");
        }

        // Emergency highlight
        if (frm.doc.is_emergency) {
            frm.page.set_title_icon("alert", "red");
            frm.set_intro("🚨 Emergency Patient", "red");
        }

        // Button: View Appointments
        if (!frm.is_new()) {
            frm.add_custom_button("View Appointments", () => {
                frappe.set_route("List", "Appointment", {
                    patient: frm.doc.name
                });
            }, "Actions");
        }
    },

    date_of_birth(frm) {
        if (frm.doc.date_of_birth) {
            let dob = moment(frm.doc.date_of_birth);
            let age = moment().diff(dob, "years");
            frm.set_value("age", age);
        }
    },

    phone_number(frm) {
        if (frm.doc.phone_number && frm.doc.phone_number.length !== 10) {
            frappe.msgprint("Phone number must be 10 digits");
        }
    },

    is_emergency(frm) {
        if (frm.doc.is_emergency) {
            frm.set_value("status", "Active");
            frappe.show_alert({
                message: "Emergency patient auto-activated",
                indicator: "red"
            });
        }
    }
});
