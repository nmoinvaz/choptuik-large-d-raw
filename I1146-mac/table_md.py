"""Markdown tables of far_shifts.csv for the #1146 posts: per-harmonic shift (taken + pending - carried), and the M 32
stage columns that the issue's premise table quoted (first pending dDelta, carried). Usage: python3 table_md.py far_shifts.csv"""
import csv
import sys

rows = list(csv.DictReader(open(sys.argv[1])))
Ds = sorted({int(r["D"]) for r in rows})
for M, ns in ((32, (5, 7, 9, 11, 13)), (48, (13, 15, 17, 19, 21, 23))):
    print(f"\nM {M}: shift (steps, outcome)\n")
    print("| D | " + " | ".join(f"h{n}" for n in ns) + " |")
    print("|---|" + "---|" * len(ns))
    for D in Ds:
        cells = []
        for n in ns:
            r = next((r for r in rows if int(r["D"]) == D and int(r["M"]) == M and int(r["harm"]) == n), None)
            cells.append("" if r is None else f"{float(r['shift']):.3g} ({r['steps']}, {r['outcome']})")
        if any(cells):
            print(f"| {D} | " + " | ".join(cells) + " |")
print("\nM 32 h9-h13: first pending dDelta of the stage vs carried and own shift\n")
print("| D | n | first dDelta | carried | shift |")
print("|---|---|---|---|---|")
for D in Ds:
    for n in (9, 11, 13):
        r = next((r for r in rows if int(r["D"]) == D and int(r["M"]) == 32 and int(r["harm"]) == n), None)
        if r:
            print(f"| {D} | {n} | {float(r['first_dd']):.3g} | {float(r['carried']):.3g} | {float(r['shift']):.3g} |")
