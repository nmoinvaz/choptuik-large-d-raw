"""#1124: summarize a tl_sampler.py file (per-thread /proc samples, one per second).

    python3 tl_report.py FILE.tl.tsv [--bin=SECONDS] [--csv=OUT.csv]

Per tick: the threads in state R (running or runnable), the CPU ticks all threads used since the last tick (the
effective cores, at 100 ticks a second), the process's RSS. Prints the share of ticks with n threads running, the mean
effective cores, and a table by time bin (default 120 s): mean running threads, mean cores, threads that used CPU in
the bin. --csv writes one row per tick: t, running, cores, rss_mib.
"""
import collections
import sys

pos = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
binw = float(opt.get("bin", "120"))
ticks = collections.OrderedDict()  # t -> {tid: (state, cpu)}
rss = {}
for line in open(pos[0]):
    if line.startswith("# "):
        p = line.split()
        if len(p) == 3 and p[1][0].isdigit():
            rss[float(p[1])] = int(p[2])
        continue
    t, tid, st, cpu, _ = line.rstrip("\n").split("\t")
    ticks.setdefault(float(t), {})[tid] = (st, int(cpu))
ts = list(ticks)
rows = []
prev = {}
prev_t = None
for t in ts:
    cur = ticks[t]
    run = sum(1 for st, _ in cur.values() if st == "R")
    if prev_t is None:
        cores = 0.0
    else:
        d = sum(max(0, c - prev.get(tid, (0, c))[1]) for tid, (_, c) in cur.items())
        cores = d / 100.0 / max(t - prev_t, 1e-9)
    rows.append((t, run, cores, rss.get(t, 0) / 1024))
    prev, prev_t = cur, t
n = len(rows)
print(f"{pos[0]}: {n} ticks, {rows[-1][0]:.0f} s, peak RSS {max(r[3] for r in rows):.0f} MiB")
print(f"mean running threads {sum(r[1] for r in rows) / n:.2f}, mean effective cores {sum(r[2] for r in rows[1:]) / max(n - 1, 1):.2f}")
hist = collections.Counter(r[1] for r in rows)
print("threads running: share of ticks")
for k in sorted(hist):
    print(f"  {k:2d}: {100 * hist[k] / n:5.1f}%")
print(f"{'bin start s':>11} {'running':>8} {'cores':>6} {'rss MiB':>8}")
b0 = 0.0
while b0 < rows[-1][0]:
    sel = [r for r in rows if b0 <= r[0] < b0 + binw]
    if sel:
        print(f"{b0:11.0f} {sum(r[1] for r in sel) / len(sel):8.2f} {sum(r[2] for r in sel) / len(sel):6.2f} {sel[-1][3]:8.0f}")
    b0 += binw
if opt.get("csv"):
    with open(opt["csv"], "w") as f:
        f.write("t,running,cores,rss_mib\n")
        for r in rows:
            f.write(f"{r[0]:.2f},{r[1]},{r[2]:.2f},{r[3]:.0f}\n")
