"""Compare the M = 1 disc review's records: stored (raw I992-mac) against today's rerun before and after the change
of choptuik-large-d 765442b4 (p2c_disc.py's maxima by upper ends). Exits 1 if any verdict differs.

    python3 compare.py RAWCLONE      (from this folder; RAWCLONE holds I992-mac/)"""
import json
import os
import sys

raw = sys.argv[1]
load = lambda p: [json.loads(ln) for ln in open(p) if ln.strip()]  # noqa: E731
here = os.path.dirname(os.path.abspath(__file__))
bad = 0
for name, a, b in [("stored vs unfixed, all", f"{raw}/I992-mac/p2c_disc_all.jsonl", f"{here}/unfixed/p2c_disc_all.jsonl"),
                   ("unfixed vs fixed, all", f"{here}/unfixed/p2c_disc_all.jsonl", f"{here}/fixed/p2c_disc_all.jsonl"),
                   ("stored vs fixed, inflated 2", f"{raw}/I992-mac/p2c_disc_all_infl2.jsonl",
                    f"{here}/fixed/p2c_disc_all_infl2.jsonl")]:
    x, y = load(a), load(b)
    ok = [r.get("ok") for r in x] == [r.get("ok") for r in y]
    bad += not ok
    n = sum(1 for p, q in zip(x, y) if p.get("Lam") != q.get("Lam"))
    rel = [(q["Lam"] - p["Lam"]) / p["Lam"] for p, q in zip(x, y)]
    print(f"{name}: {len(x)} discs, verdicts equal {ok}, Lambda differs at {n}, relative change {min(rel):.3g} to "
          f"{max(rel):.3g}, certified {sum(bool(r.get('ok')) for r in y)}")
sys.exit(1 if bad else 0)
