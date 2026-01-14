frappe.views.calendar["Appointment"] = {
    field_map: {
        start: "appointment_date",
        end: "appointment_date",
        id: "name",
        title: "patient",
        allDay: 1
    },

    get_events_method: "frappe.desk.calendar.get_events",

    filters: [
        {
            fieldtype: "Link",
            fieldname: "doctor",
            options: "Doctor",
            label: "Doctor"
        }
    ]
};
