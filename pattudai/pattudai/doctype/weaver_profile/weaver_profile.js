frappe.ui.form.on("Weaver Profile",{
    refresh(frm){
        frm.trigger("status")
    },

    status(frm){
        const suspended = frm.doc.status == "Suspended"
        frm.toggle_display("suspension_reason",suspended)
        frm.toggle_reqd("suspension_reason",suspended)
    }
})