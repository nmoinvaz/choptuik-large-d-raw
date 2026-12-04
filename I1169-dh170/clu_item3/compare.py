"""Two sample_evals.py outputs, point by point.

    python3 -I compare.py A.npz B.npz [--stored] [--json=OUT]

B against A: the number of the four head floats (ln|det|, arg det, min and max |u_kk|) that are equal in bits, the
largest change of ln|det| and of arg det (wrapped to (-pi, pi], the quantity a winding count reads), the number of pivots
whose ln|u_kk| or arg u_kk differ in bits, their largest change, and the number of pivot rows that differ.
With --stored, A's head is replaced by the stored evaluation's (the same for both files: the points are the same).
Exits 2 if the two files are not at the same points. An exact match prints "identical".
"""
import json
import sys

import numpy as np


def wrap(x):
    # reduced before shifting: adding pi first rounds a change below 4e-16 to zero
    x = np.asarray(x)
    return x - 2 * np.pi * np.round(x / (2 * np.pi))


def bits(x):
    return np.ascontiguousarray(x, dtype=float).view(np.uint64)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
    A, B = np.load(args[0]), np.load(args[1])
    if not (np.array_equal(A["re"], B["re"]) and np.array_equal(A["im"], B["im"])):
        sys.exit(2)
    ha = A["stored"] if "stored" in opts else A["head"]
    hb = B["head"]
    rows = []
    for k in range(len(hb)):
        eq = [bool(a == b) for a, b in zip(bits(ha[k]), bits(hb[k]))]
        r = dict(re=float(A["re"][k]), im=float(A["im"][k]), head_equal=eq, d_lnabs=float(hb[k][0] - ha[k][0]),
                 d_arg=float(wrap(hb[k][1] - ha[k][1])), d_pmin_rel=float(hb[k][2] / ha[k][2] - 1),
                 d_pmax_rel=float(hb[k][3] / ha[k][3] - 1))
        if "stored" not in opts:
            la, lb, ga, gb = A["lnu"][k], B["lnu"][k], A["argu"][k], B["argu"][k]
            r.update(n=len(la), lnu_bits_differ=int((bits(la) != bits(lb)).sum()), d_lnu_max=float(np.abs(lb - la).max()),
                     argu_bits_differ=int((bits(ga) != bits(gb)).sum()), d_argu_max=float(np.abs(wrap(gb - ga)).max()),
                     rows_differ=int((A["rows"][k] != B["rows"][k]).sum()))
        rows.append(r)
        print(f"  {r['re']!r}{r['im']:+}i: head equal {sum(eq)} of 4, d ln|det| {r['d_lnabs']:+.3e}, d arg {r['d_arg']:+.3e}, "
              f"d pmin {r['d_pmin_rel']:+.1e}, d pmax {r['d_pmax_rel']:+.1e}"
              + ("" if "stored" in opts else f"; pivots differing in bits: ln {r['lnu_bits_differ']}, arg {r['argu_bits_differ']} of "
                 f"{r['n']} (max {r['d_lnu_max']:.2e}, {r['d_argu_max']:.2e}), rows {r['rows_differ']}"))
    same = all(all(r["head_equal"]) and r.get("lnu_bits_differ", 0) == 0 and r.get("argu_bits_differ", 0) == 0
               and r.get("rows_differ", 0) == 0 for r in rows)
    nh = sum(not all(r["head_equal"]) for r in rows)
    npv = sum(r.get("lnu_bits_differ", 0) + r.get("argu_bits_differ", 0) + r.get("rows_differ", 0) > 0 for r in rows)
    print("identical" if same else f"head floats differ at {nh} of {len(rows)} points, pivots at {npv}")
    if "json" in opts:
        json.dump(dict(a=args[0], b=args[1], stored="stored" in opts, rows=rows, identical=same), open(opts["json"], "w"))
    sys.exit(0 if same else 1)


main()
