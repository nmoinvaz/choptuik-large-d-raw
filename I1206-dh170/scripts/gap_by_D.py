#!/usr/bin/env python3
"""#1206 gap check by D: the refit's coefficient file against the ladder_fit and chain_fit rows of delta_all.csv at the pinned commit.
Reports (formula - Delta) and err per row group (decades of D). Reported, not a rule. Coefficients are the 50-digit strings of the JSON.
    python3 gap_by_D.py COEF.json [--commit fae52d9b]
"""
import csv
import json
import os
import subprocess
import sys

import mpmath as mp

mp.mp.dps = 60
D_READER = os.environ.get("D_READER", "exact")     # as hp/formula_cut_refit.py
assert D_READER in ("exact", "float")
HP = os.path.expanduser("~/Source/choptuik-1206")



def delta_at(j, D):
    ns = mp.mpf(j.get("n_s_exact", str(j["n_s"])))     # the fit used the double nearest n_s
    u = (2 * ((mp.mpf(D) if D_READER == "exact" else mp.mpf(float(D))) - 2) - (1 + ns)) / (1 - ns)
    x = 2 * (u - mp.sqrt(u * u - 1)) - 1
    t0, t1, s = mp.mpf(1), x, mp.mpf(0)
    c = [mp.mpf(v) for v in j["c"]]
    s = c[0] + c[1] * x
    for k in range(2, len(c)):
        t0, t1 = t1, 2 * x * t1 - t0
        s += c[k] * t1
    return s


def main():
    j = json.load(open(sys.argv[1]))
    commit = sys.argv[sys.argv.index("--commit") + 1] if "--commit" in sys.argv else "fae52d9b"
    blob = subprocess.run(["git", "-C", HP, "show", f"{commit}:hp/data/delta_all.csv"], check=True, capture_output=True, text=True).stdout
    rows = [r for r in csv.DictReader(blob.splitlines()) if r["kind"] in ("chain_fit", "ladder_fit") and r["err"]]
    print(f"{os.path.basename(sys.argv[1])} (K {j['K']}, n_s {j['n_s']}), rows of delta_all.csv at {commit}")
    print("kind        D range            n   max |formula - Delta|  at D        err there   max |r|/err  at D      median |r|/err")
    groups = {}
    for r in rows:
        D = float(r["D"])
        lo = [(74, 150), (150, 246.2), (246.2, 300), (300, 600), (600, 1500), (1500, 3000), (3000, 6000)]
        for a, b in lo:
            if a <= D < b:
                groups.setdefault((r["kind"], a, b), []).append((r["D"], mp.mpf(r["Delta"]), float(r["err"])))
    out = []
    for (kind, a, b), g in sorted(groups.items(), key=lambda kv: kv[0][1]):
        d = [(float(D), delta_at(j, D) - dl, e) for D, dl, e in g]
        mx = max(d, key=lambda t: abs(t[1]))
        mr = max(d, key=lambda t: abs(t[1]) / t[2])
        med = sorted(float(abs(t[1]) / t[2]) for t in d)[len(d) // 2]
        print(f"{kind:10s} {a:6g}-{b:<7g} {len(g):4d}   {float(abs(mx[1])):9.3e} {mx[0]:10.4g} {mx[2]:10.2e}   {float(abs(mr[1]) / mr[2]):10.3g} {mr[0]:9.4g}   {med:9.3g}")
        out.append(dict(kind=kind, D_lo=a, D_hi=b, n=len(g), max_abs_diff=float(abs(mx[1])), D_at_max_diff=mx[0], err_at_max_diff=mx[2],
                        max_r_over_err=float(abs(mr[1]) / mr[2]), D_at_max_r=mr[0], median_r_over_err=med))
    json.dump(out, open(os.path.join(os.environ.get("GAP_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "final")), "gap_by_D_" + os.path.basename(sys.argv[1])), "w"), indent=1)


if __name__ == "__main__":
    main()
