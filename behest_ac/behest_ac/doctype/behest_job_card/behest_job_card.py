import frappe
from frappe.model.document import Document
from frappe.utils import cint, flt

SIZES = ("s", "m", "l", "xl", "2xl", "3xl", "4xl")


class BehestJobCard(Document):
	def autoname(self):
		if not cint(self.job_no):
			last = frappe.db.sql("select max(job_no) from `tabBehest Job Card`")[0][0]
			self.job_no = cint(last) + 1
		self.name = f"JOB-{cint(self.job_no)}"

	def validate(self):
		if self.name != f"JOB-{cint(self.job_no)}":
			frappe.throw("Job No cannot be changed after saving.")
		values = [self.total_meter] + [self.get(p + s) for p in ("r_", "q_") for s in SIZES]
		if any(flt(v) < 0 for v in values):
			frappe.throw("Quantities cannot be negative.")
		self.ratio_total = sum(cint(self.get("r_" + s)) for s in SIZES)
		self.total_qty = sum(cint(self.get("q_" + s)) for s in SIZES)
		self.cutting_average = flt(self.total_meter) / self.total_qty if self.total_qty else 0
