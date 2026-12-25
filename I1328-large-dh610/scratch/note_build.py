"""Writes notes/RT_LARGE_D.md: the text below with the two tables made from the CSVs."""
import csv, os, sys
R = os.path.expanduser("~/Source/choptuik-1328d/")
def sci(x, n=1):
    if x in ("", "0.0"): return "0"
    m, e = ("%.*e" % (n, float(x))).split("e")
    return f"{m.replace('-', '−')}e{int(e)}".replace("e-", "e−")
def rows(name): return list(csv.DictReader(open(R + "solver/rt/data/" + name)))
CON = {"15.50", "30.46", "40.02"}
con = [f"| {float(r['D']):.2f} | {r['Delta_dd_constants'][:26]} | {r['Delta'][:26]} | {sci(r['change'])} |" for r in rows("rt_constants.csv") if f"{float(r['D']):.2f}" in CON]
KEEP = {"15.5", "20.043653", "30.464812", "35.833229", "40.020065", "63.70336", "72", "82", "90", "100"}
last = {}
for r in rows("rt_large_D.csv"): last[r["log"]] = r
walk = []
for n, r in sorted(last.items(), key=lambda k: float(k[1]["D"])):
    p = n.split("_")
    if len(p) == 3 and p[0] == "n" and p[2] == "qd" and r["stage_ends"] == "done":
        if r["D"] not in KEEP and "all" not in sys.argv: continue
        walk.append(f"| {r['D']} | {r['Delta'][:24]} | {sci(r['measured_difference'])} | {sci(r['ref_err'], 0)} | {r['undetermined']} | "
                    f"{sci(r['first_order_estimate']) if r['undetermined'] != '0' else '–'} | {sci(r['constraint'])} | {float(r['seconds']):.0f} |")
HARM = {"1e-40": "0.5", "1e-44": "2.5", "1e-48": "3.5", "1e-52": "4.5", "1e-55": "5.5"}
moved = {r["cut"]: r["measured_difference"] for r in rows("rt_large_D.csv") if r["log"] == "n_100_e_qd"}
cuts = []
for r in sorted(rows("rt_large_D.csv"), key=lambda r: -float(r["cut"])):
    if r["log"] == ("n_100_qd" if r["cut"] in ("1e-40", "1e-44", "1e-48") else "n_100_low_qd") and r["cut"] in HARM:
        cuts.append(f"| {sci(r['cut'], 0)} | {r['left_out']} | {HARM[r['cut']]} | {sci(r['measured_difference'])} | {sci(moved[r['cut']])} |")
text = open(os.path.join(os.path.dirname(__file__), "note_text.md")).read()
open(R + "notes/RT_LARGE_D.md", "w").write(text.replace("@CONSTANTS@", "\n".join(con)).replace("@WALK@", "\n".join(walk)).replace("@CUTS@", "\n".join(cuts)))
