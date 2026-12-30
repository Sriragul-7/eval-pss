ACTIVE = ["Assigned", "In Production", "Near Completion"]

def progress(doc):

    produced = doc.produced_qty or 0
    capacity = doc.capacity

    doc.remaining_qty = capacity - produced
    doc.completion_percentage = produced * 100 / capacity
    doc.production_shortfall = 0

    if doc.remaining_qty == 0:
        doc.status = "Completed"
    
    elif doc.early_closure_requested:
        doc.status = "Closed"
        doc.production_shortfall = doc.remaining_qty
    
    elif doc.replacement_threshold and produced >= doc.replacement_threshold:
        doc.status = "Near Completion"
    
    elif produced > 0:
        doc.status = "In Production"
    
    else:
        doc.status = "Assigned"
    