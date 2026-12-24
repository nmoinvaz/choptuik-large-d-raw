# gap_count's full-boundary count on the stored M = 3 count's records (A 3.9-5.5, w 0.95-1.5): does the cell rule
# change what third_zero.py cells found there (two ZERO cells, Z1 and Z2)?
import sys
sys.path.insert(0, "D:/choptuik-gapcount/solver/inner_stokes")
import gap_count as G

REF = sys.argv[1]
key, val, why = G.T.read_points([f"{REF}/{g}_grid.jsonl" for g in ("c", "r", "n")], {})
spec = ((3.9, 0.1, 17), (0.95, 0.05, 12))
G.DEPTH = 3
leaves, need, whole = G.count(val, spec, why)
area = {}
for r in leaves:
    area[r[8]] = area.get(r[8], 0.0) + (r[1] - r[0]) * (r[3] - r[2])
tot = sum(area.values())
print(f"{len(val)} valued points; leaves {len(leaves)}; " + ", ".join(f"{k} {100 * v / tot:.2f}%" for k, v in sorted(area.items())))
print(f"leaf windings add to {sum(r[5] or 0 for r in leaves)}, box boundary winds {whole}; {len(need - set(val))} midpoints not valued")
for r in leaves:
    if r[8] == "ZERO":
        print(f"  ZERO A {r[0]}-{r[1]}, w {r[2]}-{r[3]}: winding {r[5]:+d}, largest step {r[6]:.1f} deg")
