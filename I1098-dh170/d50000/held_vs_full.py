"""Held minus full Delta at the D that have both, from the direct_s.jsonl rows under a raw tree.

usage: python3 held_vs_full.py RAWDIR
Rows with several records at one D keep the last in file order. A row's Delta is the sum of its Delta_parts at 60 digits. A row is held when its system is "held", full when
it is "full". The difference is an observed offset between two solves, not a bound on either.
"""
import glob
import json
import os
import sys

import mpmath as mp

raw = sys.argv[1]
mp.mp.dps = 60
held, full = {}, {}
pats = ("I1088-*/**/direct_s.jsonl", "I1098-*/**/direct_s.jsonl", "I1087-*/**/direct_s.jsonl")
for pat in pats:
    for f in sorted(glob.glob(os.path.join(raw, pat), recursive=True)):
        for line in open(f):
            line = line.strip()
            if not line.startswith("{"):
                continue
            r = json.loads(line)
            if "Delta_parts" not in r or "system" not in r:
                continue
            d = float(r["D_str"])
            val = mp.fsum(mp.mpf(str(p)) for p in r["Delta_parts"])
            (held if r["system"] == "held" else full if r["system"] == "full" else {}).setdefault(d, []).append(
                (val, int(r["M"]), os.path.relpath(f, raw), r.get("method"), r.get("valid")))
print(f"{'D':>9} {'held - full':>13}  held M, full M  held method, valid   held file | full file")
for d in sorted(set(held) & set(full)):
    h, f = held[d][-1], full[d][-1]
    print(f"{d:9.5g} {float(h[0] - f[0]):13.4e}  {h[1]:3d}, {f[1]:3d}   {str(h[3]):9s} {str(h[4]):5s}   {h[2]} | {f[2]}")
