# Copyright (c) 2026, Sanjay and contributors
# For license information, please see license.txt

# import frappe


def execute(filters=None):
	columns, data = [], []
	return columns, data
import frappe

def execute(filters=None):
    columns = get_columns()
    data = get_data()
    return columns, data


def get_columns():
    return [
        {
            "label": "Doctor",
            "fieldname": "doctor",
            "fieldtype": "Link",
            "options": "Doctor",
            "width": 200
        },
        {
            "label": "Total Appointments",
            "fieldname": "total",
            "fieldtype": "Int",
            "width": 150
        },
        {
            "label": "Scheduled",
            "fieldname": "scheduled",
            "fieldtype": "Int",
            "width": 120
        },
        {
            "label": "Completed",
            "fieldname": "completed",
            "fieldtype": "Int",
            "width": 120
        },
        {
            "label": "Cancelled",
            "fieldname": "cancelled",
            "fieldtype": "Int",
            "width": 120
        }
    ]


def get_data():
    doctors = frappe.get_all("Doctor", pluck="name")
    result = []

    for doctor in doctors:
        total = frappe.db.count("Appointment", {"doctor": doctor})
        scheduled = frappe.db.count("Appointment", {"doctor": doctor, "status": "Scheduled"})
        completed = frappe.db.count("Appointment", {"doctor": doctor, "status": "Completed"})
        cancelled = frappe.db.count("Appointment", {"doctor": doctor, "status": "Cancelled"})

        result.append({
            "doctor": doctor,
            "total": total,
            "scheduled": scheduled,
            "completed": completed,
            "cancelled": cancelled
        })

    return result
