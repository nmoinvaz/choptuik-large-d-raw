"""sources_walk.csv: one row per D of the 22-node walk (D < 3.011), the state hp/data/delta_tilted_lowD.csv cites,
or at W51 and W52 their re-solves on the replanned valley (h22/R4/W51r, W52r), with each state's own record: it must
say converged (reason tol) with |F| <= 1e-26, at the table's D and M 320 on 22 nodes, else this exits 1.

    python3 make_sources.py MAIN_CHECKOUT RAW_CLONE RAW_COMMIT > sources_walk.csv
"""
import csv, json, os, sys
import numpy as np
main, raw, commit = sys.argv[1:4]
out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow(["file", "source", "converged", "F", "record"])
bad = 0
for r in csv.DictReader(open(os.path.join(main, "hp/data/delta_tilted_lowD.csv"))):
    if r["chart"] != "horizon-node" or r["best"] != "1" or float(r["D"]) >= 3.011:
        continue
    j = r["source"]
    if "/W51/" in j or "/W52/" in j:
        w = "W51" if "/W51/" in j else "W52"
        j = f"I1153-mm5/frontier/h22/R4/{w}r/" + os.path.basename(j).replace("h22w_", "h22wr_")
    rec = json.load(open(os.path.join(raw, j)))
    npz = j[:-5] + ".npz"
    meta = json.loads(str(np.load(os.path.join(raw, npz))["meta"]))
    good = (rec.get("converged") is True and rec.get("reason") == "tol" and rec.get("F") is not None and rec["F"] <= 1e-26
            and rec["D"] == meta["D"] == float(r["D"]) and rec["M"] == meta["M"] == 320 and len(meta["nodes"]) == 22)
    bad += not good
    out.writerow([os.path.basename(npz), f"raw {npz} at {commit}", str(good), repr(rec["F"]), j])
sys.exit(1 if bad else 0)
