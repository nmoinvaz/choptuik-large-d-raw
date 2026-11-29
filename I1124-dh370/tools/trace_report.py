"""#1124: summarize an HP_TRACE file (hp/src/trace.rs) of one residual.

    python3 trace_report.py FILE.trace [--threads=N] [--bin=SECONDS] [--which=last|first] [--csv=OUT.csv]

Reads the last (or first) residual in the file. Prints the stages (prepare, centre block, Taylor blocks as the
per-thread runs of tc spans, the horizon block), the horizon's end-of-order scopes and their products, the horizon's
progress by order, the accumulators, and a table by time bin of the threads inside spans (a thread counts once; the
thread that runs the horizon block counts all the while). --csv: one row per bin, the same columns.
"""
import collections
import sys

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
binw = float(opt.get("bin", "60"))
resid, cur = [], None
for line in open(pos[0]):
    p = line.rstrip("\n").split("\t")
    if p[0] == "R":
        cur = dict(total=float(p[2]), S=[], A=[])
        resid.append(cur)
    elif p[0] == "S" and cur is not None:
        cur["S"].append((p[1], int(p[2]), int(p[3]), float(p[4]), float(p[5])))
    elif p[0] == "A" and cur is not None:
        cur["A"].append((p[1], int(p[2]), float(p[3])))
r = resid[-1] if opt.get("which", "last") == "last" else resid[0]
T = r["total"]
S = r["S"]
nth = int(opt.get("threads", "0")) or (1 + max(s[1] for s in S))
by = collections.defaultdict(list)
for s in S:
    by[s[0]].append(s)
print(f"{pos[0]}: residual {T:.1f} s wall, {len(S)} spans, {len(resid)} residual(s) in file, {nth} threads")


def one(name):
    v = by.get(name, [])
    return v[0] if v else None


print("\nstages (thread, start s, end s, length s)")
for name in ("prepare", "left", "right"):
    for s in by.get(name, []):
        print(f"  {name:8s} th {s[1]:2d} {s[3]:9.2f} {s[4]:9.2f} {s[4] - s[3]:9.2f}")
rt = one("right")
tcs = collections.defaultdict(list)
for s in by.get("tc", []):
    tcs[s[1]].append(s)
print("\nTaylor steps (tc spans) by thread: count, first start, last end, sum of spans, idle between first and last")
tot_tc = 0.0
for th in sorted(tcs):
    v = sorted(tcs[th], key=lambda s: s[3])
    busy = sum(s[4] - s[3] for s in v)
    tot_tc += busy
    print(f"  th {th:2d} {len(v):6d} {v[0][3]:9.2f} {v[-1][4]:9.2f} {busy:9.2f} {v[-1][4] - v[0][3] - busy:9.2f}")
print(f"  sum of tc spans {tot_tc:.1f} s over {sum(len(v) for v in tcs.values())} steps")
if rt:
    last_tc = max((s[4] for s in by.get("tc", [])), default=0.0)
    print(f"\nhorizon block starts at {rt[3]:.2f} s, ends at {rt[4]:.2f} s ({rt[4] - rt[3]:.1f} s); the last Taylor step ends at"
          f" {last_tc:.2f} s; the residual ends at {T:.2f} s; after the horizon: {T - rt[4]:.2f} s")
sc = by.get("hz_scope", [])
if sc:
    print(f"\nhorizon end-of-order scopes: {len(sc)}, total {sum(s[4] - s[3] for s in sc):.1f} s, mean {sum(s[4] - s[3] for s in sc) / len(sc) * 1e3:.2f} ms,"
          f" max {max(s[4] - s[3] for s in sc) * 1e3:.1f} ms (order {max(sc, key=lambda s: s[4] - s[3])[2]})")
    print("  product (spawned task): count, total s, mean ms, max ms, share of scope time")
    scope_t = sum(s[4] - s[3] for s in sc)
    for name in sorted(n for n in by if n.startswith("step_")):
        v = by[name]
        t = sum(s[4] - s[3] for s in v)
        print(f"  {name:9s} {len(v):4d} {t:9.1f} {t / len(v) * 1e3:9.2f} {max(s[4] - s[3] for s in v) * 1e3:9.1f} {100 * t / scope_t:7.1f}%")
    ths = collections.Counter(s[1] for n in by if n.startswith("step_") for s in by[n])
    print("  tasks by thread:", dict(sorted(ths.items())))
mk = sorted(by.get("hz_k", []), key=lambda s: s[3])
if mk:
    print("\nhorizon progress: order, time s, seconds for the last 2048 orders")
    prev = None
    for s in mk:
        print(f"  {s[2]:7d} {s[3]:9.2f} {'' if prev is None else f'{s[3] - prev:9.2f}'}")
        prev = s[3]
print("\naccumulators (summed over threads): calls, seconds")
for n, c, t in r["A"]:
    if c:
        print(f"  {n:15s} {c:9d} {t:10.2f}")
# occupancy by time bin: top-level spans per thread
top = [s for s in S if s[0] in ("prepare", "tc", "left", "right") or s[0].startswith("step_")]
rows = []
b0 = 0.0
while b0 < T:
    b1 = min(b0 + binw, T)
    busy = collections.defaultdict(float)
    for s in top:
        lo, hi = max(s[3], b0), min(s[4], b1)
        if hi > lo:
            busy[(s[1], s[0] == "right")] += hi - lo
    per_th = collections.defaultdict(float)
    for (th, isr), v in busy.items():
        per_th[th] += v
    # the horizon's thread counts all the while it runs
    if rt and rt[1] >= 0:
        per_th[rt[1]] = max(per_th[rt[1]], max(0.0, min(rt[4], b1) - max(rt[3], b0)))
    cores = sum(min(v, b1 - b0) for v in per_th.values()) / (b1 - b0)
    rows.append((b0, cores, sum(1 for v in per_th.values() if v > 0.5 * (b1 - b0))))
    b0 += binw
print(f"\n{'bin start s':>11} {'busy threads':>13} {'threads >50% busy':>18}")
for b0, c, n in rows:
    print(f"{b0:11.0f} {c:13.2f} {n:18d}")
tot_busy = sum(c * min(binw, T - b0) for b0, c, _ in rows)
print(f"\nmean busy threads {tot_busy / T:.2f} of {nth} (idle share {100 * (1 - tot_busy / T / nth):.0f}% of thread-time)")
if opt.get("csv"):
    with open(opt["csv"], "w") as f:
        f.write("t,busy_threads,threads_over_half\n")
        for b0, c, n in rows:
            f.write(f"{b0:.0f},{c:.2f},{n}\n")
