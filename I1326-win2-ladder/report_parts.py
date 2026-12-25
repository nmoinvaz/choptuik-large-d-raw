"""Writes report_parts.json from the march table and ties.py's check of the D 74 state (states/own_march/check74.json)."""
import csv
import json

import mpmath as mp

mp.mp.dps = 40
rows = list(csv.DictReader(open("D:/choptuik-ladder8/hp/data/ladder_8up_march.csv")))
at74 = {r["ties"]: r for r in rows if float(r["D"]) == 74.0}
own, first = at74["own"], at74["first"]
check = json.load(open("states/own_march/check74.json"))
value, moved = mp.mpf(own["Delta"]), mp.mpf(check["moved"])
order1, m32 = mp.mpf("1.63592258331991"), mp.mpf("1.6359689697732")
digits = mp.nstr(value, 16)
d1, d0, d32 = (mp.nstr(value - v, 3) for v in (order1, mp.mpf(first["Delta"]), m32))
closer = "the first-order value" if abs(value - order1) < abs(value - mp.mpf(first["Delta"])) else "the first march's value"
final = "final" if abs(moved) < mp.mpf("1e-9") else "not final"

parts = {
    "VERDICT_74": f"Tied to its own ratios, **Δ at D 74 is {digits}** ({final}: one more round moves it {mp.nstr(moved, 3)}), "
                  f"A {own['A']}, h3/h1 {own['h3/h1']}.",
    "OWN_74": f"""**At D 74 the own-tied value is Δ = {digits}**, A {own['A']}, h3/h1 {own['h3/h1']}, |F| {own['|F|']}.
One more round of ties moves it by {mp.nstr(moved, 3)} (`states/own_march/check74.json`): {final} by the 1e-9 bar.

| compared with | its Δ | own-tied minus it |
|---|---|---|
| first-order meeting point from the D 74 state | {mp.nstr(order1, 15)} | {d1} |
| the first march, D 59 state's ties | {mp.nstr(mp.mpf(first['Delta']), 15)} | {d0} |
| M 32, kf 11 | {mp.nstr(m32, 14)} | {d32} |

It agrees with {closer}.""",
    "SEVEN_WALK": """**7 is not solved on M 48.** Status: numerical evidence.

| try | D | outcome |
|---|---|---|
| walk, 6 directions held (`w766`) | 66 | \\|F\\| 2e-42 with s 1.4e-23 left, gains 9e25, next step 0.45; stopped after it only halved |
| direct start, M 32 state padded (`s74`) | 74 | no first step |
| direct start, index from 5 and 6 to the padded state (`s74`) | 74 | first step 0.227 |
| walk, 6 directions held (`w774b`) | 74 | WALK74 |

At D 66 the walk's two points have Δ 1.690773 and 1.690985, A 7.8459 and 7.8454, h3/h1 0.2131. The M 32 value there is
1.690461. These are not solutions: s must vanish.

No direct start from M 32 can work. The two grids differ by about 3e-4 in Δ for 7, and Newton's radius on M 48 is near
3e-9 in the weighted unknowns.""",
    "CHECKS": open("report_checks.md", encoding="utf-8").read().rstrip(),
    "COMMENT": f"""Solution 8 near D 46 is not solved, and 9 and 10 were not tried.

Solution 6 is now solved on M 48 from D 63 to 74, tied to its own tail ratios. At D 74, Δ = {digits}, A {own['A']}; M 32
is off by {d32[1:] if d32.startswith('-') else d32} there.

Solution 7 is not solved on M 48, so it stays an M 32 result.""",
}
json.dump(parts, open("report_parts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("report_parts.json: Delta", digits, "moved", mp.nstr(moved, 3), "A", own["A"])
