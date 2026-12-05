#!/usr/bin/env python3
"""#1206 Amendment 6: the direct rows below D 650 and their z, at the first-run (float D) and the rerun (exact D).

One z per row and K, from the source that applies to the row (the letter after the number):
  R  registered held-out z of the K scan (H_d rows: D 263, 300, 432 here), the fit leaves out all 13 held-out rows together;
  L  leave-one-out z of the fit on every fit row and H_d but the one (diag_real_loo.py), for the rows in the fit;
  P  the final fit's prediction of an excluded row (final_report.py), whose z = r / (sigma sqrt(1 + v)).
z is N(0,1) under the fit's sigma when the model is right, so |z| > 3.5 is the registered bar's size, not a rule for L and P.
Reported, not a rule. Reads the outputs of run_exactD.sh, run_exactD2.sh and diag_real_loo.py --K 32,36 in ../exactD, and the first run's files.
    python3 rows_below650.py [--Ks 32,36,40,48] > ../exactD/rows_below650.out
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..")
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
Ks = [int(k) for k in arg("--Ks", "32,36,40,48").split(",")]
DMAX = 650.0


def loo(path):
    """{K: {round(D, 4): z}} of a diag_real_loo.py output, direct rows only"""
    out, K = {}, None
    if not os.path.exists(path):
        return out
    for line in open(path):
        m = re.match(r"n_s (\S+) K (\d+): leave-one-out", line)
        if m:
            K = int(m.group(2))
            out[K] = {}
            continue
        f = line.split()
        if K is not None and len(f) == 7 and f[1] == "direct":
            out[K][round(float(f[0]), 4)] = float(f[6])
    return out


def final(d, K):
    """{round(D, 4): (z, role)} of final_primary_K<K>.json in directory d"""
    p = os.path.join(d, f"final_primary_K{K}.json")
    if not os.path.exists(p):
        return {}
    return {round(r["D"], 4): (r["z"], r["role"]) for r in json.load(open(p))["predictions"]}


def registered(scan_json, hd_D, ns="-18.2"):
    """{K: {round(D, 4): z}} for the H_d rows, from a scan_primary.json"""
    j = json.load(open(scan_json))["scans"][ns]["entries"]
    return {int(K): {round(D, 4): z for D, z in zip(hd_D, e["zHd"])} for K, e in j.items()}


def table(label, scan_json, loo_files, final_dir, rows, complete):
    reg = registered(scan_json, [r["D"] for r in rows if r["role"] == "Hd"])
    lo = {}
    for f in loo_files:
        for K, v in loo(f).items():
            lo[K] = v
    print(f"\n{label}")
    print("      D        sigma    role  " + "".join(f"{'K ' + str(K):>12s}" for K in Ks))
    worst, gaps = {K: 0.0 for K in Ks}, []
    for r in rows:
        key = round(r["D"], 4)
        cells = []
        for K in Ks:
            fin = final(final_dir, K).get(key)
            if r["role"] == "Hd" and key in reg.get(K, {}):
                z, src = reg[K][key], "R"
            elif r["role"] == "excl" and fin:
                z, src = fin[0], "P"
            elif key in lo.get(K, {}):
                z, src = lo[K][key], "L"
            else:
                z, src = None, ""
                gaps.append((r["D"], K))
            if z is not None:
                worst[K] = max(worst[K], abs(z))
            cells.append(f"{z:10.3g} {src}" if z is not None else f"{'-':>12s}")
        print(f"{r['D']:10.4f} {r['sigma']:10.2e}  {r['role']:4s} " + "".join(f"{c:>12s}" for c in cells))
    print(f"{'max |z|':>26s}  " + "".join(f"{worst[K]:12.3g}" for K in Ks))
    assert not (complete and gaps), f"rows without a z: {gaps[:6]}"
    return worst


def rows_of():
    """the direct rows below D 650 of the primary scan's loader, with roles; the rows come from the exact-D loader and are the same set in both runs"""
    sys.path.insert(0, HERE)     # -I drops the script's directory
    import scan_real as SR
    rows = SR.load(1e-25, 1.0, False)
    return sorted(({"D": r.D, "sigma": r.sigma, "role": r.role} for r in rows if r.group == "direct" and r.D < DMAX), key=lambda r: r["D"])


def main():
    rows = rows_of()
    print(f"direct rows below D {DMAX:g}: {len(rows)} ({sum(r['role'] == 'excl' for r in rows)} excluded from the fit, "
          f"{sum(r['role'] == 'Hd' for r in rows)} in H_d); z at n_s -18.2")
    new = table("exact D (Amendment 6)", os.path.join(RAW, "exactD", "real", "scan_primary.json"),
                [os.path.join(RAW, "exactD", f) for f in ("diag_real_loo.out", "diag_real_loo_K32_36.out")], os.path.join(RAW, "exactD", "final"), rows, True)
    old = table("float D (first run: its leave-one-out ran at K 40 and 48, its final fits at K 32 and 48; the K 40 final fit was the drop650 one and is not shown)", os.path.join(RAW, "real", "scan_primary.json"),
                [os.path.join(RAW, "diag", "diag_real_loo.out")], os.path.join(RAW, "final"), rows, False)
    print("\nmax |z| over these rows, float D -> exact D: " + ", ".join(f"K {K}: {old[K]:.3g} -> {new[K]:.3g}" for K in Ks if old[K]))


if __name__ == "__main__":
    main()
