"""P2: does the smallest LU pivot of the order-130 pinned system go as the fold's sqrt(D* - D) near D* = 259.9033?
Model  ln p = a + b (D - D*) + alpha ln(D* - D), fitted by least squares on the stored states of chain_nsr
(I603-win2) in D >= lo. D* is held at the value of #829 (259.90330382883, from Delta's series, an independent
estimator) or scanned. Planted truths go through the same code first; --mutate moves D* by 0.01.
Usage: p2_fold_pivot.py p1_pmin.csv"""
import csv, sys, math
import numpy as np
DST = 259.90330382883
rows = [(float(r["D"]), float(r["pivot_min"])) for r in csv.DictReader(open(sys.argv[1])) if r["order"] == "130"]
rows.sort()
mut = "--mutate" in sys.argv

def fit(D, p, Dst, free_alpha=True, alpha=0.5):
    s = Dst - D
    y = np.log(p)
    x = D - Dst
    if free_alpha:
        A = np.vstack([np.ones_like(x), x, np.log(s)]).T
        c, *_ = np.linalg.lstsq(A, y, rcond=None)
        res = y - A @ c
        return c, float(np.sqrt(np.mean(res**2))), float(np.max(np.abs(res)))
    A = np.vstack([np.ones_like(x), x]).T
    c, *_ = np.linalg.lstsq(A, y - alpha * np.log(s), rcond=None)
    res = y - alpha * np.log(s) - A @ c
    return c, float(np.sqrt(np.mean(res**2))), float(np.max(np.abs(res)))

def window(lo, hi=None):
    sel = [(d, p) for d, p in rows if d >= lo and (hi is None or d <= hi) and d < DST]
    return np.array([d for d, _ in sel]), np.array([p for _, p in sel])

dst_used = DST + (0.01 if mut else 0.0)
print("D* held at %.8f%s" % (dst_used, " (MUTATED +0.01)" if mut else ""))
print("\nREAL: ln p = a + b(D-D*) + alpha ln(D*-D), alpha free; and alpha fixed at 0 (smooth) and 1/2 (fold)")
print("%-14s %4s %8s %8s %9s | %9s %9s | %9s %9s" % ("window", "n", "alpha", "b", "rms(ln)", "rms a=0", "max a=0", "rms a=.5", "max a=.5"))
out = {}
for lo in [259.0, 259.3, 259.6, 259.8, 259.85]:
    D, p = window(lo)
    c, rms, mx = fit(D, p, dst_used)
    _, r0, m0 = fit(D, p, dst_used, False, 0.0)
    _, rh, mh = fit(D, p, dst_used, False, 0.5)
    print("D>=%-11.2f %4d %8.3f %8.3f %9.4f | %9.4f %9.4f | %9.4f %9.4f" % (lo, len(D), c[2], c[1], rms, r0, m0, rh, mh))
    out[lo] = c[2]
# D* free: scan, alpha fixed 1/2 and alpha free
print("\nD* scanned (alpha free), D >= 259.6: best D*, alpha, rms")
D, p = window(259.6)
best = None
for dst in np.arange(259.8996, 259.9300, 0.0001):
    c, rms, mx = fit(D, p, dst)
    if best is None or rms < best[0]: best = (rms, dst, c[2])
print("  best D* %.4f alpha %.3f rms %.5f (scan 259.8996..259.93 step 1e-4; D* from Delta series: %.5f)" % (best[1], best[2], best[0], DST))

# planted truths through the same code: fold alpha 1/2 and no fold alpha 0 (exp only), multiplicative noise 0.02 in ln
rng = np.random.default_rng(1177)
print("\nPLANTED (same states, same code, noise 0.02 in ln, 200 seeds): alpha recovered, window D >= 259.6, D* = %.5f" % dst_used)
for a0, name in [(0.5, "fold alpha 1/2"), (0.0, "no fold (alpha 0)"), (1.0, "alpha 1")]:
    ests = []
    for _ in range(200):
        pp = 4.6e-36 * (dst_used - D) ** a0 * np.exp(-1.8 * (D - dst_used)) * np.exp(rng.normal(0, 0.02, len(D)))
        c, rms, mx = fit(D, pp, dst_used)
        ests.append(c[2])
    ests = np.array(ests)
    print("  %-18s alpha_hat mean %.3f sd %.3f (range %.3f..%.3f)" % (name, ests.mean(), ests.std(), ests.min(), ests.max()))
D, p = window(259.6)
c, rms, mx = fit(D, p, dst_used)
print("\nVERDICT RULE (written before the run): fold if alpha_hat (D >= 259.6, D* from Delta's series) is within 0.1 of 0.5 AND the")
print("  planted no-fold (alpha 0) and alpha-1 truths fall outside 0.5 +- 0.1 AND the mutation (D* + 0.01) moves alpha_hat out of 0.5 +- 0.1.")
print("  real alpha_hat = %.3f  ->  %s" % (c[2], "within" if abs(c[2] - 0.5) <= 0.1 else "OUTSIDE"))
# the ratio p/sqrt(s) near D*: the constant
D, p = window(259.85)
print("\np_min / sqrt(D* - D) at D >= 259.85: min %.3e max %.3e  (ratio max/min %.3f), n=%d" % ((p / np.sqrt(dst_used - D)).min(), (p / np.sqrt(dst_used - D)).max(), (p / np.sqrt(dst_used - D)).max() / (p / np.sqrt(dst_used - D)).min(), len(D)))
