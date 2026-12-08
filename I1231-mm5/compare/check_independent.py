"""Independent re-grade of the lifts: shares only the data files with compare_lifts.py (no code, no Decimal).

  python3 -B -I check_independent.py --table <delta_all.csv> --raw <root with I1231-*/> --compare <compare.csv> [--mutate=droplo]

Exact Fractions of the stored doubles; its own row choice (highest M with a pass 2 record that converged). It compares
|Delta_lift - Delta_table| and the verdict of every D with compare.csv to 3 digits. Exit 0 when all agree, 1 when any
differs (a mutation must make it exit 1).
"""
import argparse, csv, glob, json, os, re, sys
from fractions import Fraction

sys.dont_write_bytecode = True
ap = argparse.ArgumentParser()
ap.add_argument("--table", required=True); ap.add_argument("--raw", required=True)
ap.add_argument("--compare", required=True); ap.add_argument("--mutate", default="")
a = ap.parse_args()

tab = {}
for r in csv.DictReader(open(a.table)):
    tab[Fraction(r["D"])] = (Fraction(r["Delta"]), Fraction(r["err"]))
mine = {}
for p in glob.glob(os.path.join(a.raw, "I1231-*", "out", "lift_D*_points.jsonl")):
    D = re.search(r"lift_D(.+)_points", p).group(1)
    best = {}
    for l in open(p):
        if not l.strip():
            continue
        r = json.loads(l)
        if str(r.get("source", "")).startswith("pass 2") and r["converged"]:
            best[r["M"]] = r       # later records of the same M replace earlier ones
    if best:
        M = max(best)
        v = Fraction(best[M]["Delta"]) + (0 if a.mutate == "droplo" else Fraction(best[M]["Delta_lo"]))
        mine[D] = (M, v)
ref = {}
for row in csv.DictReader(open(a.compare)):
    if row["top"] == "yes":
        ref[row["D"]] = row
bad = 0
for D, (M, v) in sorted(mine.items(), key=lambda kv: Fraction(kv[0])):
    td, err = tab[Fraction(D)]
    diff = abs(v - td); r = diff / err
    ver = "OK" if r <= 1 else ("WATCH" if r <= 3 else "BAD")
    g = ref.get(D)
    if g is None:
        print(f"D {D}: independent has a top row (M {M}), compare.csv has none"); bad += 1; continue
    gd = float(g["abs_diff_vs_table"]); ok = int(g["M"]) == M and abs(float(diff) - gd) <= 1e-3 * gd and g["verdict"] == ver
    if not ok:
        bad += 1; print(f"D {D}: M {M} diff {float(diff):.4e} {ver} vs compare.csv M {g['M']} diff {gd:.4e} {g['verdict']}")
for D in ref:
    if D not in mine:
        print(f"D {D}: compare.csv has a top row, independent has none"); bad += 1
print(f"{len(mine)} D re-graded independently, {len(ref)} in compare.csv, {bad} disagree" + (f" (mutation {a.mutate})" if a.mutate else ""))
sys.exit(1 if bad else 0)
