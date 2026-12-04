"""Get Items From: pull items straight from a submitted document.

Works without Gate Pass Source records. The document types offered are listed
in SOURCES below.
"""

import json

import frappe
from frappe import _

from gate_pass_management.utils import quantity_limits

# direction None: the user picks In or Out on the form.
SOURCES = {
	"Purchase Order": {"direction": "In", "party_type": "Supplier"},
	"Subcontracting Order": {"direction": "In", "party_type": "Supplier", "uom_field": "stock_uom"},
	"Purchase Receipt": {
		"label": "Purchase Receipt (Return)",
		"direction": "Out",
		"party_type": "Supplier",
		"filters": {"is_return": 1},
	},
	"Sales Order": {"direction": "Out", "party_type": "Customer"},
	"Sales Invoice": {"direction": "Out", "party_type": "Customer", "filters": {"is_return": 0}},
	"Delivery Note": {"direction": "Out", "party_type": "Customer", "filters": {"is_return": 0}},
	"Stock Entry": {"direction": None, "party_type": "Company", "rate_field": "basic_rate"},
}


@frappe.whitelist()
def get_options():
	"""Document types this user can read, for the button group."""
	return [
		{
			"doctype": doctype,
			"label": source.get("label") or doctype,
			"direction": source["direction"],
			"party_type": source["party_type"],
			"filters": {"docstatus": 1, **source.get("filters", {})},
		}
		for doctype, source in SOURCES.items()
		if frappe.has_permission(doctype, "read")
	]


@frappe.whitelist()
def get_items(source_doctype: str, names: str | list, target_doc: str | dict):
	"""Return the open draft with the items of the chosen documents added."""
	source = SOURCES.get(source_doctype)
	if not source:
		frappe.throw(_("Items cannot be pulled from {0}.").format(source_doctype))

	names = list(dict.fromkeys(frappe.parse_json(names)))
	if not names:
		frappe.throw(_("Select at least one document."))

	values = json.loads(target_doc) if isinstance(target_doc, str) else target_doc
	if values.get("doctype") != "Gate Pass":
		frappe.throw(_("Items can only be added to a Gate Pass."))
	gp = frappe.get_doc(values)
	if gp.docstatus != 0:
		frappe.throw(_("Items can only be added to a draft Gate Pass."))
	gp.check_permission("create" if gp.is_new() else "write")

	# The form opens with one empty row.
	gp.items = [r for r in gp.items if r.item_code or r.item_name]

	direction = source["direction"] or gp.direction
	if not direction:
		frappe.throw(_("Select Direction (In or Out) first."))

	for name in names:
		_add_document(gp, source_doctype, source, direction, name)

	for idx, row in enumerate(gp.items, start=1):
		row.idx = idx
	return gp


def _add_document(gp, doctype, source, direction, name):
	doc = frappe.get_doc(doctype, name)
	doc.check_permission("read")
	if doc.docstatus != 1:
		frappe.throw(_("{0} {1} must be submitted first.").format(_(doctype), name))
	for field, value in source.get("filters", {}).items():
		if doc.get(field) != value:
			frappe.throw(_("{0} {1} cannot be used here.").format(_(doctype), name))

	party_type = source["party_type"]
	party = doc.get(frappe.scrub(party_type))
	linked = [r for r in gp.items if r.source_document]
	if linked:
		if any(r.source_doctype != doctype for r in linked):
			frappe.throw(_("All items must come from the same document type."))
		if (gp.party_type, gp.party) != (party_type, party):
			frappe.throw(
				_("{0} belongs to {1}, but this Gate Pass is for {2}. One Gate Pass covers one party.").format(
					name, party, gp.party
				)
			)
		if gp.company != doc.company:
			frappe.throw(_("All documents must belong to the same company."))

	pending = quantity_limits.remaining(doctype, name, direction, gp.name)
	present = {r.source_row for r in gp.items if r.source_row}
	added = skipped = 0

	for row in doc.items:
		info = pending.get(row.name)
		if not info or info["pending"] <= 0:
			continue
		if row.name in present:
			skipped += 1
			continue

		if doctype == "Stock Entry":
			warehouse = row.s_warehouse if direction == "Out" else row.t_warehouse
		else:
			warehouse = row.get("warehouse")

		gp.append(
			"items",
			{
				"item_code": row.item_code,
				"item_name": row.item_name,
				"uom": row.get(source.get("uom_field", "uom")),
				"conversion_factor": row.get("conversion_factor") or 1,
				"source_qty": abs(info["source_qty"]),
				"already_passed_qty": info["consumed"],
				"pending_qty": info["pending"],
				"qty": info["pending"],
				"accepted_qty": info["pending"],
				"rate": row.get(source.get("rate_field", "rate")),
				"warehouse": warehouse,
				"bom": row.get("bom"),
				"source_doctype": doctype,
				"source_document": name,
				"source_row": row.name,
			},
		)
		added += 1

	if not added:
		if skipped:
			frappe.throw(_("{0} is already on this Gate Pass.").format(name))
		frappe.throw(_("Nothing left to gate pass on {0}.").format(name))

	gp.source_type = None
	gp.source_doctype = doctype
	gp.direction = direction
	gp.company = doc.company
	gp.party_type = party_type
	gp.party = party
	if not linked:
		gp.source_document = name
		gp.source_document_date = doc.get("posting_date") or doc.get("transaction_date")
