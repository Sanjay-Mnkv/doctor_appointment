frappe.views.calendar["Appointment"] = {
    field_map: {
        start: "appointment_date",
        end: "appointment_date",
        title: "patient",   // Make sure this field exists in your Appointment doctype
        allDay: 1
    },
    get_events_method: "frappe.desk.calendar.get_events",
    filters: [
        {
            fieldtype: "Link",
            fieldname: "doctor",
            options: "Doctor",
            label: "Doctor"
        },
        {
            fieldtype: "Select",
            fieldname: "status",
            options: ["Scheduled", "Completed", "Cancelled"],
            label: "Status"
        }
    ],
    color_map: {
        "Scheduled": "blue",
        "Completed": "green",
        "Cancelled": "red"
    }
};
