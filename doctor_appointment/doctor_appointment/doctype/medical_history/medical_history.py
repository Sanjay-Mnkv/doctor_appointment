# Copyright (c) 2026, Sanjay and contributors
# For license information, please see license.txt

# Copyright (c) 2026
# For license information, please see license.txt

import frappe


def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    return columns, data


def get_columns():
    return [
        {
            "label": "Visit Date",
            "fieldname": "visit_date",
            "fieldtype": "Date",
            "width": 100
        },
        {
            "label": "Patient",
            "fieldname": "patient",
            "fieldtype": "Link",
            "options": "Patient",
            "width": 150
        },
        {
            "label": "Doctor",
            "fieldname": "doctor",
            "fieldtype": "Link",
            "options": "Doctor",
            "width": 150
        },
        {
            "label": "Symptoms",
            "fieldname": "symptoms",
            "fieldtype": "Data",
            "width": 200
        },
        {
            "label": "Diagnosis",
            "fieldname": "diagnosis",
            "fieldtype": "Data",
            "width": 200
        },
        {
            "label": "Blood Pressure",
            "fieldname": "bp",
            "fieldtype": "Data",
            "width": 120
        },
        {
            "label": "Heart Rate",
            "fieldname": "heart_rate",
            "fieldtype": "Int",
            "width": 100
        },
        {
            "label": "Medicines",
            "fieldname": "medicines",
            "fieldtype": "Data",
            "width": 250
        },
        {
            "label": "Lab Tests",
            "fieldname": "lab_tests",
            "fieldtype": "Data",
            "width": 250
        },
        {
            "label": "Status",
            "fieldname": "status",
            "fieldtype": "Data",
            "width": 100
        }
    ]


def get_data(filters):
    conditions = []
    values = {}

    if filters.get("patient"):
        conditions.append("dv.patient = %(patient)s")
        values["patient"] = filters["patient"]

    if filters.get("doctor"):
        conditions.append("dv.doctor = %(doctor)s")
        values["doctor"] = filters["doctor"]

    if filters.get("status"):
        conditions.append("dv.status = %(status)s")
        values["status"] = filters["status"]

    if filters.get("from_date"):
        conditions.append("dv.visit_date >= %(from_date)s")
        values["from_date"] = filters["from_date"]

    if filters.get("to_date"):
        conditions.append("dv.visit_date <= %(to_date)s")
        values["to_date"] = filters["to_date"]

    where_clause = " AND ".join(conditions)
    if where_clause:
        where_clause = "WHERE " + where_clause

    query = f"""
        SELECT
            dv.visit_date,
            dv.patient,
            dv.doctor,
            mr.symptoms,
            mr.diagnosis,
            v.bp,
            v.heart_rate,
            GROUP_CONCAT(DISTINCT p.medicine SEPARATOR ', ') AS medicines,
            GROUP_CONCAT(DISTINCT lt.test_name SEPARATOR ', ') AS lab_tests,
            dv.status
        FROM `tabDoctor Visit` dv
        LEFT JOIN `tabMedical Record` mr ON mr.parent = dv.name
        LEFT JOIN `tabVitals` v ON v.parent = dv.name
        LEFT JOIN `tabPrescription` p ON p.parent = dv.name
        LEFT JOIN `tabLab Tests` lt ON lt.parent = dv.name
        {where_clause}
        GROUP BY dv.name
        ORDER BY dv.visit_date DESC
    """

    return frappe.db.sql(query, values, as_dict=True)
