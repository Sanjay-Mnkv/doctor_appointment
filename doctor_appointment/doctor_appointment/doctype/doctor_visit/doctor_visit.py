import frappe
from frappe.model.document import Document


class DoctorVisit(Document):

    
    def validate(self):
        self.set_visit_date_in_child_tables()

    
    def on_submit(self):
        self.update_patient_master()

    
    def set_visit_date_in_child_tables(self):
        if not self.visit_date:
            return

        child_tables = [
            "vitals",
            "prescription",
            "lab_tests",
            "medical_record"
        ]

        for table in child_tables:
            for row in self.get(table) or []:
                row.visit_date = self.visit_date

    
    def update_patient_master(self):
        if not self.patient:
            return

        patient = frappe.get_doc("Patient", self.patient)

        
        for v in self.vitals:
            patient.append("vitals", {
                "bp": v.bp,
                "heart_rate": v.heart_rate,
                "temperature": v.temperature,
                "weight": v.weight,
                "height": v.height,
                "spo2": v.spo2,
                "visit_date": self.visit_date
            })

       
        for p in self.prescription:
            patient.append("prescription", {
                "medicine": p.medicine,
                "dosage": p.dosage,
                "frequency": p.frequency,
                "duration": p.duration,
                "instructions": p.instructions,
                "visit_date": self.visit_date
            })

        
        for l in self.lab_tests:
            patient.append("lab_tests", {
                "test_name": l.test_name,
                "result": l.result,
                "normal_range": l.normal_range,
                "status": l.status,
                "visit_date": self.visit_date
            })

        
        for m in self.medical_record:
            patient.append("medical_record", {
                "symptoms": m.symptoms,
                "diagnosis": m.diagnosis,
                "clinical_notes": m.clinical_notes,
                "follow_up_date": m.follow_up_date,
                "status": m.status,
                "visit_date": self.visit_date
            })

       
        patient.db_set("last_visit_date", self.visit_date, update_modified=False)

        patient.save(ignore_permissions=True)
