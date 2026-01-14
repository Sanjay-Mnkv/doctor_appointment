import frappe
import re
from frappe.model.document import Document
from frappe.utils import getdate, today, nowdate


class Patient(Document):

    def validate(self):
        self.set_default_status()
        self.validate_required_fields()     
        self.validate_unique_patient_id()
        self.validate_patient_name()        
        self.warn_duplicate_patient_name() 
        self.validate_dob()
        self.calculate_age()
        self.validate_age_limit()
        self.validate_gender()
        self.validate_email()
        self.validate_unique_email()
        self.validate_phone()
        self.validate_unique_phone()
        self.validate_active_status()
        self.validate_address()
        self.validate_blood_group()
        self.validate_emergency()
        self.validate_last_visit_date()
        self.audit_log()

   
    
    
    def validate_required_fields(self):
        required_fields = {
            "Patient Name": self.patient_name,
            "Patient ID": self.patient_id,
            "Date of Birth": self.date_of_birth,
            "Gender": self.gender,
            "Phone Number": self.phone_number,
            "Address": self.address,
            "Emergency Contact Person": self.emergency_contact_name,
            "Emergency Contact Number": self.emergency_contact_number
        }

        missing = []

        for label, value in required_fields.items():
            if value is None or (isinstance(value, str) and not value.strip()):
                missing.append(label)

        if missing:
            frappe.throw(
                "❌ <b>Cannot save Patient</b><br><br>"
                "<b>The following fields are mandatory:</b><br>"
                + "<br>".join(missing)
            )

    
    def set_default_status(self):
        if not self.status:
            self.status = "Inactive"

    
    def validate_unique_patient_id(self):
        if self.patient_id and frappe.db.exists(
            "Patient",
            {"patient_id": self.patient_id, "name": ["!=", self.name]}
        ):
            frappe.throw(f"❌ Patient ID <b>{self.patient_id}</b> already exists")

    
    def validate_patient_name(self):
        if not re.match(r'^[A-Za-z\s]+$', self.patient_name.strip()):
            frappe.throw("❌ Patient Name must contain only letters and spaces")

   
    def warn_duplicate_patient_name(self):
        if frappe.db.exists(
            "Patient",
            {"patient_name": self.patient_name, "name": ["!=", self.name]}
        ):
            frappe.msgprint(
                "⚠️ Patient with the same name already exists. "
                "Please verify age, phone number, or ID before proceeding.",
                alert=True
            )

    def validate_dob(self):
        dob = getdate(self.date_of_birth)
        if dob > getdate(today()):
            frappe.throw("❌ Date of Birth cannot be in the future")

   
    def calculate_age(self):
        dob = getdate(self.date_of_birth)
        today_date = getdate(today())

        self.age = today_date.year - dob.year - (
            (today_date.month, today_date.day) < (dob.month, dob.day)
        )

    def validate_age_limit(self):
        if self.age and self.age > 120:
            frappe.throw("❌ Age cannot be greater than 120 years")

    
    def validate_gender(self):
        if self.gender not in ["Male", "Female", "Other"]:
            frappe.throw("❌ Invalid Gender selected")

   
    def validate_email(self):
        if self.email:
            pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
            if not re.match(pattern, self.email.strip()):
                frappe.throw("❌ Invalid Email format")

    def validate_unique_email(self):
        if self.email and frappe.db.exists(
            "Patient",
            {"email": self.email, "name": ["!=", self.name]}
        ):
            frappe.throw("❌ Email already exists for another patient")

    
    def validate_phone(self):
        if self.phone_number:
            if not self.phone_number.isdigit():
                frappe.throw("❌ Phone number must contain only digits")
            if len(self.phone_number) != 10:
                frappe.throw("❌ Phone number must be exactly 10 digits")

    def validate_unique_phone(self):
        if self.phone_number and frappe.db.exists(
            "Patient",
            {"phone_number": self.phone_number, "name": ["!=", self.name]}
        ):
            frappe.throw("❌ Phone number already exists for another patient")

   
    def validate_active_status(self):
        if self.status == "Active":
            required = {
                "Patient Name": self.patient_name,
                "Date of Birth": self.date_of_birth,
                "Gender": self.gender,
                "Phone Number": self.phone_number,
                "Address": self.address,
                "Emergency Contact Person": self.emergency_contact_name,
                "Emergency Contact Number": self.emergency_contact_number
            }

            missing = [
                label for label, value in required.items()
                if value is None or (isinstance(value, str) and not value.strip())
            ]

            if missing:
                frappe.throw(
                    "❌ Cannot activate Patient.<br><br>"
                    "<b>Missing mandatory fields:</b><br>"
                    + "<br>".join(missing)
                )

   
    def validate_address(self):
        address = self.address.strip()

        if len(address) < 10:
            frappe.throw("❌ Address must be at least 10 characters long")

        if not re.search(r'[A-Za-z]', address):
            frappe.throw("❌ Address must contain alphabetic characters")

        if re.search(r'[<>@$%^*_=+{}\[\]|\\]', address):
            frappe.throw("❌ Address contains invalid special characters")

   
    def validate_blood_group(self):
        allowed = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
        if self.blood_group and self.blood_group not in allowed:
            frappe.throw("❌ Invalid Blood Group selected")

   
    def validate_emergency(self):
        if self.is_emergency and self.status != "Active":
            frappe.throw("❌ Emergency patient must be Active")

        if self.emergency_contact_number:
            if not self.emergency_contact_number.isdigit():
                frappe.throw("❌ Emergency contact number must contain only digits")
            if len(self.emergency_contact_number) != 10:
                frappe.throw("❌ Emergency contact number must be exactly 10 digits")
            if self.emergency_contact_number == self.phone_number:
                frappe.throw(
                    "❌ Emergency contact number cannot be same as patient phone number"
                )

    
    def validate_last_visit_date(self):
        if self.last_visit_date and getdate(self.last_visit_date) > getdate(today()):
            frappe.throw("❌ Last Visit Date cannot be in the future")

   
    def audit_log(self):
        if self.is_new():
            frappe.logger().info(
                f"New Patient Created: {self.patient_name} on {nowdate()}"
            )
