#!/usr/bin/env python3
"""Are areas 5 and 10 on the stored count's sheet? gap_count.py join without its anchor: every valued point of an area
against every stored record fetched (seed/full) within 0.1 in A and in w, by gap_count.edge_resid. --mutate=sheet moves
every area point's B3 by 0.068: must exit 1. Exit 0 iff each area has a pair and every residual is within
gap_count.SHEET."""
import os
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/")
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-1326hw/solver/inner_stokes")
import gap_count as G  # noqa: E402

mut = "--mutate=sheet" in sys.argv
skey, sval, _ = G.T.read_points([f"{OUT}/seed/full/{g}_grid.jsonl" for g in "crn"], {})
stored = G.tuned(skey, sval)
ok = True
for n in ("5", "10"):
    key, val, _ = G.read(f"{OUT}/count/gap{n}/g_grid.jsonl")
    mine = G.tuned(key, val)
    if mut:
        mine = {k: ([v[0][0] + 0.068] + v[0][1:], v[1]) for k, v in mine.items()}
    res = [G.edge_resid(stored[s], mine[k], s, k) for k in mine for s in stored
           if abs(s[0] - k[0]) <= 0.1 + 1e-9 and abs(s[1] - k[1]) <= 0.1 + 1e-9]
    good = bool(res) and max(res) <= G.SHEET
    ok &= good
    print(f"gap {n} against {len(stored)} stored records: {len(res)} pairs, largest residual "
          f"{max(res, default=float('nan')):.2e} (bar {G.SHEET:g}): {'PASS' if good else 'FAIL'}")
print(f"JOIN {'PASS' if ok else 'FAIL'}" + (" [mutated: sheet]" if mut else ""))
sys.exit(0 if ok else 1)
