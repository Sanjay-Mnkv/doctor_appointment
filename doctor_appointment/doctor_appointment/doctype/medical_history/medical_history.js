// Copyright (c) 2026, Sanjay and contributors
// For license information, please see license.txt

frappe.ui.form.on('Medical History', {
	// refresh: function(frm) {

	// }
});
// Copyright (c) 2026
// For license information, please see license.txt

frappe.query_reports["Medical History"] = {
    filters: [
        {
            fieldname: "patient",
            label: "Patient",
            fieldtype: "Link",
            options: "Patient",
            reqd: 1
        },
        {
            fieldname: "doctor",
            label: "Doctor",
            fieldtype: "Link",
            options: "Doctor"
        },
        {
            fieldname: "from_date",
            label: "From Date",
            fieldtype: "Date"
        },
        {
            fieldname: "to_date",
            label: "To Date",
            fieldtype: "Date"
        },
        {
            fieldname: "status",
            label: "Visit Status",
            fieldtype: "Select",
            options: "\nOpen\nCompleted"
        }
    ]
};
