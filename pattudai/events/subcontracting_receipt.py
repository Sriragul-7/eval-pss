import frappe

from pattudai.utils.assignment_progress import ACTIVE
from pattudai.utils.production_alerts import notify_production

def check_receipt(doc, method=None):
    for row in doc.items:
        if not row.custom_paavu_assignment:
            continue
        
        assignment = frappe.get_doc("Paavu Loom Assignment", row.custom_paavu_assignment)

        if assignment.status not in ACTIVE:
            frappe.throw(f"Row {row.idx} is {assignment.status}")
        
        if assignment.produced_qty + row.qty > assignment.capacity:
            frappe.throw(f"Row {row.idx} have more than Paavu Capacity")

def update_production(doc, method=None):

    for row in doc.items:
        if not row.custom_paavu_assignment:
            continue
        
        assignment = frappe.get_doc("Paavu Loom Assignment", row.custom_paavu_assignment)

        prev_status = assignment.status

        if method == "on_submit":
            assignment.produced_qty += row.qty
        else:
            assignment.produced_qty -= row.qty
        
        assignment.save(ignore_permissions=True)

        if prev_status != assignment.status:
            notify_production(assignment, assignment.status)
        
        frappe.enqueue(
            "pattudai.utils.paavu_replacement.paavu_replacement",
            name=assignment.name,
            enqueue_after_commit = True,
        )
