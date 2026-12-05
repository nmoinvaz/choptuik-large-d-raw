"""Compact tables for REPORT.md from values.json and planted.json -> report_tables.md"""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(H, "values.json"))); P = json.load(open(os.path.join(H, "planted.json")))
G = {(r["Re"], r["Im"]): r for r in V["grid"]}
N = {lev: {(t["Re"], t["Im"]): t for t in P["variants"]["R9a"]["noise"][lev]["points"]} for lev in ("0.0", "0.15", "1.0")}
g = lambda s: f"{float(s):.2g}"
out = ["| Re D | Im D | real spread K56−K48 | planted, noise 0: err K48 / err K56 | planted 0.15σ (median of 5): err K48 / err K56 / spread | planted 1σ (median of 5): err K48 / err K56 / spread |", "|---|---|---|---|---|---|"]
for re in ("5", "10", "20", "50"):
    for im in ("0", "0.5", "1", "2", "4", "8"):
        a, b, c = N["0.0"][(re, im)], N["0.15"][(re, im)], N["1.0"][(re, im)]
        out.append(f"| {re} | {im} | {G[(re, im)]['spread']} | {g(a['err48_med'])} / {g(a['err56_med'])} | {g(b['err48_med'])} / {g(b['err56_med'])} / {g(b['spread_med'])} | {g(c['err48_med'])} / {g(c['err56_med'])} / {g(c['spread_med'])} |")
out.append("")
out.append("| Re D | real spread > 1e-12 | planted 0.15σ: K48 err > 1e-12 | K56 err > 1e-12 | spread > 1e-12 | planted 1σ: K48 err > 1e-12 | K56 err > 1e-12 | spread > 1e-12 |")
out.append("|---|---|---|---|---|---|---|---|")
cell = lambda c: "not reached" if c is None else f"{c['bracket'][1]}"
for re in ("5", "10", "20", "50"):
    r = V["crossings"][f"{re}|1e-12"]["Im"] or "not reached"
    row = [re, r]
    for lev in ("0.15", "1.0"):
        cr = P["variants"]["R9a"]["noise"][lev]["crossings"]
        row += [cell(cr[f"{re}|err48|1e-12"]), cell(cr[f"{re}|err56|1e-12"]), cell(cr[f"{re}|spread|1e-12"])]
    out.append("| " + " | ".join(row) + " |")
open(os.path.join(H, "report_tables.md"), "w").write("\n".join(out))
print("\n".join(out))
