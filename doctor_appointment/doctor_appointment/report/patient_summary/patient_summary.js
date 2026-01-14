// Copyright (c) 2026, Sanjay and contributors
// For license information, please see license.txt
/* eslint-disable */


frappe.query_reports["Patient Summary"] = {
    filters: [

        {
            fieldname: "patient_id",
            label: "Patient ID",
            fieldtype: "Data"
        },

        {
            fieldname: "phone_number",
            label: "Phone Number",
            fieldtype: "Data"
        },

        {
            fieldname: "status",
            label: "Status",
            fieldtype: "Select",
            options: "\nActive\nInactive",
            default: "Active"
        },

        {
            fieldname: "gender",
            label: "Gender",
            fieldtype: "Select",
            options: "\nMale\nFemale\nOther"
        },

        {
            fieldname: "blood_group",
            label: "Blood Group",
            fieldtype: "Select",
            options: "\nA+\nA-\nB+\nB-\nO+\nO-\nAB+\nAB-"
        },

        {
            fieldname: "age_from",
            label: "Age From",
            fieldtype: "Int"
        },

        {
            fieldname: "age_to",
            label: "Age To",
            fieldtype: "Int"
        },

        {
            fieldname: "last_visit_from",
            label: "Last Visit From",
            fieldtype: "Date"
        },

        {
            fieldname: "last_visit_to",
            label: "Last Visit To",
            fieldtype: "Date"
        },

        {
            fieldname: "is_emergency",
            label: "Emergency Only",
            fieldtype: "Check"
        }
    ]
};
