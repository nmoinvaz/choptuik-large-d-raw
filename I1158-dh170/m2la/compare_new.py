#!/usr/bin/env python3
"""A4 and A5: certify_M2_fd.structure (the code under test, in the worktree) against ref_structure.py's output.

    cd <worktree>/solver/proof && python3 compare_new.py WORKTREE_PROOF REFDIR [--la=numpy]

For each (M, chart): the printed text of structure() and the bits of its returned YD2, against REFDIR/M{M}_{chart}_rounded.{txt,hex}
(the reference with Y rounded to float64 entrywise, as la.inv gives) and against the *_exact.txt table. Exit 1 when a
comparison that is expected to hold fails; with --la=numpy the expectation is reversed (the numpy path must differ from the
reference at M = 5), so the exit status reports whether the control fired.
"""
import contextlib
import io
import os
import sys

proof, refdir = sys.argv[1], sys.argv[2]
sys.path.insert(0, proof)
os.chdir(proof)
import certify_M2_fd as F  # noqa: E402
import la  # noqa: E402

CEN = {1: "data/A_M_point_M1.json", 3: "data/A_M_refine_M3_c.json", 5: "data/A_M_refine_M5_d.json"}
numpy_mode = la.MODE == "numpy"
fail = False
rows = []
for M in (1, 3, 5):
    for chart in ("first", "second"):
        if M == 1 and chart == "second":
            continue
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            YD2 = F.structure(M, CEN[M], f"data/A_M2_fd_M{M}.json", f"data/A_M2_chart_M{M}.json" if chart == "second" else None)
        text = buf.getvalue()
        ref_r = open(f"{refdir}/M{M}_{chart}_rounded.txt").read()
        ref_e = open(f"{refdir}/M{M}_{chart}_exact.txt").read()
        hexes = {}
        for line in open(f"{refdir}/M{M}_{chart}_rounded.hex"):
            i, j, k, h = line.split()
            hexes[(int(i), int(j), int(k))] = h
        nbits = sum(YD2[i, j, k].hex() != h for (i, j, k), h in hexes.items())
        t_r, t_e = text == ref_r, text == ref_e
        rows.append((M, chart, la.MODE, "equal" if t_r else "DIFFER", "equal" if t_e else "DIFFER", f"{nbits} of {len(hexes)}"))
        if not numpy_mode and not (t_r and t_e and nbits == 0):
            fail = True
print(f"mode {la.MODE}; text of structure() against the reference's rounded and exact tables; entries of YD2 that differ in bits "
      f"from the rounded reference")
print("M  chart   mode   vs rounded  vs exact  bits differing")
for r in rows:
    print("%d  %-6s  %-6s %-10s  %-8s  %s" % r)
if numpy_mode:
    fired = any(r[0] == 5 and r[3] == "DIFFER" for r in rows)
    print("control (the old float64 path must differ from the reference at M = 5): " + ("FIRED" if fired else "DID NOT FIRE"))
    sys.exit(0 if fired else 1)
print("PASS" if not fail else "FAIL")
sys.exit(1 if fail else 0)
