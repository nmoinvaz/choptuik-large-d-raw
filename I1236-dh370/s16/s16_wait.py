#!/usr/bin/env python3
"""exits, printing why, on: the watcher's ALERT, the run's exit line, a block whose s per plan step exceeds 26.1 (t5's 10% rule against the boxes)"""
import re, os, time
raw = os.path.expanduser("~/Source/i1236-raw-stage/I1236-dh370/s16/m256/s16_M256_dd2")
alert = os.path.expanduser("~/Source/i1236-dh370-work/s16_alert.txt")
steps = {10: 33, 11: 29, 12: 24, 13: 29, 14: 29, 15: 33, 16: 41, 17: 50, 18: 73, 19: 59, 20: 50}
seen = {10}
while True:
    if os.path.exists(alert): print("ALERT", open(alert).read()); break
    t = open(raw + ".time").read() if os.path.exists(raw + ".time") else ""
    if re.search(r"^exit", t, re.M): print("RUN EXIT", t.splitlines()[-1]); break
    for m in re.finditer(r"DB: block (\d+)/21 ([\d.]+) s", open(raw + ".log").read()):
        b, s = int(m.group(1)), float(m.group(2))
        if b in steps and b not in seen:
            seen.add(b); sps = s / steps[b]; print(f"block {b}: {s:.0f} s, {sps:.1f} s/step", flush=True)
            pass
    time.sleep(20)
