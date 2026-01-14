import frappe
import re
from frappe.model.document import Document


class Doctor(Document):

    def validate(self):
        self.validate_email()
        self.validate_phone()
        self.validate_required_fields_for_active()
        self.validate_unique_doctor_id()

    def validate_email(self):
        if self.email:
            pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
            if not re.match(pattern, self.email):
                frappe.throw("Invalid Email format")

    def validate_department(self):
         if self.department:
            dept_status = frappe.db.get_value(
            "Department", self.department, "status"
            )
            if dept_status == "Inactive":
                frappe.throw("Cannot assign doctor to an inactive department")


    def validate_phone(self):
        if self.phone_number:
            if not self.phone_number.isdigit() or len(self.phone_number) != 10:
                frappe.throw("Phone Number must contain exactly 10 digits")

    def validate_required_fields_for_active(self):
        if self.status == "Active":
            if not self.department or not self.specialization:
                frappe.throw(
                    "Department and Specialization are required to set status as Active"
                )

    def validate_unique_doctor_id(self):
        if self.doctor_id:
            existing = frappe.db.exists(
                "Doctor",
                {
                    "doctor_id": self.doctor_id,
                    "name": ["!=", self.name]
                }
            )
            if existing:
                frappe.throw("Doctor ID must be unique")

