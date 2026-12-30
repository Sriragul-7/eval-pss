import frappe
from frappe.model.document import Document


class WeaverProfile(Document):
    
    def validate(self):
        self.check_looms()
        self.create_warehouse()
        
    def check_looms(self):
        
        loom_ids = []
        active = 0

        for row in self.loom_details:
            row.loom_id = row.loom_id.strip().upper()

            if row.loom_id in loom_ids:
                frappe.throw(f"Duplicate loom Id {row.loom_id}")
            
            loom_ids.append(row.loom_id)

            if row.status == "Active":
                active += 1
        self.total_looms = len(self.loom_details)
        self.active_looms = active

    def create_warehouse(self):
        if self.weaver_warehouse:
            return
        
        name = frappe.db.get_value("Supplier", self.supplier, "supplier_name")
        
        warehouse = frappe.get_doc({"doctype":"Warehouse",
        "warehouse_name": name + " - Warehouse",
        "company": self.company,
        "parent_warehouse": "Weaver Warehouses - PS&S",
        })
        
        warehouse.insert(ignore_permissions = True)
        self.weaver_warehouse = warehouse.name
