from math import ceil

import frappe
from frappe.utils import add_days,getdate, now_datetime

from pattudai.utils.assignment_progress import ACTIVE
from pattudai.utils.production_alerts import notify_production

CENTRAL = "Paavu Warehouse - PS&S"
LEAD_DAYS = 7

def check_all():
    names = frappe.get_all("Paavu Loom Assignment", 
        filters={"status":["in", ACTIVE]},
        pluck = "name")

    for name in names:
        paavu_replacement(name)

def paavu_replacement(name):

    assignment = frappe.get_doc("Paavu Loom Assignment", name)
    
    prev_status = assignment.replacement_status
    new_status = "Not Required"

    if forecast(assignment):
        new_status = arrange_paavu(assignment)
    
    assignment.replacement_status = new_status
    assignment.save(ignore_permissions=True)

    if prev_status != new_status:
        notify_production(assignment, new_status)

def forecast(assignment):
    
    today = getdate()
    weeks = max(1, (today-getdate(assignment.assigned_date)).days/7)

    woven = assignment.produced_qty - (assignment.opening_production or 0)
    average = woven/weeks

    assignment.average_weekly_production = average
    assignment.expected_exhaustion_date = None
    assignment.replacement_required_by = None

    if average <= 0:
        return

    days_left = ceil(assignment.remaining_qty * 7/ average)
    assignment.expected_exhaustion_date = add_days(today,days_left)
    assignment.replacement_required_by = add_days(today, days_left - LEAD_DAYS)

    if assignment.status in ["Near Completion", "Completed"]:
        return True
    
    return assignment.replacement_required_by <= today

def arrange_paavu(assignment):
    item = assignment.next_planned_paavu or assignment.paavu_item

    if frappe.db.exists("Serial No", {"item_code" : item, "warehouse": CENTRAL, "status" : "Active"}):
        return "Available"

    if assignment.work_order:
        return "Work Order Created"

    bom = frappe.get_value("BOM",{
        "item":item, "docstatus": 1, "is_active":1, "is_default": 1,
    })

    if not bom: 
        return "Replenishment Required"

    wo = frappe.new_doc("Work Order")
    wo.company = assignment.company
    wo.production_item = item
    wo.fg_warehouse = CENTRAL
    wo.bom_no = bom
    wo.qty = 1
    wo.planned_start_date = now_datetime()
    wo.custom_is_paavu_replacement = 1
    wo.custom_paavu_assignment = assignment.name
    wo.custom_weaver = assignment.supplier
    wo.insert()

    assignment.work_order = wo.name
    
    return "Work Order Created"