"""The two tables of notes/RT_LARGE_D.md from the CSVs."""
import csv, os
R = os.path.expanduser("~/Source/choptuik-1328d/")
def sci(x, n=1):
    if x in ("", "0.0"): return "0"
    m, e = ("%.*e" % (n, float(x))).split("e")
    return f"{m.replace('-', '−')}e{int(e)}".replace("e-", "e−")
print("| D | Δ, constants in double-double | Δ, constants in the solve's precision | change |\n|---|---|---|---|")
for r in csv.DictReader(open(R + "solver/rt/data/rt_constants.csv")):
    print(f"| {r['D']} | {r['Delta_dd_constants'][:26]} | {r['Delta'][:26]} | {sci(r['change'])} |")
last = {}
for r in csv.DictReader(open(R + "solver/rt/data/rt_large_D.csv")):
    last[r["log"]] = r
print("\n| D | Δ | Δ − delta_all.csv | its err | left out | they can move Δ by | constraint | s |\n|---|---|---|---|---|---|---|---|")
for n, r in sorted(last.items(), key=lambda k: float(k[1]["D"])):
    p = n.split("_")
    if len(p) == 3 and p[0] in ("n", "s") and p[2] == "qd" and r["stage_ends"] == "done":
        d = sci(r["measured_difference"]) if r["measured_difference"] else "–"
        print(f"| {r['D']} | {r['Delta'][:23]} | {d} | {sci(r['ref_err'], 0) if r['ref_err'] else '–'} | {r['left_out']} | "
              f"{sci(r['first_order_estimate']) if r['left_out'] != '0' else '–'} | {sci(r['constraint'])} | {float(r['seconds']):.0f} |")
