#!/usr/bin/env python3
"""#1226: the score table from compare_arrival.py's JSON outputs and the reference predictors.

    ~/venv/bin/python -I score_table.py PREDICTIONS.json TAIL_ROWS.csv OUT.md SCORE_JSON:RAW_COMMIT [...]
"""
import csv
import json
import sys
from decimal import Decimal

P = json.load(open(sys.argv[1]))["predictions"]
T196 = float(Decimal([r for r in csv.DictReader(open(sys.argv[2])) if r["D_str"] == "196.0"][0]["T_exact"]))
rows = []
for a in sys.argv[4:]:
    path, commit = a.split(":")
    s = json.load(open(path))
    k = s["D"]
    p = P[k]
    T, Tp, E, u = s["T_arrived"], s["T_pred"], p["E"], p["bar_u"]
    rows.append(dict(key=k, D_str=s["D_str"], T=T, Tp=Tp, miss=T - Tp, E=E, u=u, err_sum=s["err_sum"], commit=commit,
                     m_E=abs(T - Tp) / E, m_01E=s["miss_over_0p1E"], m_u=s["miss_over_u"], m_es=s["miss_over_err_sum"],
                     spread=s["in_subset_spread"], ok=s["passes_0p1E"],
                     ref0=abs(T) / E, ref196=abs(T - T196) / E, ref0_ok=abs(T) < 0.1 * E, ref196_ok=abs(T - T196) < 0.1 * E,
                     rel=abs(T - Tp) / abs(T), need=0.1 * E / abs(T), h=p["h"],
                     in_cand=p["candidate_range"][0] <= T <= p["candidate_range"][1]))
L = []
L.append("| D | T measured | T_pred | miss = T − T_pred | miss/E | miss/(0.1 E) | pass (< 0.1 E) | miss/u | miss/err_sum | raw commit |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    lab = r["D_str"] + (" (outside the certified range)" if r["key"] == "150" else "")
    L.append(f"| {lab} | {r['T']:+.6e} | {r['Tp']:+.6e} | {r['miss']:+.3e} | {r['m_E']:.3e} | {r['m_01E']:.3e} | {'PASS' if r['ok'] else 'FAIL'} | "
             f"{r['m_u']:.4f} | {r['m_es']:.3g} | `{r['commit']}` |")
L.append("")
L.append("| D | E | 0.1 E | u | err_sum | miss/|T| | 0.1 E/|T| needed | T inside data-subset spread | T = 0: miss/E | T = T(196): miss/E | miss/h | T inside the 15 candidates' range |")
L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    L.append(f"| {r['D_str']} | {r['E']:.4e} | {0.1*r['E']:.3e} | {r['u']:.3e} | {r['err_sum']:.3e} | {r['rel']:.3e} | {r['need']:.3e} | {r['spread']} | "
             f"{r['ref0']:.4f} ({'pass' if r['ref0_ok'] else 'fail'}) | {r['ref196']:.4f} ({'pass' if r['ref196_ok'] else 'fail'}) | "
             f"{abs(r['miss'])/r['h']:.3f} | {r['in_cand']} |")
open(sys.argv[3], "w").write("\n".join(L) + "\n")
print("\n".join(L))
json.dump(rows, open(sys.argv[3].replace(".md", ".json"), "w"), indent=1)
