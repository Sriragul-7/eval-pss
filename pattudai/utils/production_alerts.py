from html import escape

import frappe

ROLES = ["Pattudai Production Manager", "Managing Director"]
ALERTS = ["Near Completion", "Completed", "Replenishment Required", "Work Order Created", "Availiable"]

def notify_production(assignment, status):
    if status not in ALERTS:
        return
    
    message = f"{assignment.supplier} / {assignment.loom_id} - {status} ({assignment.produced_qty}/{assignment.capacity})"

    users = frappe.get_all("Has Role",
        filters={
            "role" : ["in", ROLES],
            "parenttype": "User"
        },
        pluck="parent",
        distinct=True
    )

    for user in users:
        frappe.publish_realtime(
            "msgprint",
            {"title": "Paavu Production Alert", "message": escape(message)},
            user=user,
            after_commit=True
        )