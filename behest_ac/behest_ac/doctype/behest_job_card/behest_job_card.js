const SIZES = ["s", "m", "l", "xl", "2xl", "3xl", "4xl"];

function totals(frm) {
	const sum = (p) => SIZES.reduce((t, s) => t + cint(frm.doc[p + s]), 0);
	const qty = sum("q_");
	frm.set_value("ratio_total", sum("r_"));
	frm.set_value("total_qty", qty);
	frm.set_value("cutting_average", qty ? flt(frm.doc.total_meter) / qty : 0);
}

const events = { total_meter: totals };
SIZES.forEach((s) => { events["r_" + s] = totals; events["q_" + s] = totals; });
frappe.ui.form.on("Behest Job Card", events);
