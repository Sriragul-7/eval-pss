frappe.ui.form.on("Supplier", {
    refresh(frm) {
        if (frm.is_new()) {
            return;
        }

        frm.add_custom_button("Record Weekly Collection", function () {
            frappe.call({
                method: "pattudai.utils.weekly_collection.get_looms",
                args: { supplier: frm.doc.name },
                callback: function (r) {
                    show_dialog(r.message);
                },
            });
        });
    },
});

function show_dialog(looms) {
    const fields = [
        { label: "Collection Date", fieldname: "date", fieldtype: "Date", default: frappe.datetime.get_today(), reqd: 1 },
    ];

    for (const loom of looms) {
        fields.push({
            label: loom.loom_id + " (Left: " + loom.remaining_qty + ")",
            fieldname: loom.name,
            fieldtype: "Int",
        });
    }

    const dialog = new frappe.ui.Dialog({
        title: "Weekly Weaver Collection",
        fields: fields,
        primary_action_label: "Create Draft Receipts",
        primary_action: function (values) {
            const rows = {};

            for (const loom of looms) {
                if (values[loom.name]) {
                    rows[loom.name] = values[loom.name];
                }
            }

            frappe.call({
                method: "pattudai.utils.weekly_collection.collect",
                args: { date: values.date, rows: JSON.stringify(rows) },
                callback: function (r) {
                    dialog.hide();
                    frappe.msgprint("Draft receipts created: " + r.message.join(", "));
                },
            });
        },
    });

    dialog.show();
}