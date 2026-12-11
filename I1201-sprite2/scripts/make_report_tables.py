#!/usr/bin/env python3
"""Markdown tables of today's run for REPORT.md, from the stored json.   make_report_tables.py RESULTS_DIR > tables.md"""
import json
import os
import sys

d = sys.argv[1]
W = ("0.05", "0.1", "0.2", "0.4", "0.7")
M = ("R", "C", "S")
real = {m: json.load(open(f"{d}/real_{m}.json")) for m in M}
pl = {w: json.load(open(f"{d}/planted_{w}_C.json")) for w in W}

print("### Planted identification (model C, 100 draws per truth; the truth is the real-data best fit of the family in the window)\n")
print("| window | n | F | P | Q | real best (C): F / P / Q / L (K; theta or j) |")
print("|---|---|---|---|---|---|")
for w in W:
    c = pl[w]["confusion"]
    b = real["C"][w]["best"]
    s = " / ".join(f"{f}{b[f]['K']}" + (f" p={b[f]['theta']:.3f}" if f == "P" else f" q={b[f]['theta']:.3f}" if f == "Q" else f" j={b[f]['j']}" if f == "L" else "") for f in ("F", "P", "Q", "L"))
    print(f"| {w} | {pl[w]['n']} | " + " | ".join(f"{c[t]['rate'] * 100:.0f} % ({c[t]['finite']}/{c[t]['power']}/{c[t]['undecided']})" for t in ("F", "P", "Q")) + f" | {s} |")

print("\n### Real-data cells: word, LOO of the best finite family and of P, ratio, LOO/n of the finite class\n")
print("| error model | window | n | word | LOO finite (best family) | LOO power | ratio | finite LOO / n |")
print("|---|---|---|---|---|---|---|---|")
for m in M:
    for w in W:
        c = real[m][w]
        fam = min(("F", "Q", "L"), key=lambda f: c["best"][f]["loo"])
        print(f"| {m} | {w} | {c['n']} | {c['verdict']} | {c['score_finite']:.4g} ({fam}) | {c['score_power']:.4g} | {c['score_finite'] / c['score_power']:.2e} | {c['score_finite'] / c['n']:.3g} |")

print("\n### Predictions of each family's best fit (windows 0.05 and 0.1): Delta(3.02), Delta(3.01), Delta(3), and the LOO\n")
print("| error model | window | family | K (j) | theta | LOO | Delta(3.02) | Delta(3.01) | Delta(3) |")
print("|---|---|---|---|---|---|---|---|---|")
for m in M:
    for w in ("0.05", "0.1"):
        c = real[m][w]
        for f in ("F", "L", "Q", "P"):
            b = c["best"][f]
            p = c["pred"][f]
            print(f"| {m} | {w} | {f} | {b['K']}" + (f" ({b['j']})" if f == "L" else "") + f" | {b['theta']:.4f} | {b['loo']:.4g} | {p['3.02']:.6f} | {p['3.01']:.5f} | " + (f"{p['3.0']:.4f}" if f != "P" else "0 (p > 0)") + " |")

print("\n### Delta(3) spread over fit choices (R, C, S x windows 0.05, 0.1)\n")
print("| family | min | max | primary cell (C, 0.05) |")
print("|---|---|---|---|")
for f in ("F", "Q", "L"):
    v = [real[m][w]["pred"][f]["3.0"] for m in M for w in ("0.05", "0.1")]
    print(f"| {f} | {min(v):.4f} | {max(v):.4f} | {real['C']['0.05']['pred'][f]['3.0']:.4f} |")

for w in ("0.05",):
    e = json.load(open(f"{d}/extra_{w}_C.json"))
    t = e["truths"]["F"]
    print(f"\n### Planted refit of F, window {w}, model C (100 draws), at D 3.02, 3.01, 3\n")
    print("| D | plant (best F) | mean refit - plant (planted bias) | sd of refit (estimator) |")
    print("|---|---|---|---|")
    for D in ("3.02", "3.01", "3.0"):
        print(f"| {D} | {t['base_pred'][D]:.6f} | {t['pred_mean'][D] - t['base_pred'][D]:+.3e} | {t['pred_sd'][D]:.2e} |")

print("\n### Pairwise decisive eps (F vs P differ by >= 1e-5) and its planted check\n")
print("| error model | window | eps* | D | at the data's edge (eps 0.01125) |")
print("|---|---|---|---|---|")
for m in M:
    for w in ("0.05", "0.1"):
        e = real[m][w]["decisive_eps"]
        print(f"| {m} | {w} | {e:.5f} | {3 + e:.5f} | {'yes' if e >= 0.99 * 0.01125 else 'no'} |")
for w in W:
    e = json.load(open(f"{d}/extra_{w}_C.json"))
    print(f"\nwindow {w}: eps_x {e['eps_x']:.5f}; z >= 10 in F plants {e['truths']['F']['frac_z_ge_10']:.2f}, in P plants {e['truths']['P']['frac_z_ge_10']:.2f}")

print("\n### One extra point (error 1e-6) at eps_x: planted identification, 300 draws per truth (F / P / Q)\n")
print("| eps_x | D | window 0.05 | window 0.1 |")
print("|---|---|---|---|")
wp = {w: json.load(open(f"{d}/withpoint_{w}_C.json"))["rows"] for w in ("0.05", "0.1")}
exs = sorted({float(k.split("|")[1]) for k in wp["0.05"]}, reverse=True)
for ex in exs:
    print(f"| {ex:g} | {3 + ex:.4f} | " + " | ".join("/".join(f"{wp[w][f'{t}|{ex:g}']['rate']:.2f}" for t in ("F", "P", "Q")) for w in ("0.05", "0.1")) + " |")

print("\n### Fixed-p power-law plants (P with p fixed, coefficients fitted to the window's rows at that p; 100 draws)\n")
print("| window | p | K | chi2 of the real rows at that p | power / finite / undecided | median fitted p |")
print("|---|---|---|---|---|---|")
for w in ("0.05", "0.1", "0.2"):
    for p in ("0.1", "0.15"):
        f = f"{d}/plantedP_{w}_p{p}.json"
        if os.path.exists(f):
            j = json.load(open(f))
            c = j["conf"]
            print(f"| {w} | {p} | {j['K']} | {j['real_chi2_at_p']:.4g} | {c['power']} / {c['finite']} / {c['undecided']} | {j['p_hat_median']:.3f} |")

print("\n### chi2 of the power law eps^p (a_0 + ... + a_K eps^K) at fixed p (best K by LOO), window 0.05\n")
print("| error model | p = 0.02 | p = 0.05 | p = 0.1 | p = 0.15 | pure A eps^p: p, chi2 | Ecker et al. 3.878 eps^0.15: chi2, residual at D 3.031 / at the smallest eps |")
print("|---|---|---|---|---|---|---|")
for m in M:
    f = f"{d}/pprofile_0.05_{m}.json"
    if os.path.exists(f):
        j = json.load(open(f))
        pr = {round(x["p"], 3): x for x in j["profile"]}
        print(f"| {m} | " + " | ".join(f"{pr[p]['chi2']:.4g} (K {pr[p]['K']})" for p in (0.02, 0.05, 0.1, 0.15)) + f" | {j['pure']['p']:.3f}, {j['pure']['chi2']:.4g} | {j['ecker']['chi2']:.4g}, {j['ecker']['residual_at_D3.031']:+.4f} / {j['ecker']['residual_at_smallest_eps']:+.4f} |")
