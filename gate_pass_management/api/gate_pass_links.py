"""Gate Passes linked to a Delivery Note, Stock Entry, Purchase Receipt or Purchase Invoice."""

import frappe

DOCTYPES = ("Delivery Note", "Stock Entry", "Purchase Receipt", "Purchase Invoice")


@frappe.whitelist()
def get_gate_passes(doctype: str, name: str) -> list[str]:
	"""Gate Passes, not cancelled, that this user may open."""
	if doctype not in DOCTYPES or not frappe.has_permission("Gate Pass", "read"):
		return []
	frappe.has_permission(doctype, "read", name, throw=True)

	names = set()
	if frappe.get_meta(doctype).has_field("custom_gate_pass"):
		linked = frappe.db.get_value(doctype, name, "custom_gate_pass")
		if linked:
			names.add(linked)
	names.update(
		frappe.get_all(
			"Gate Pass Item",
			filters={"source_doctype": doctype, "source_document": name},
			pluck="parent",
			distinct=True,
		)
	)
	if not names:
		return []

	return frappe.get_list(
		"Gate Pass",
		filters={"name": ["in", list(names)], "docstatus": ["<", 2]},
		pluck="name",
		order_by="creation desc",
	)
