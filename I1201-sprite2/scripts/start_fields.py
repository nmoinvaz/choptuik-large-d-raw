#!/usr/bin/env python3
"""What each new row's solve started from (JSON fields Delta_start, F_start, Delta0, prev, prev2, quad, secant_r), from the raw repository's origin/main."""
import csv, json, subprocess, sys, os
RAW = os.path.expanduser("~/choptuik-large-d-raw")
w = csv.writer(open(sys.argv[2], "w", newline=""))
w.writerow(["D", "M", "Delta", "Delta_start", "Delta_minus_start", "F_start", "Delta0", "prev", "prev2", "quad", "secant_r", "wall_s", "source"])
for r in csv.DictReader(open(sys.argv[1])):
    if float(r["D"]) >= 3.0200 or r["status"] != "clean": continue
    p = subprocess.run(["git", "-C", RAW, "show", "origin/main:" + r["source"]], capture_output=True, text=True, timeout=300)
    try:
        d = json.loads(p.stdout)
    except Exception as e:
        w.writerow([r["D"], r["M"], "unreadable", str(e)[:40]]); continue
    from decimal import Decimal
    ds, d0 = d.get("Delta_start"), d.get("Delta_str") or str(d.get("Delta"))
    diff = float(Decimal(str(d0)) - Decimal(str(ds))) if ds is not None else None
    w.writerow([r["D"], r["M"], d.get("Delta"), ds if ds is None else str(ds)[:24], diff, d.get("F_start"), d.get("Delta0"), d.get("prev"), d.get("prev2"), d.get("quad"), d.get("secant_r"), d.get("wall_s"), r["source"]])
    print(r["D"], r["M"], "start-final", diff, "F_start", d.get("F_start"), "Delta0", d.get("Delta0"), "prev", d.get("prev"), flush=True)
