#!/usr/bin/env python3
"""Cost of the kf 21 polish of the 754 pinned rows, from sweep_basin.txt (the kf 13 polish's measured convergence rate and seconds by D bin)
and the measured cost of the kf 21 stage after a kf 13 polish (kf 13 + kf 21 / kf 13 = 2.07 at D 68, 2.15 at D 70.1, BAR.md B6; at D 73 the
direct kf 21 stage stalls and the chain goes through kf 17: 71 + 156 + 144 s, B8c). No new run. The kf 21 stage is taken to converge wherever
the kf 13 polish did (a lower bound on the cost: its rate is measured at three D only, not by bin).

    python3 -I sweep_kf21.py sweep_basin.txt
"""
import re
import sys

STAGE = (1.07, 1.15)   # seconds of the kf 21 stage per second of the kf 13 polish, D 68 and D 70.1
KF17_D73 = 156.0       # the extra stage the chain needs at D 73, seconds
rows = []
for line in open(sys.argv[1]):
    m = re.match(r"\s+(\d+\.\d)-\s*(\d+\.\d)\s+(\d+)\s+\d+\s+\d+\s+([\d.]+)\s+(\d+)\s+\d+\s+([\d.]+)\s+([\d.]+)\s+(\d+)\s*$", line)
    if m:
        lo, hi, n, rate, s_conv, h13, h13cap, done = m.groups()
        rows.append((float(lo), float(hi), int(n), float(rate), float(s_conv), float(h13cap), int(done)))
print("D bin         rows  rows done at kf 13 (300 s cap)  s kf 13  kf 21 stage job-h (low, high)  kf 13 job-h cap")
tot_lo = tot_hi = tot13 = 0.0
for lo, hi, n, rate, s, h13cap, done in rows:
    extra = done * KF17_D73 / 3600 if lo >= 72.7 else 0.0
    a, b = (done * s * f / 3600 + extra for f in STAGE)
    tot_lo += a
    tot_hi += b
    tot13 += h13cap
    print(f"{lo:5.1f}-{hi:5.1f} {n:5d} {done:10d} {s:18.0f} {a:14.2f} {b:8.2f} {h13cap:16.2f}" + ("   (incl. the kf 17 stage)" if extra else ""))
print(f"all   {sum(r[2] for r in rows):5d} {sum(r[6] for r in rows):10d} {'':18s} {tot_lo:14.2f} {tot_hi:8.2f} {tot13:16.2f}")
print(f"kf 13 then kf 21: {tot13 + tot_lo:.1f} to {tot13 + tot_hi:.1f} job-h (kf 13 alone {tot13:.1f})")
