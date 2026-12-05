#!/usr/bin/env python3
"""#1206 Amendment 6: the rows' D as the fit reads it, against the exact decimal of the table's string.

For every row of the primary scan's loader (dd and lowD, direct, tilted): |D read - decimal of the string| in ulps of the double, at 256 and
at 1024 bits. The exact reader must be within 1e-60 ulp and give the same number at both precisions; the dd and lowD tables' D strings must be
the repr of their double (the loader keys them by round(float, 6) and passes repr). Reports the rows the float reader moves. Exit 1 on a
failure; with D_READER=float the same check must exit 1 (it is the control).
    python3 reader_check.py
"""
import csv
import math
import os
import subprocess
import sys

import mpmath as mp
from flint import ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))     # -I drops the script's directory
import scan_lib as S  # noqa: E402
import scan_real as SR  # noqa: E402

R = S.R
mp.mp.dps = 80
TOL_ULP, MOVE_ULP = 1e-60, 0.3


def table_strings(commit):
    out = []
    for f in ("delta_dd.csv", "delta_dd_lowD.csv"):
        blob = subprocess.run(["git", "-C", R.HERE, "show", f"{commit}:hp/data/{f}"], check=True, capture_output=True, text=True).stdout
        out += [r["D"] for r in csv.DictReader(l for l in blob.splitlines() if not l.startswith("#"))]
    return out


def main():
    print(f"D reader {R.D_READER}")
    bad = []
    strs = table_strings("fae52d9b")
    nrt = [s for s in strs if repr(float(s)) != s]
    print(f"dd and lowD tables at fae52d9b: {len(strs)} D strings, {len(nrt)} that are not the repr of their double {nrt[:3]}")
    if nrt:
        bad.append("dd strings")
    rows = SR.load(1e-25, 1.0, False)
    stats = {}
    worst_move = []
    for r in rows:
        ref = mp.mpf(r.Ds)
        u = mp.mpf(math.ulp(r.D))
        errs = []
        for bits in (256, 1024):
            ctx.prec = bits
            x = R.dexact(r)
            errs.append(abs(mp.mpf(x.mid().str(300, radius=False)) - ref) / u)
        e = max(errs)
        mv = abs(mp.mpf(r.D) - ref) / u
        st = stats.setdefault(r.group, [0, 0.0, 0.0, 0])
        st[0] += 1
        st[1] = max(st[1], float(e))
        st[2] = max(st[2], float(mv))
        st[3] += mv > MOVE_ULP / 10
        if e > TOL_ULP:
            bad.append(f"{r.group} D {r.Ds}: reader {float(e):.3g} ulp from the string")
        worst_move.append((float(mv), r.Ds, r.group))
    print(f"{'group':8s} {'rows':>5s} {'max reader error (ulp)':>24s} {'max float shift (ulp)':>22s} {'rows moved > 0.03 ulp':>22s}")
    for g, (n, e, m, c) in stats.items():
        print(f"{g:8s} {n:5d} {e:24.3g} {m:22.3f} {c:22d}")
    worst_move.sort(reverse=True)
    print("largest float shifts:", ", ".join(f"{s} {m:.3f} ulp ({g})" for m, s, g in worst_move[:6]))
    if R.D_READER == "float" and max(m for m, _, _ in worst_move) < MOVE_ULP:
        print("the float reader moves no row by 0.3 ulp: the control has nothing to show")
    for b in bad[:10]:
        print("FAIL:", b)
    print("reader_check:", "FAIL" if bad else "PASS", f"({len(rows)} rows)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
