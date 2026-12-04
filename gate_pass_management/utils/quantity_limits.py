"""How much of a document may still go on a Gate Pass.

Sales Order, Delivery Note and Sales Invoice rows that carry the same goods are
treated as one tree, using the links ERPNext already stores. A gate pass against
any of them uses up the others. Everything is compared in stock units.
"""

import frappe
from frappe import _
from frappe.utils import flt

TOLERANCE = 0.001

# child row doctype -> [(link field, parent row doctype)]
PARENTS = {
	"Delivery Note Item": [("so_detail", "Sales Order Item"), ("si_detail", "Sales Invoice Item")],
	"Sales Invoice Item": [("so_detail", "Sales Order Item"), ("dn_detail", "Delivery Note Item")],
}
# Goods already received in ERPNext count as used.
RECEIVED = {"Purchase Order Item", "Subcontracting Order Item"}
# Goods delivered beyond the ordered quantity raise the limit of the parent row.
DELIVERED = {"Sales Order Item", "Sales Invoice Item"}


def _row_doctype(doctype):
	return frappe.get_meta(doctype).get_field("items").options


def _row(doctype, name):
	return frappe.db.get_value(doctype, name, "*", as_dict=True)


def _factor(row):
	return flt(row.get("conversion_factor")) or 1.0


def _ancestors(node):
	"""The row itself and every row it was made from."""
	seen, todo = [], [node]
	while todo:
		current = todo.pop()
		if current in seen:
			continue
		seen.append(current)
		for field, parent_doctype in PARENTS.get(current[0], []):
			parent = frappe.db.get_value(current[0], current[1], field)
			if parent:
				todo.append((parent_doctype, parent))
	return seen


def _descendants(node):
	"""The row itself and every row made from it."""
	seen, todo = set(), [node]
	while todo:
		current = todo.pop()
		if current in seen:
			continue
		seen.add(current)
		for child_doctype, links in PARENTS.items():
			for field, parent_doctype in links:
				if parent_doctype == current[0]:
					for name in frappe.get_all(
						child_doctype, filters={field: current[1], "docstatus": ["<", 2]}, pluck="name"
					):
						todo.append((child_doctype, name))
	return seen


def _used(node, direction, exclude, lock=False):
	names = [name for _doctype, name in _descendants(node)]
	item, gate_pass = frappe.qb.DocType("Gate Pass Item"), frappe.qb.DocType("Gate Pass")
	query = (
		frappe.qb.from_(item)
		.inner_join(gate_pass)
		.on(gate_pass.name == item.parent)
		.select(item.qty, item.conversion_factor)
		.where(item.source_row.isin(names) & (gate_pass.docstatus == 1))
	)
	if exclude:
		query = query.where(gate_pass.name != exclude)
	if node[0] == "Stock Entry Detail":
		# A transfer leaves one gate and enters another.
		query = query.where(gate_pass.direction == direction)
	if lock:
		query = query.for_update()
	return sum(flt(r.qty) * _factor(r) for r in query.run(as_dict=True))


def _left(node, direction, exclude, lock=False):
	row = _row(*node)
	if not row:
		return 0.0
	factor = _factor(row)
	capacity = abs(flt(row.qty)) * factor
	if node[0] in DELIVERED:
		capacity = max(capacity, flt(row.get("delivered_qty")) * factor)
	used = _used(node, direction, exclude, lock)
	if node[0] in RECEIVED:
		used = max(used, flt(row.get("received_qty")) * factor)
	return capacity - used


def remaining(doctype, name, direction, exclude=None):
	"""{row: source_qty, consumed, pending} in the document's own unit."""
	row_doctype = _row_doctype(doctype)
	out = {}
	for row in frappe.get_all(
		row_doctype, filters={"parent": name, "parenttype": doctype}, fields=["*"], order_by="idx asc"
	):
		left = min(_left(n, direction, exclude) for n in _ancestors((row_doctype, row.name)))
		qty = abs(flt(row.qty))
		pending = max(0.0, flt(left / _factor(row), 6))
		pending = min(pending, qty)
		out[row.name] = {
			"source_qty": qty,
			"consumed": flt(qty - pending, 6),
			"pending": pending,
		}
	return out


def validate(doc, method=None):
	_check(doc)


def before_submit(doc, method=None):
	_check(doc, lock=True)


def _check(doc, lock=False):
	wanted, labels = {}, {}
	for row in doc.get("items"):
		if not row.source_row:
			continue
		meta_doctype = row.source_doctype or doc.source_doctype
		if not meta_doctype or not frappe.get_meta(meta_doctype).has_field("items"):
			continue
		row_doctype = _row_doctype(meta_doctype)
		source = _row(row_doctype, row.source_row)
		if not source or source.parent != row.source_document:
			frappe.throw(
				_("Row {0}: the linked line was not found on {1}.").format(row.idx, row.source_document)
			)
		if row.item_code != source.item_code:
			frappe.throw(
				_("Row {0}: the item must be {1}, as on {2}.").format(
					row.idx, source.item_code, row.source_document
				)
			)
		if abs(_factor(row) - _factor(source)) > 1e-6 or row.uom != (source.get("uom") or source.get("stock_uom")):
			frappe.throw(_("Row {0}: the unit must be the same as on {1}.").format(row.idx, row.source_document))
		if flt(row.qty) < 0:
			frappe.throw(_("Row {0}: Qty cannot be negative.").format(row.idx))
		for node in _ancestors((row_doctype, row.source_row)):
			wanted[node] = wanted.get(node, 0) + flt(row.qty) * _factor(source)
			labels.setdefault(node, (row, _factor(source)))

	if lock:
		# Sorted, so two users always lock in the same order.
		for row_doctype, name in sorted(wanted):
			frappe.db.get_value(row_doctype, name, "name", for_update=True)

	for node, qty in wanted.items():
		left = max(0.0, _left(node, doc.direction, doc.name, lock))
		if qty > left + TOLERANCE:
			row, factor = labels[node]
			frappe.throw(
				_("Row {0}: {1} - only {2} {3} is left to gate pass, but {4} was entered.").format(
					row.idx, row.item_code, flt(left / factor, 3), row.uom, flt(qty / factor, 3)
				),
				title=_("Quantity is too high"),
			)
