# Copyright (c) 2026, Sanjay
# For license information, please see license.txt

import frappe


def execute(filters=None):
    if not filters:
        filters = {}

    columns = get_columns()
    data = get_data(filters)

    return columns, data


# --------------------------------------------------
# COLUMNS
# --------------------------------------------------
def get_columns():
    return [
        {
            "label": "Patient Name",
            "fieldname": "patient_name",
            "fieldtype": "Data",
            "width": 180
        },
        {
            "label": "Patient ID",
            "fieldname": "patient_id",
            "fieldtype": "Data",
            "width": 120
        },
        {
            "label": "Age",
            "fieldname": "age",
            "fieldtype": "Int",
            "width": 70
        },
        {
            "label": "Gender",
            "fieldname": "gender",
            "fieldtype": "Data",
            "width": 90
        },
        {
            "label": "Blood Group",
            "fieldname": "blood_group",
            "fieldtype": "Data",
            "width": 90
        },
        {
            "label": "Phone Number",
            "fieldname": "phone_number",
            "fieldtype": "Data",
            "width": 130
        },
        {
            "label": "Email",
            "fieldname": "email",
            "fieldtype": "Data",
            "width": 180
        },
        {
            "label": "Emergency",
            "fieldname": "is_emergency",
            "fieldtype": "Check",
            "width": 90
        },
        {
            "label": "Emergency Contact",
            "fieldname": "emergency_contact_number",
            "fieldtype": "Data",
            "width": 150
        },
        {
            "label": "Last Visit Date",
            "fieldname": "last_visit_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": "Status",
            "fieldname": "status",
            "fieldtype": "Data",
            "width": 90
        }
    ]


# --------------------------------------------------
# DATA FETCH WITH FILTERS
# --------------------------------------------------
def get_data(filters):
    conditions = []
    values = {}

    # Patient ID
    if filters.get("patient_id"):
        conditions.append("patient_id = %(patient_id)s")
        values["patient_id"] = filters["patient_id"]

    # Phone Number (Partial Search)
    if filters.get("phone_number"):
        conditions.append("phone_number LIKE %(phone_number)s")
        values["phone_number"] = f"%{filters['phone_number']}%"

    # Status
    if filters.get("status"):
        conditions.append("status = %(status)s")
        values["status"] = filters["status"]

    # Gender
    if filters.get("gender"):
        conditions.append("gender = %(gender)s")
        values["gender"] = filters["gender"]

    # Blood Group
    if filters.get("blood_group"):
        conditions.append("blood_group = %(blood_group)s")
        values["blood_group"] = filters["blood_group"]

    # Age Range
    if filters.get("age_from"):
        conditions.append("age >= %(age_from)s")
        values["age_from"] = filters["age_from"]

    if filters.get("age_to"):
        conditions.append("age <= %(age_to)s")
        values["age_to"] = filters["age_to"]

    # Last Visit Date Range
    if filters.get("last_visit_from"):
        conditions.append("last_visit_date >= %(last_visit_from)s")
        values["last_visit_from"] = filters["last_visit_from"]

    if filters.get("last_visit_to"):
        conditions.append("last_visit_date <= %(last_visit_to)s")
        values["last_visit_to"] = filters["last_visit_to"]

    # Emergency Only
    if filters.get("is_emergency"):
        conditions.append("is_emergency = 1")

    # Build WHERE clause
    where_clause = ""
    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    # Final Query
    return frappe.db.sql(
        f"""
        SELECT
            patient_name,
            patient_id,
            age,
            gender,
            blood_group,
            phone_number,
            email,
            is_emergency,
            emergency_contact_number,
            last_visit_date,
            status
        FROM `tabPatient`
        {where_clause}
        ORDER BY patient_name
        """,
        values,
        as_dict=True
    )
