// View -> Gate Pass, shown only when this document has a Gate Pass.
["Delivery Note", "Stock Entry", "Purchase Receipt", "Purchase Invoice"].forEach((doctype) => {
	frappe.ui.form.on(doctype, {
		refresh(frm) {
			if (frm.is_new()) return;
			frappe.call({
				method: "gate_pass_management.api.gate_pass_links.get_gate_passes",
				args: { doctype: frm.doctype, name: frm.doc.name },
				callback({ message }) {
					const names = message || [];
					if (!names.length || frm.doc.name !== frm.docname) return;
					frm.add_custom_button(
						__("Gate Pass"),
						() => {
							if (names.length === 1) {
								frappe.set_route("Form", "Gate Pass", names[0]);
							} else {
								frappe.route_options = { name: ["in", names] };
								frappe.set_route("List", "Gate Pass");
							}
						},
						__("View")
					);
				},
			});
		},
	});
});
