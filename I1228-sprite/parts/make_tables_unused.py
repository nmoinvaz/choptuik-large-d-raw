#!/usr/bin/env python3
"""markdown tables for REPORT.md from step2/grid.csv and step4/step4_*.json"""
import csv
import glob
import json
import os
import sys

out = sys.argv[1]
print("### grid K56-K48 (step 2)\n")
print("| D | K 48 + new rows | K 56 + new rows | K56-K48, A7 | K56-K48, with the four rows | formal sigma K 48, A7 -> with rows |")
print("|---|---|---|---|---|---|")
for r in csv.DictReader(open(os.path.join(out, "step2", "grid.csv"))):
    print(f"| {r['D']} | {r['K48_new']} | {r['K56_new']} | {float(r['K56-K48_A7']):+.2e} | {float(r['K56-K48_new']):+.2e} | {float(r['formal_sigma_K48_A7']):.1e} -> {float(r['formal_sigma_K48_new']):.1e} |")
for f in sorted(glob.glob(os.path.join(out, "step4", "step4_*.json"))):
    j = json.load(open(f))
    name = os.path.basename(f)[:-5]
    print(f"\n### {name}: baseline {j['baseline']}, J0 = {j['J0']:.3e} at D {j['J0_at']}, RMS0 {j['rms0']:.2e}; candidates {len(j['candidates'])}\n")
    print("| variant | round | D added | kind | J after | RMS after | at D | max formal sigma K 48 / K 56 after | next four best (D:score) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for v, d in j["variants"].items():
        for r in d["rounds"]:
            tops = ", ".join(f"{t[0]}:{t[2]:.1e}" for t in r["top5"][1:])
            print(f"| {v} | {r['round']} | {r['chosen']} | {r['kind']} | {r['J_after']:.2e} | {r['rms_after']:.2e} | {r['J_after_at']} | {r['formal_max_after']['48']:.1e} / {r['formal_max_after']['56']:.1e} | {tops} |"
                  if isinstance(next(iter(r['formal_max_after'])), str) else "")
    print("\nC4v:", json.dumps(j["C4v"]))
    print("checks:", json.dumps(j["checks"]))
