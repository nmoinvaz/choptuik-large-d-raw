#!/usr/bin/env python3
"""Reads the stored data/A_M_refine_M{3,5}_{b,c,a,d}.json of a checkout and writes commands.tsv: the `certify_M.py refine` command
each stored log came from, rebuilt from the JSON's own metadata (M, history[0].p_in, the modes, the mixed flag, the iteration count).
    mk_commands.py <solver/proof of the checkout> > commands.tsv        columns: name, tag, args (after `certify_M.py`)"""
import json
import os
import sys

proof = sys.argv[1]
sys.path.insert(0, proof)
from certify_M import START  # noqa: E402

for name in ["M3_b", "M3_c", "M5_a", "M5_b", "M5_c", "M5_d"]:
    d = json.load(open(os.path.join(proof, "data", f"A_M_refine_{name}.json")))
    h, M = d["history"], d["M"]
    modes = [r["mode"] for r in h]
    mixed = bool(h[0].get("mixed", False))
    p0 = h[0]["p_in"]
    a = [f"refine {M}", f"--iters={len(h)}"]
    if modes != ["H" if i % 2 == 0 else "full" for i in range(len(h))]:
        a.append("--modes=" + ",".join(modes))
    if mixed:
        a.append("--mixed")
    if p0 != START[M]:
        a.append("--p=" + ",".join(p0))
    print("\t".join([name, "rr" + name[-1], " ".join(a)]))
