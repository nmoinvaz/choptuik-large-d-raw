# seed records for third_zero.py points: the stored M = 3 count's grids (raw I1326-mm5/zeros7/final/full), without any
# point of the list about to be computed (so every point of the list is tuned here), record paths made local.
# usage: seeds.py list.txt out.jsonl
import json, sys
sys.path.insert(0, "D:/choptuik-gapcount/solver/inner_stokes")
import third_zero as T

REF = "D:/choptuik-gapcount-out/ref/I1326-mm5/zeros7/final/full"
want = {tuple(round(float(x), 9) for x in l.split(",")) for l in open(sys.argv[1]) if l.strip()}
n = 0
with open(sys.argv[2], "w") as out:
    for g in ("c_grid", "r_grid", "n_grid"):
        grid = f"{REF}/{g}.jsonl"
        for line in open(grid):
            r = json.loads(line)
            r["file"] = T.local_record(r["file"], grid).replace("\\", "/")
            if (round(float(r["A"]), 9), round(float(r["w"]), 9)) not in want:
                out.write(json.dumps(r) + "\n")
                n += 1
print(f"{n} seed lines")
