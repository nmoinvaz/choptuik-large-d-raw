"""Writes report_parts.json from the march table and ladder_8up_march74.py's output (logs/m74.log)."""
import csv
import json
import re

rows = list(csv.DictReader(open("D:/choptuik-ladder8/hp/data/ladder_8up_march.csv")))
own = max((r for r in rows if r["ties"] == "own"), key=lambda r: float(r["D"]))
log = open("logs/m74.log", encoding="utf-8").read()
value, spread = re.search(r"Delta at D 74: ([0-9.]+) \+- (\S+)", log).groups()
missed = re.search(r"misses by (.+)", log).group(1).strip()
first74 = next(r["Delta"] for r in rows if r["ties"] == "first" and float(r["D"]) == 74.0)
dm32 = f"{1.6359689697732 - float(value):.2g}"
dfo = f"{1.63592258331991 - float(value):.2g}"

parts = {
    "VERDICT_74": f"Tied to its own ratios it is solved up to D {float(own['D']):.2f} (Δ {own['Delta'][:14]}). D 74 itself was not "
                  f"reached: extrapolated, Δ(74) = {value[:11]} ± {spread}.",
    "OWN_74": f"""**D 74 with its own ties was not solved.** The march was stopped, to write up before the time cap, at D {float(own['D']):.5f}
(Δ {own['Delta'][:17]}, A {own['A']}, h3/h1 {own['h3/h1']}, |F| {own['|F|']}). The last points took 4 to 8 minutes each.

The own-tied minus first-tie difference is small and smooth, so `hp/ladder_8up_march74.py` extrapolates it to D 74
and adds it to the first march's value there. This is an extrapolation and not a solve.

| D 74, solution 6 | Δ | minus the extrapolation |
|---|---|---|
| extrapolated, own ties | {value[:13]} ± {spread} | |
| first-order meeting point from the D 74 state | 1.635922583320 | {dfo} |
| first march, D 59 state's ties | {first74[:14]} | {float(first74) - float(value):.2g} |
| M 32, kf 11 | 1.6359689697732 | {dm32} |

The ± is half the range over degrees 4 to 7, not an error bound. The test predicts the last solved point from rows one unit
or more below it: degrees 4 to 7 miss by {missed} (`logs/m74.log`, exit 0). `--mutate=delta` exits 1. The gap to D 74 is
about twice the test's.""",
    "SEVEN_WALK": """**7 is not solved on M 48.** Status: numerical evidence.

| try | D | outcome |
|---|---|---|
| walk, 6 directions held (`w766`) | 66 | \\|F\\| 2e-42 with s 1.4e-23 left, gains 9e25, next step 0.45; stopped after it only halved |
| direct start, M 32 state padded (`s74`) | 74 | no first step |
| direct start, index from 5 and 6 to the padded state (`s74`) | 74 | first step 0.227 |
| walk, 6 directions held (`w774b`) | 74 | gains 1e17, then 8e27 on the retaken directions; no point in 55 minutes, stopped |

At D 66 the walk's two points have Δ 1.690773 and 1.690985, A 7.8459 and 7.8454, h3/h1 0.2131. The M 32 value there is
1.690461. These are not solutions: s must vanish.

A direct start from M 32 cannot be expected to work. The two grids differ by about 3e-4 in Δ for 7 at D 66, and Newton's
radius on M 48 is near 3e-9 in the weighted unknowns.""",
    "CHECKS": open("report_checks.md", encoding="utf-8").read().rstrip(),
    "COMMENT": f"""Solution 8 near D 46 is not solved, and 9 and 10 were not tried.

Solution 6 is now solved on M 48, tied to its own tail ratios, from D 63 to {float(own['D']):.2f}. Extrapolated to D 74,
Δ = {value[:11]} ± {spread}; M 32 is {dm32} above that.

Solution 7 is not solved on M 48, so it stays an M 32 result.""",
}
json.dump(parts, open("report_parts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(parts["VERDICT_74"])
