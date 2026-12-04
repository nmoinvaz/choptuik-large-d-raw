"""The reference of modecount_check.py's check 5 for multidouble 6.8.0: the records check 5 reads from the stored cache
(I473-macm3's modecount_D30.0688_M64_evals.jsonl, --regress_n=4), with every float that 6.8.0's run gave differently
replaced by the run's value. Nothing is typed in: the values come from the record check_bump.jsonl that
modecount_check.py wrote on the bump build.

    python -I make_evals_md680.py OLD_EVALS.jsonl CHECK_BUMP.jsonl OUT.jsonl [--n=4]

OUT has one line per record of the old file that check 5 picks (np.linspace(0, len - 1, n).round()), the old record
where the four floats were equal, and the old record with the differing floats replaced where they were not (the old
values are kept in the field "replaced"). Refuses to overwrite OUT.
"""
import json
import os
import sys

import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
old_path, run_path, out_path = args
n = int(opt.get("n", 4))
if os.path.exists(out_path):
    sys.exit(f"{out_path} exists")
ev = [json.loads(line) for line in open(old_path)]
pick = [ev[i] for i in np.unique(np.linspace(0, len(ev) - 1, n).round().astype(int))]
runs = [json.loads(line) for line in open(run_path)]
runs = [r for r in runs if "regression" in r]
assert len(runs) == 1, "expected one record with a regression block"
pts = [p for p in runs[0]["regression"]["points"] if not p["control"]]
assert len(pts) == len(pick), (len(pts), len(pick))
keys = ("lnabs", "arg", "pmin", "pmax")
with open(out_path, "w") as f:
    for e, p in zip(pick, pts):
        assert (e["re"], e["im"]) == (p["re"], p["im"]), (e["re"], e["im"], p["re"], p["im"])
        assert [e[q] for q in keys] == p["cached"], "the run's cached values are not the old file's"
        new = dict(e)
        rep = {}
        for q, g, same in zip(keys, p["got"], p["equal"]):
            if not same:
                rep[q] = e[q]
                new[q] = g
        if rep:
            new["replaced"] = rep
        f.write(json.dumps(new) + "\n")
        print(f"lambda {e['re']!r}{e['im']:+}i: " + (", ".join(f"{q} {rep[q]!r} -> {new[q]!r}" for q in rep) if rep else "unchanged"))
