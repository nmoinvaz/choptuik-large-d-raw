#!/usr/bin/env python3
"""logs a block's overrun of 1.5 x steps x 24 s (block 21: 1500 s) and the run's 23900 s; writes ALERT, kills nothing. usage: s16_watch.py LOG ALERT"""
import sys, time, re, os
log, alert = sys.argv[1:3]
steps = {10: 33, 11: 29, 12: 24, 13: 29, 14: 29, 15: 33, 16: 41, 17: 50, 18: 73, 19: 59, 20: 50}
lim = {b: 1.5 * s * 24 for b, s in steps.items()}; lim[21] = 1500.0; lim[10] += 120
t0 = last = time.time(); done = -1
while True:
    txt = open(log).read() if os.path.exists(log) else ""
    nb = [int(m) for m in re.findall(r"DB: block (\d+)/21", txt)]
    if nb and nb[-1] != done:
        done = nb[-1]; last = time.time()
        print(time.strftime("%F %T", time.gmtime()), "block", done, "done", flush=True)
        if done == 21: break
    nxt = done + 1 if done >= 9 else 10
    if nxt in lim and time.time() - last > lim[nxt]:
        open(alert, "w").write(f"block {nxt} past {lim[nxt]:.0f} s at {time.strftime('%F %T', time.gmtime())}\n"); break
    if time.time() - t0 > 23900:
        open(alert, "w").write("run past 23900 s\n"); break
    time.sleep(15)
print("watch ended", time.strftime("%F %T", time.gmtime()), flush=True)
