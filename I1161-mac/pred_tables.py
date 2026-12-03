import csv, sys
import mpmath as mp
mp.mp.dps = 40
rows = list(csv.DictReader(open(sys.argv[1])))
def g(x): return mp.nstr(mp.mpf(x), 4)
print("| target D | k | estimator | a_k sqrt(n) | b_k sqrt(n) | stated eps | patch vs prediction | (patch vs prediction) / eps | eps_ho of the selected |")
print("|---|---|---|---|---|---|---|---|---|")
for r in rows:
    if r["kind"] != "far": continue
    print(f"| {r['target_D']} | {r['k']} | d {r['sel_d']}, m {r['sel_m']} | {mp.nstr(mp.mpf(r['a_hat']), 11)} | {mp.nstr(mp.mpf(r['b_hat']), 11)} | {g(r['eps'])} | {g(r['patch_vs_hat'])} | {mp.nstr(mp.mpf(r['patch_vs_hat']) / mp.mpf(r['eps']), 3)} | {g(r['eps_ho_sel'])} |")
print()
print("| row | estimator | error of the prediction | stated eps | error / eps | verdict | patch error | error / patch error |")
print("|---|---|---|---|---|---|---|---|")
for r in rows:
    if r["kind"] != "retro": continue
    e, eps, pe = mp.mpf(r["truth_err"]), mp.mpf(r["eps"]), mp.mpf(r["patch_err"])
    v = "OK" if e <= eps else ("WATCH" if e <= 3 * eps else "MISS")
    print(f"| k {r['k']}, D {r['target_D']} | d {r['sel_d']}, m {r['sel_m']} | {g(e)} | {g(eps)} | {mp.nstr(e / eps, 3)} | {v} | {g(pe)} | {mp.nstr(e / pe, 3)} |")
