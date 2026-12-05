"""Reads the json outputs and writes tables.md (markdown tables for REPORT.md).

    ~/venv/bin/python -I make_tables.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
L = lambda n: json.load(open(os.path.join(HERE, n)))  # noqa: E731
V, P, PR, CK, RF = L("values.json"), L("planted.json"), L("prec.json"), L("checks.json"), L("refit_check.json")
out = []


def sig(s, n=17):
    """trim a numeric string with 20 digits to n significant digits"""
    from decimal import Decimal
    return f"{Decimal(s):.{n}g}"


def table(head, rows):
    out.append("| " + " | ".join(head) + " |")
    out.append("|" + "|".join("---" for _ in head) + "|")
    for r in rows:
        out.append("| " + " | ".join(str(x) for x in r) + " |")
    out.append("")


out.append("### T1. Step 2: Delta at the pilot points (17 significant digits; spread = |K 56 − K 48|, complex modulus)\n")
table(["D", "K 48: Re Δ", "K 48: Im Δ", "K 56: Re Δ", "K 56: Im Δ", "spread", "\\|ζ\\|"],
      [[r["D"], sig(r["K48_re"]), sig(r["K48_im"]), sig(r["K56_re"]), sig(r["K56_im"]), r["diff_abs"], r["abs_zeta"]] for r in V["step2"]])
d = V["deriv"]
out.append("### T2. dΔ/dD at D = 10 (real; imaginary part below 1e-40)\n")
table(["K 48", "K 56", "abs(K 56 − K 48)"], [[sig(d["K48"]), sig(d["K56"]), d["diff"]]])

out.append("### T3. Step 3: spread |K 56 − K 48| on the grid (rows Re D, columns Im D)\n")
ims = ["0", "0.5", "1", "2", "4", "8"]
res = ["5", "10", "20", "50"]
G = {(r["Re"], r["Im"]): r for r in V["grid"]}
table(["Re D \\ Im D"] + ims, [[re] + [G[(re, im)]["spread"] for im in ims] for re in res])
out.append("\\|ζ\\| and Bernstein parameter ρ of x = 2ζ − 1 (|T_k(x)| grows like ρ^k), same grid:\n")
table(["Re D \\ Im D"] + ims, [[re] + [f"{G[(re, im)]['abs_zeta']} / {G[(re, im)]['rho']}" for im in ims] for re in res])

out.append("### T4. Where the real spread first passes a level (first Im D on the scan; largest spread on the scan)\n")
C4 = V["crossings"]
rows = []
for re in res:
    row = [re]
    for lv in ("1e-12", "1e-10", "1e-6"):
        c = C4[f"{re}|{lv}"]
        row.append(c["Im"] if c["Im"] else "not reached")
    c0 = C4[f"{re}|1e-6"]
    row.append(f"{c0['peak_spread']} at Im D {c0['peak_Im']}")
    rows.append(row)
table(["Re D", "> 1e-12 at Im D", "> 1e-10 at Im D", "> 1e-6 at Im D", "largest spread, Im D ≤ 5000"], rows)

for vn, title in (("R9b", "R9b run: ζ_s = 1.001 (sensitivity run; the calibration rule selects 1.000 = R9a)"), ("R9a", "R9a (ζ_s = 1, the issue example; headline)")):
    Vv = P["variants"][vn]
    out.append(f"### Planted truth {title}: ζ_s = {Vv['zeta_s']}\n")
    out.append("Real-axis fit quality of the planted fits, max |r|/σ over the 1285 rows (K 48, K 56; noise 0 one run, noisy levels the largest over five seeds):\n")
    rr = []
    for lev, nz in Vv["noise"].items():
        runs = nz["real_axis_max_r"]
        rr.append([lev + "σ", f"{max(r['48'] for r in runs):.3g}" if "48" in runs[0] else f"{max(r[48] if 48 in r else r['48'] for r in runs):.3g}",
                   f"{max(r['56'] for r in runs):.3g}" if "56" in runs[0] else f"{max(r[56] if 56 in r else r['56'] for r in runs):.3g}"])
    table(["noise", "K 48", "K 56"], rr)
    for lev, nz in Vv["noise"].items():
        out.append(f"Planted errors at the step-2 and grid points, noise {lev}σ ({'1 run' if lev == '0.0' else 'median / max over 5 seeds'}):\n")
        rows = []
        for t in nz["points"]:
            rows.append([f"{t['Re']} + {t['Im']} i", f"{t['err48_med']} / {t['err48_max']}", f"{t['err56_med']} / {t['err56_max']}",
                         f"{t['spread_med']} / {t['spread_max']}", t["q_max"]])
        table(["D", "err K 48", "err K 56", "planted spread", "q max"], rows)
        cr = nz["crossings"]
        out.append(f"First Im D where the max-over-seeds planted error (K 48 / K 56) or the planted spread exceeds a level (bracket of the scan, lower to upper), noise {lev}σ:\n")
        rows = []
        for re in res:
            row = [re]
            for lv in ("1e-12", "1e-10", "1e-6"):
                cells = []
                for cn in ("err48", "err56", "spread"):
                    c = cr[f"{re}|{cn}|{lv}"]
                    cells.append("none" if c is None else f"{c['bracket'][1]}")
                row.append(" / ".join(cells))
            row.append(f"{cr[re + '|peak_err48']} / {cr[re + '|peak_err56']}")
            rows.append(row)
        table(["Re D", "> 1e-12 (err48 / err56 / spread)", "> 1e-10", "> 1e-6", "peak err (K 48 / K 56)"], rows)

json.dump(dict(), open(os.devnull, "w"))
open(os.path.join(HERE, "tables.md"), "w").write("\n".join(out))
print("\n".join(out)[:3000])
