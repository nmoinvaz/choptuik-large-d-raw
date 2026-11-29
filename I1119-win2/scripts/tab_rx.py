"""#1119 step 3: tabulate the relaxed-products memory profiles (ks_memcols.py / ks_mem.py JSON) and fit peak = shared + T x per thread.

    python3 tab_rx.py DIR   (reads DIR/rx_hz_<build>_<state>_t<T>[_c1]_ks<ks>.json and rx_resid_<build>_<state>_t<T>_ks<ks>.json)

The peak is the allocator peak of allocations of at least 1 MiB (memprof). Per order = KiB per series order (peak / ks).
"""
import glob
import json
import os
import re
import sys

d = sys.argv[1]
rows = []
for f in sorted(glob.glob(os.path.join(d, "rx_hz_*.json"))):
    m = re.match(r"rx_hz_(\w+?)_(S\d+)_t(\d+)(_c1|_big)?_ks(\d+)\.json", os.path.basename(f))
    if not m:
        continue
    j = json.load(open(f))
    rows.append(("hz", m[1], m[2], int(m[3]), m[4] or "", int(m[5]), len(j["cols"]), j["table"]["peak"] / 2**20, j["seconds"]))
for f in sorted(glob.glob(os.path.join(d, "rx_resid_*.json"))):
    m = re.match(r"rx_resid_(\w+?)_(S\d+)_t(\d+)_ks(\d+)\.json", os.path.basename(f))
    if not m:
        continue
    j = json.load(open(f))
    rows.append(("resid", m[1], m[2], int(m[3]), "", int(m[4]), 1, j["residual"]["peak"] / 2**20, j["residual_s"]))
print(f"{'kind':6} {'build':5} {'state':4} {'T':>2} {'cols':>4} {'ks':>6} {'peak MiB':>9} {'KiB/order':>9} {'s':>7}")
for r in sorted(rows, key=lambda r: (r[0], r[1], r[2], r[5], r[3])):
    print(f"{r[0]:6} {r[1]:5} {r[2]:4} {r[3]:2d} {r[6]:4d} {r[5]:6d} {r[7]:9.1f} {r[7] * 1024 / r[5]:9.1f} {r[8]:7.1f}{'  ' + r[4] if r[4] else ''}")
print()
print("fit per (kind=hz, build, state, ks): peak(T columns on T threads) = shared + T x per thread, from the smallest and largest T")
g = {}
for r in rows:
    if r[0] == "hz" and not r[4] and r[3] == r[6]:
        g.setdefault((r[1], r[2], r[5]), {})[r[3]] = r[7]
for k, v in sorted(g.items()):
    ts = sorted(v)
    if len(ts) < 2:
        continue
    t0, t1 = ts[0], ts[-1]
    per = (v[t1] - v[t0]) / (t1 - t0)
    sh = v[t0] - t0 * per
    print(f"{k[0]:5} {k[1]:4} ks {k[2]:6}: per thread {per:8.1f} MiB = {per * 1024 / k[2]:6.1f} KiB/order, shared {sh:7.1f} MiB = {sh * 1024 / k[2]:5.1f} KiB/order  (T {t0}..{t1})")
