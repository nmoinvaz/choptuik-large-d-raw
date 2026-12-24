#!/usr/bin/env python3
"""A zero planted inside area 10. gap_count.py plant needs the whole gap resolved, which area 10 is not, so this runs
its count() and planted() on the largest block of base cells in which every leaf is CLEAR and the block
winds 0. The plant goes 0.03 into the block's middle base cell. Exit 0 iff one ZERO cell holds it with winding +1, the
leaf windings and the block's boundary both give 1, and nothing is left unresolved. --mutate=noplant leaves the factor
out: must exit 1. --mutate=corners judges each cell by its four corners. --need=FILE writes the midpoints asked for."""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-1326hw/solver/inner_stokes")
import gap_count as G  # noqa: E402

opt = dict(a[2:].split("=", 1) for a in sys.argv[1:])
mut = opt.get("mutate")
_, val, why = G.read(f"{OUT}/count/gap10/g_grid.jsonl")
(a0, da, na), (w0, dw, nw) = G.GAPS["10"]
clear = set()
for i in range(na - 1):
    for j in range(nw - 1):
        box = ((round(a0 + i * da, 9), da, 2), (round(w0 + j * dw, 9), dw, 2))
        leaves, _, whole = G.count(val, box, why)
        if whole == 0 and all(x[8] == "CLEAR" for x in leaves):
            clear.add((i, j))
blocks = [(n * m, i, j, n, m) for n in range(1, na) for m in range(1, nw) for i in range(na - n) for j in range(nw - m)
          if all((i + p, j + q) in clear for p in range(n) for q in range(m))]
if not blocks:
    print(f"PLANT10 FAIL: no block of clear base cells among {len(clear)} clear ones")
    sys.exit(1)
_, i, j, n, m = max(blocks)
box = ((round(a0 + i * da, 9), da, n + 1), (round(w0 + j * dw, 9), dw, m + 1))
at = (round(box[0][0] + (n // 2) * da + 0.03, 9), round(box[1][0] + (m // 2) * dw + 0.03, 9))
v = val if mut == "noplant" else G.planted(val, at)
leaves, need, whole = G.count(v, box, why, corners_only=mut == "corners")
zc = [x for x in leaves if x[8] == "ZERO"]
tot = sum(x[5] or 0 for x in leaves)
left = [x for x in leaves if x[8] in ("REFINE", "INCOMPLETE")]
missing = need - set(val)
if "need" in opt:
    with open(opt["need"], "w") as fh:
        fh.writelines(f"{a},{w}\n" for a, w in sorted(missing))
ok = len(zc) == 1 and G.holds(zc[0], at) and zc[0][5] == 1 and tot == whole == 1 and not left
for x in zc:
    print(f"   ZERO cell A {x[0]:g}-{x[1]:g}, w {x[2]:g}-{x[3]:g}: winding {x[5]:+d}, largest step {x[6]:.1f} deg")
print(f"PLANT10 {'PASS' if ok else 'FAIL'}: block A {box[0][0]:g}-{box[0][0] + n * da:g} x w {box[1][0]:g}-"
      f"{box[1][0] + m * dw:g}, plant at {at}: {len(zc)} ZERO cell(s), leaf windings {tot}, block {whole}, "
      f"{len(left)} unresolved, {len(missing)} midpoints not valued" + (f" [mutated: {mut}]" if mut else ""))
sys.exit(0 if ok else 1)
