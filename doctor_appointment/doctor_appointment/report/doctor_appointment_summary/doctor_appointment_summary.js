// Copyright (c) 2026, Sanjay and contributors
// For license information, please see license.txt
/* eslint-disable */

frappe.query_reports["Doctor Appointment Summary"] = {
	"filters": [

	]
};
frappe.query_reports["Doctor Appointment Summary"] = {
    filters: [
        {
            fieldname: "doctor",
            label: __("Doctor"),
            fieldtype: "Link",
            options: "Doctor"
        },
        {
            fieldname: "status",
            label: __("Status"),
            fieldtype: "Select",
            options: ["", "Scheduled", "Completed", "Cancelled"]
        }
    ]
};
