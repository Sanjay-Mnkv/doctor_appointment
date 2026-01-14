import frappe
from frappe.model.document import Document

class Department(Document):
    def validate(self):
        
        if frappe.db.exists("Department", {"department_name": self.department_name, "name": ["!=", self.name]}):
            frappe.throw("Department Name must be unique")
        
        
        if self.department_head:
            doctor = frappe.get_doc("Doctor", self.department_head)
            if doctor.status != "Active":
                frappe.throw("Department Head must be an active doctor")
