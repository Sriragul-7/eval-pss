frappe.ui.form.on("Paavu Loom Assignment",{
    setup(frm){
        frm.set_query("paavu_item",function(){
            return {
                filters:{
                    custom_is_paavu:1, 
                    custom_loom_type: frm.doc.loom_type
                }}
        });

        frm.set_query("next_planned_paavu", function(){
            return {
                filters:{
                    custom_is_paavu:1, 
                    custom_loom_type: frm.doc.loom_type
                }}
        });
        
        frm.set_query("subcontracting_order", function(){
            return {
                filters:{
                    supplier:frm.doc.supplier,
                    docstatus:1
                }
            }
        });
        frm.set_query("paavu_serial_no", function(){
            return{
                filters:{
                    item_code:frm.doc.paavu_item,
                    warehouse:frm.doc.weaver_warehouse,
                    status: "Active",
                }
            }
        })
    }
})