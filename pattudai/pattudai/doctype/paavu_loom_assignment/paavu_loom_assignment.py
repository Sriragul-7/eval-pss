import frappe
from frappe.model.document import Document
from pattudai.utils.assignment_progress import ACTIVE, progress

class PaavuLoomAssignment(Document):

    def validate(self):
        if self.is_new():
            self.set_weaver_details()
            self.check_paavu()
            self.check_loom_is_free()
        
        progress(self)

    def set_weaver_details(self):
        weaver = frappe.get_doc("Weaver Profile", self.weaver)

        self.supplier = weaver.supplier
        self.company = weaver.company
        self.weaver_warehouse = weaver.weaver_warehouse

        self.loom_type = None

        for loom in weaver.loom_details:
            if loom.loom_id == self.loom_id and loom.status == "Active":
                self.loom_type = loom.loom_type
                break
        if not self.loom_type:
            frappe.throw("No Active Loom for the Weaver")


    def check_paavu(self):
        item = frappe.get_doc("Item", self.paavu_item)
        serial = frappe.get_doc("Serial No", self.paavu_serial_no)

        if item.custom_loom_type != self.loom_type:
            frappe.throw("Paavu is not suitable for this Loom Type")
        
        if serial.warehouse != self.weaver_warehouse:   
            frappe.throw("The Paavu does not exist in the Weaver Warehouse")
        
        if frappe.db.exists("Paavu Loom Assignment", {"paavu_serial_no" : self.paavu_serial_no}):
            frappe.throw("This Paavu is already assigned")
         
        self.capacity = item.custom_paavu_capacity
        self.replacement_threshold = item.custom_replacement_threshold       
        self.produced_qty = self.opening_production or 0
        self.finished_item = self.paavu_item.replace("PAV-", "SAR-")
    
    def check_loom_is_free(self):
        if frappe.db.exists("Paavu Loom Assignment",{
            "weaver":self.weaver,
            "loom_id":self.loom_id,
            "status":["in", ACTIVE],
        }):
            frappe.throw("Finish or Close the previous paavu on this Loom")
