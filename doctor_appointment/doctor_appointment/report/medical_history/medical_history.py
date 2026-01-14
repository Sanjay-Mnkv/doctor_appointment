# Copyright (c) 2026, Sanjay
# For license information, please see license.txt
import frappe
from frappe.utils import today, add_days

def execute(filters=None):
    if not filters:
        filters = {}
    
    columns = get_columns()
    data = get_data(filters)
    return columns, data

def get_columns():
    return [
        {"label": "Visit Date", "fieldname": "visit_date", "fieldtype": "Date", "width": 100},
        {"label": "Patient", "fieldname": "patient", "fieldtype": "Data", "width": 150},
        {"label": "Doctor", "fieldname": "doctor", "fieldtype": "Data", "width": 150},
        {"label": "Vitals", "fieldname": "vitals", "fieldtype": "Data", "width": 200},
        {"label": "Prescription", "fieldname": "prescription", "fieldtype": "Data", "width": 200},
        {"label": "Lab Tests", "fieldname": "lab_tests", "fieldtype": "Data", "width": 200},
        {"label": "Medical Record", "fieldname": "medical_record", "fieldtype": "Data", "width": 250},
    ]

def get_data(filters):
    conditions = []
    
    if filters.get("patient"):
        conditions.append("dv.patient = %(patient)s")
    if filters.get("doctor"):
        conditions.append("dv.doctor = %(doctor)s")
    if filters.get("from_date"):
        conditions.append("dv.visit_date >= %(from_date)s")
    if filters.get("to_date"):
        conditions.append("dv.visit_date <= %(to_date)s")
    
    where_clause = ""
    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)
    
    visits = frappe.db.sql(f"""
        SELECT
            dv.name as visit_name,
            dv.patient,
            dv.doctor,
            dv.visit_date
        FROM `tabDoctor Visit` dv
        {where_clause}
        ORDER BY dv.visit_date DESC
    """, filters, as_dict=True)
    
    data = []
    
    for visit in visits:
        # Get Vitals
        vitals = frappe.db.get_all("Vitals",
            filters={"parent": visit.visit_name, "parenttype":"Doctor Visit"},
            fields=["bp", "heart_rate", "temperature", "weight", "height", "spo2"]
        )
        vitals_str = "; ".join([f"BP:{v['bp']} HR:{v['heart_rate']} Temp:{v['temperature']} W:{v['weight']} H:{v['height']} SpO2:{v['spo2']}" for v in vitals])
        
        # Get Prescription
        prescriptions = frappe.db.get_all("Prescription",
            filters={"parent": visit.visit_name, "parenttype":"Doctor Visit"},
            fields=["medicine", "dosage", "frequency", "duration", "instructions"]
        )
        prescription_str = "; ".join([f"{p['medicine']} {p.get('dosage','')} {p.get('frequency','')} {p.get('duration','')} {p.get('instructions','')}" for p in prescriptions])
        
        # Get Lab Tests
        lab_tests = frappe.db.get_all("Lab Tests",
            filters={"parent": visit.visit_name, "parenttype":"Doctor Visit"},
            fields=["test_name", "result", "normal_range", "status"]
        )
        lab_tests_str = "; ".join([f"{l['test_name']} ({l.get('result','')}) [{l.get('status','')}] Range:{l.get('normal_range','')}" for l in lab_tests])
        
        # Get Medical Record
        medical_records = frappe.db.get_all("Medical Record",
            filters={"parent": visit.visit_name, "parenttype":"Doctor Visit"},
            fields=["symptoms", "diagnosis", "clinical_notes", "follow_up_date", "status"]
        )
        medical_record_str = "; ".join([f"Symptoms:{m['symptoms']} Diagnosis:{m['diagnosis']} Notes:{m['clinical_notes']} FollowUp:{m.get('follow_up_date','')} Status:{m['status']}" for m in medical_records])
        
        data.append({
            "visit_date": visit.visit_date,
            "patient": visit.patient,
            "doctor": visit.doctor,
            "vitals": vitals_str,
            "prescription": prescription_str,
            "lab_tests": lab_tests_str,
            "medical_record": medical_record_str
        })
    
    return data
