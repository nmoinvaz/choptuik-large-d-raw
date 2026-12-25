"""Writes notes/RT_LARGE_D.md: the text below with the two tables made from the CSVs."""
import csv, os, sys
R = os.path.expanduser("~/Source/choptuik-1328d/")
def sci(x, n=1):
    if x in ("", "0.0"): return "0"
    m, e = ("%.*e" % (n, float(x))).split("e")
    return f"{m.replace('-', '−')}e{int(e)}".replace("e-", "e−")
def rows(name): return list(csv.DictReader(open(R + "solver/rt/data/" + name)))
con = [f"| {float(r['D']):.2f} | {r['Delta_dd_constants'][:26]} | {r['Delta'][:26]} | {sci(r['change'])} |" for r in rows("rt_constants.csv")]
last = {}
for r in rows("rt_large_D.csv"): last[r["log"]] = r
walk = []
for n, r in sorted(last.items(), key=lambda k: float(k[1]["D"])):
    p = n.split("_")
    if len(p) == 3 and p[0] == "n" and p[2] == "qd" and r["stage_ends"] == "done":
        if not r["measured_difference"] and "all" not in sys.argv: continue
        walk.append(f"| {r['D']} | {r['Delta'][:24]} | {sci(r['measured_difference'])} | {sci(r['ref_err'], 0)} | {r['undetermined']} | "
                    f"{sci(r['first_order_estimate']) if r['undetermined'] != '0' else '–'} | {sci(r['constraint'])} | {float(r['seconds']):.0f} |")
text = open(os.path.join(os.path.dirname(__file__), "note_text.md")).read()
open(R + "notes/RT_LARGE_D.md", "w").write(text.replace("@CONSTANTS@", "\n".join(con)).replace("@WALK@", "\n".join(walk)))
