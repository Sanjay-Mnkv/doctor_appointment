frappe.query_reports["Medical History"] = {
    "filters": [
        {
            "fieldname":"patient",
            "label": __("Patient"),
            "fieldtype": "Link",
            "options": "Patient"
        },
        {
            "fieldname":"doctor",
            "label": __("Doctor"),
            "fieldtype": "Link",
            "options": "Doctor"
        },
        {
            "fieldname":"from_date",
            "label": __("From Date"),
            "fieldtype": "Date"
        },
        {
            "fieldname":"to_date",
            "label": __("To Date"),
            "fieldtype": "Date"
        }
    ]
};
