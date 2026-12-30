import frappe

from erpnext.subcontracting.doctype.subcontracting_order.subcontracting_order import (
    get_mapped_subcontracting_receipt,
)

@frappe.whitelist()
def get_looms(supplier):
    return frappe.get_list(
        "Paavu Loom Assignment",
        filters={"supplier": supplier,},
        fields=["name", "loom_id", "remaining_qty"],
    )

@frappe.whitelist(methods=["POST"])
def collect(date, rows):
    rows = frappe.parse_json(rows)
    receipts = []

    for name in rows:
        assignment = frappe.get_doc("Paavu Loom Assignment", name)
        order = frappe.get_doc("Subcontracting Order", assignment.subcontracting_order)

        for row in order.items:
            if row.item_code == assignment.finished_item:
                order_row = row

        receipt = get_mapped_subcontracting_receipt(
            order.name, items=[{"name": order_row.name, "qty": int(rows[name])}]
        )
        receipt.posting_date = date
        receipt.set_posting_time = 1
        receipt.items[0].custom_paavu_assignment = name
        receipt.insert()

        receipts.append(receipt.name)

    return receipts