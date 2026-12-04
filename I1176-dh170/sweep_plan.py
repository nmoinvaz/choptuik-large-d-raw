#!/usr/bin/env python3
"""The sweep plan's counts and machine-hours for #1176, from delta_all.csv and the stored states.

    git -C RAW fetch origin
    python3 -I sweep_plan.py DELTA_ALL.csv RAW REV DATA_STATES_DIR > sweep_plan.txt      (REV e.g. origin/main)

The raw tree is read from the git revision REV of the raw-data clone RAW, not from its checkout, so the counts do not
depend on how far a clone is pulled. A row has its own stored state when: a pinned row's `state` column names a file
of REV; a dd row has <run>_D<D, 4 places>.npz (run is the family after the colon in `source`, without a local- prefix)
in DATA_STATES_DIR or anywhere in REV, with a Delta within the row's err (1e-12 at the least) of the row's. Seconds per
row are the pilot's measured records (rec_D10, rec_D40, rec_D60, rec_D70, rec_P7) for their own class, for the M 32
kc 420 rows a line in D through the D 40 and D 60 records, and for another unmeasured class a line through the two
measured M 32 rows in kc (an estimate).
"""
import csv
import io
import json
import os
import subprocess
import sys
from collections import Counter, defaultdict

import numpy as np

csv_path, raw, rev, data_states = sys.argv[1:5]
HERE = os.path.dirname(os.path.abspath(__file__))
DMIN, DMAX = 8.25, 73.0


def git(*a):
    return subprocess.run(["git", "-C", raw, *a], capture_output=True, check=True).stdout


def load(path):
    """meta, Delta (zh + zl of the last node), n of an npz in DATA_STATES_DIR or in REV."""
    p = os.path.join(data_states, os.path.basename(path))
    src = p if path.startswith(data_states) else io.BytesIO(git("cat-file", "blob", f"{rev}:{path}"))
    z = np.load(src)
    return json.loads(str(z["meta"])), float(z["zh"][-1]) + float(z["zl"][-1]), len(z["zh"])


def rec(tag):
    p = os.path.join(HERE, f"rec_{tag}.jsonl")
    return json.loads(open(p).readline()) if os.path.exists(p) else None


print(f"raw revision {rev} = {git('rev-parse', rev).decode().strip()}")
names = git("ls-tree", "-r", "--name-only", rev).decode().splitlines()
inrev = set(names)
index = defaultdict(list)
for f in os.listdir(data_states):
    if f.endswith(".npz"):
        index[f].append(os.path.join(data_states, f))
for p in names:
    if p.endswith(".npz"):
        index[os.path.basename(p)].append(p)

rows = [r for r in csv.DictReader(open(csv_path)) if DMIN <= float(r["D"]) <= DMAX]
print(f"rows with D in [{DMIN}, {DMAX}]: {len(rows)}")
tab = Counter((r["kind"], r["err_kind"]) for r in rows)
for k, v in sorted(tab.items(), key=lambda x: -x[1]):
    print(f"  {k[0]:7s} {k[1]:16s} {v:5d}")

pol = []    # (row, class, M, n, kc, ks)
folder = Counter()    # (kind, folder of the state file)
nostate = Counter()
for r in rows:
    D = float(r["D"])
    if r["kind"] == "pinned" and r["err_kind"] != "kernel":
        if r["state"] in inrev:
            m, _, n = load(r["state"])
            pol.append((r, os.path.basename(r["state"]).split("_D")[0], m["M"], n, m.get("kc", 0), m.get("ks", 0)))
            folder[("pinned", os.path.dirname(r["state"]))] += 1
        else:
            nostate[("pinned", r["err_kind"])] += 1
    elif r["kind"] == "dd":
        run = r["source"].split(":")[1].replace("local-", "")
        got = None
        for p in index.get(f"{run}_D{D:.4f}.npz", []):
            m, d, n = load(p)
            if abs(m.get("D", D) - D) < 1e-6 and abs(d - float(r["Delta"])) <= max(float(r["err"]), 1e-12):
                got = (m, n)
                folder[("dd", "hp/data/states" if p.startswith(data_states) else os.path.dirname(p))] += 1
                break
        if got:
            pol.append((r, "dd " + run, got[0]["M"], got[1], got[0].get("kc", 0), got[0].get("ks", 0)))
        else:
            nostate[("dd", r["err_kind"])] += 1
print("\nrows with no own stored state (not polishable from a stored state):")
for k, v in sorted(nostate.items()):
    print(f"  {k[0]:7s} {k[1]:16s} {v:5d}")

# measured seconds per row, one record per class; the line in kc through the two M 32 rows (D 70 pin 5, D 40)
d70, d40, d10, p7, d60 = rec("D70"), rec("D40"), rec("D10"), rec("P7"), rec("D60")
s70, s40, s60 = d70["seconds"], d40["seconds"], d60["seconds"]
kc70, kc40 = 146, 420
slope = (s40 - s70) / (kc40 - kc70)


def seconds(cls, M, n, kc, D):
    if cls == "pin5":
        return s70, "measured (D 70.114552)"
    if cls == "pin7":
        return s70, "pin 5's, if it converged (P7 did not)"
    if M == 48 and n == 2113:
        return d10["seconds"], "measured (D 10)"
    if M == 32 and n == 769 and kc == kc40:
        # a line in D through the two measured rows, clamped outside them
        return float(np.interp(D, [40.020065, 60.306291], [s40, s60])), "line in D, D 40 to D 60 (estimate)"
    return max(s70 + slope * (kc - kc70), 60.0), "line in kc, estimate"


groups = defaultdict(lambda: [0, 0.0])
bykind = defaultdict(lambda: [0, 0.0])
for r, cls, M, n, kc, ks in pol:
    s, how = seconds(cls, M, n, kc, float(r["D"]))
    g = groups[(r["kind"], r["err_kind"], cls, f"M{M} n{n} kc{kc} ks{ks}", how)]
    g[0] += 1
    g[1] += s
    bykind[(r["kind"], r["err_kind"])][0] += 1
    bykind[(r["kind"], r["err_kind"])][1] += s
print(f"\nrows with their own state: {len(pol)}")
print(f"{'kind':7s} {'err_kind':16s} {'class':12s} {'state shape':24s} {'rows':>5s} {'s/row':>7s} {'job-h':>7s}  seconds from")
for (kind, ek, cls, shape, how), (cnt, tot) in sorted(groups.items(), key=lambda x: (x[0][0], x[0][1], -x[1][0])):
    print(f"{kind:7s} {ek:16s} {cls:12s} {shape:24s} {cnt:5d} {tot / cnt:7.0f} {tot / 3600:7.2f}  {how}")
print("\njob-hours if every row converged at its class's measured seconds (2 threads per job); the pinned rows'"
      " expected cost, with the full system's basin closing with D, is sweep_basin.py's:")
for (kind, ek), (cnt, tot) in sorted(bykind.items()):
    print(f"  {kind:7s} {ek:16s} {cnt:5d} rows {tot / 3600:7.2f} job-h")
dd = sum(v[1] for k, v in bykind.items() if k[0] == "dd") / 3600
print(f"\ndd rows with a state: {dd:.2f} job-h = {dd / 3:.2f} h at J=3 and {dd / 4:.2f} h at J=4 concurrent 2-thread jobs on"
      f" dh170 (i7-7700, 4 cores, 8 threads; the pilot ran J = 3, J = 4 is not measured)")
print("\nstate files by folder of REV (or hp/data/states):")
for (kind, f), v in sorted(folder.items(), key=lambda x: (x[0][0], -x[1])):
    print(f"  {kind:7s} {f:40s} {v:5d}")
