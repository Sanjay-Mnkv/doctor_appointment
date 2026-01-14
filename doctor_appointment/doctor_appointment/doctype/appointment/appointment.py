import frappe
from frappe.model.document import Document
from frappe.utils import (
    getdate,
    today,
    get_time,
    now_datetime
)


class Appointment(Document):

    
    def validate(self):
        self.validate_date()
        self.validate_doctor_available_day()
        self.validate_doctor_working_time()
        self.validate_past_time_today()       # ✅ REAL-TIME CHECK
        self.validate_doctor_daily_limit()
        self.validate_duplicate_time_slot()

    
    def validate_date(self):
        if self.appointment_date:
            if getdate(self.appointment_date) < getdate(today()):
                frappe.throw("❌ Appointment date cannot be in the past")

    
    def validate_doctor_available_day(self):
        if not self.doctor or not self.appointment_date:
            return

        appointment_day = getdate(self.appointment_date).strftime("%A")

        available_days = frappe.get_all(
            "Doctor Available Day",
            filters={"parent": self.doctor},
            pluck="day"
        )

        if not available_days:
            frappe.throw("❌ Doctor available days not configured")

        if appointment_day not in available_days:
            frappe.throw(
                f"❌ Doctor is not available on <b>{appointment_day}</b><br>"
                f"✅ Available Days: <b>{', '.join(available_days)}</b>"
            )

    
    def validate_doctor_working_time(self):
        if not self.doctor or not self.appointment_time:
            return

        doctor_time = frappe.db.get_value(
            "Doctor",
            self.doctor,
            ["available_from", "available_to"],
            as_dict=True
        )

        if not doctor_time:
            return

        if not doctor_time.available_from or not doctor_time.available_to:
            frappe.throw("❌ Doctor working hours not configured")

        appointment_time = get_time(self.appointment_time)
        available_from = get_time(doctor_time.available_from)
        available_to = get_time(doctor_time.available_to)

        if appointment_time < available_from or appointment_time > available_to:
            frappe.throw(
                f"❌ Appointment time must be between "
                f"<b>{available_from}</b> and <b>{available_to}</b>"
            )

   
    def validate_past_time_today(self):
        if not self.appointment_date or not self.appointment_time:
            return

        
        if getdate(self.appointment_date) != getdate(today()):
            return

        current_time = now_datetime().time()
        appointment_time = get_time(self.appointment_time)

        if appointment_time < current_time:
            frappe.throw(
                "❌ You cannot book an appointment for a past time today"
            )

    
    def validate_doctor_daily_limit(self):
        if not self.doctor or not self.appointment_date or not self.patient:
            return

        is_emergency = frappe.db.get_value(
            "Patient",
            self.patient,
            "is_emergency"
        )

       
        if is_emergency:
            return

        max_patients = frappe.db.get_value(
            "Doctor",
            self.doctor,
            "max_patients"
        )

        if not max_patients:
            return

        booked_count = frappe.db.count(
            "Appointment",
            {
                "doctor": self.doctor,
                "appointment_date": self.appointment_date,
                "docstatus": ["<", 2],
                "name": ["!=", self.name]
            }
        )

        if booked_count >= max_patients:
            frappe.throw(
                f"❌ Doctor already has <b>{max_patients}</b> appointments on "
                f"<b>{self.appointment_date}</b><br>"
                f"🚑 Only emergency patients can be added further"
            )

   
    def validate_duplicate_time_slot(self):
        if not self.doctor or not self.appointment_date or not self.appointment_time:
            return

        exists = frappe.db.exists(
            "Appointment",
            {
                "doctor": self.doctor,
                "appointment_date": self.appointment_date,
                "appointment_time": self.appointment_time,
                "docstatus": ["<", 2],
                "name": ["!=", self.name]
            }
        )

        if exists:
            frappe.throw(
                "❌ This time slot is already booked for the selected doctor"
            )

    
    def on_submit(self):
        self.create_medical_record()

    def create_medical_record(self):
        if frappe.db.exists("Medical Record", {"appointment": self.name}):
            return

        record = frappe.new_doc("Medical Record")
        record.patient = self.patient
        record.doctor = self.doctor
        record.appointment = self.name
        record.visit_date = self.appointment_date
        record.is_emergency = frappe.db.get_value(
            "Patient", self.patient, "is_emergency"
        )
        record.status = "Open"
        record.insert(ignore_permissions=True)

    
    def on_cancel(self):
        frappe.db.set_value(
            "Medical Record",
            {"appointment": self.name},
            "status",
            "Closed"
        )
