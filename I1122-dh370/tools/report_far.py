#!/usr/bin/env python3
"""report_far.py FARDIR [--bar 1.05]: the table of far_time.sh's runs (#1122): per operation, the timed calls of AJ (kernel A, every
site relaxed) and GJ (the gated rule), the ratio GJ / AJ of the medians in wall and in process CPU time, and the verdict against the bar.
The sha of every call must be the same for both kernels, and the control must have fired; else the script exits 1."""
import json
import statistics
import sys
from pathlib import Path

d = Path(sys.argv[1])
bar = float(sys.argv[sys.argv.index("--bar") + 1]) if "--bar" in sys.argv else 1.05
R = {v: [json.loads(x) for x in (d / f"far_{v}.jsonl").read_text().splitlines()] for v in ("AJ", "GJ")}
bad = []
for v, rows in R.items():
    for x in rows:
        if "control" in x and not x["fired"]:
            bad.append(f"{v}: control did not fire")
ops = []
for x in R["AJ"]:
    if "name" in x and x["name"] not in ops:
        ops.append(x["name"])
out = ["| call | kernel A wall, s | gated wall, s | gated / A, wall | A CPU, s | gated CPU, s | gated / A, CPU | load before (A / gated) | verdict |", "|---|---|---|---|---|---|---|---|---|"]
for op in ops:
    cells, t = {}, {}
    for v in ("AJ", "GJ"):
        rows = [x for x in R[v] if x.get("name") == op]
        t[v] = [x for x in rows if not x["warmup"]]
        cells[v] = rows
        if not t[v]:
            bad.append(f"{v} {op}: no timed call")
    shas = {x["sha"] for v in ("AJ", "GJ") for x in cells[v]}
    if len(shas) != 1:
        bad.append(f"{op}: the kernels' hashes differ ({len(shas)} distinct)")
    f = lambda v, k: [x[k] for x in t[v]]  # noqa: E731
    wa, wg, ca, cg = (statistics.median(f("AJ", "wall")), statistics.median(f("GJ", "wall")),
                      statistics.median(f("AJ", "cpu")), statistics.median(f("GJ", "cpu")))
    ld = lambda v: f"{min(x['load_before'] for x in t[v]):.1f} to {max(x['load_before'] for x in t[v]):.1f}"  # noqa: E731
    vd = "OK" if wg / wa <= bar and cg / ca <= bar else "WATCH" if wg / wa <= 1.2 and cg / ca <= 1.2 else "BAD"
    out.append(f"| {op} | {wa:.2f} ({', '.join(f'{x:.2f}' for x in f('AJ', 'wall'))}) | {wg:.2f} ({', '.join(f'{x:.2f}' for x in f('GJ', 'wall'))}) | "
               f"{wg / wa:.3f} | {ca:.1f} | {cg:.1f} | {cg / ca:.3f} | {ld('AJ')} / {ld('GJ')} | {vd} |")
print("\n".join(out))
if bad:
    print("\nCHECKS FAILED: " + "; ".join(bad))
    sys.exit(1)
print(f"\nhashes identical across both kernels for every call; one-ulp control fired; bar {bar}")
