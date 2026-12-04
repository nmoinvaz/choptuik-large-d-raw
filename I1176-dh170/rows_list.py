#!/usr/bin/env python3
"""rows_list.py DELTA_ALL.csv RAWTREE: B9 item 2, the 56 rows of err_kind "kernel" (kernel + cut once #1184 is in): copies each row's stored
state to inputs/rows/<folder>__<file>, writes rows_sha256.txt and the command lists rows_pilot.txt (one pilot row per state family) and
rows_in.txt (D 68.0 to 70.114552), rows_out.txt (the other rows), one `row_chain.sh TAG FILE` per line. TAG is the row's D as in the CSV."""
import csv
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(open(sys.argv[1])) if r["err_kind"] in ("kernel", "kernel + cut")]
os.makedirs(os.path.join(HERE, "inputs", "rows"), exist_ok=True)
PILOT = {"70.1": "pin5", "69.1": "pin7 _full", "72.0": "T84-mac pinned7_dz"}
lines = {"pilot": [], "in": [], "out": []}
sha = []
for r in sorted(rows, key=lambda r: float(r["D"])):
    folder, name = r["state"].split("/", 1)[0], r["state"].rsplit("/", 1)[1]
    f = f"{folder}__{name}"
    src = os.path.join(sys.argv[2], r["state"])
    dst = os.path.join(HERE, "inputs", "rows", f)
    shutil.copyfile(src, dst)
    sha.append(f"{hashlib.sha256(open(dst, 'rb').read()).hexdigest()}  {f}  D {r['D']}  {r['kind']}  {r['err']}")
    line = f"bash row_chain.sh D{r['D']} {f}"
    lines["pilot" if r["D"] in PILOT else ("in" if 68.0 <= float(r["D"]) <= 70.114552 else "out")].append(line)
open(os.path.join(HERE, "rows_sha256.txt"), "w").write("\n".join(sha) + "\n")
for k, v in lines.items():
    open(os.path.join(HERE, f"rows_{k}.txt"), "w").write("\n".join(v) + "\n")
print({k: len(v) for k, v in lines.items()}, len(rows), "rows")
