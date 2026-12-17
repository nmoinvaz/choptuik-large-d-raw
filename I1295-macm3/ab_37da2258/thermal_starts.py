import re, subprocess, datetime as dt, sys
F = "/Users/nathan/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258"
starts = {}
for l in open(F + "/run_ab.log"):
    m = re.match(r"(\d+-\d+-\d+ \d+:\d+:\d+) start (\w+) ", l)
    if m: starts[m.group(2)] = dt.datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S")   # UTC; the last start line of a name wins
offs = [0, 15, 30, 60, 120, 300, 600]
out = ["# Thermal Budget at fixed offsets after each run's start line in run_ab.log (UTC), read back from the unified log (local time = UTC - 8).",
       "# Value = the last message at or before the offset, within 5 s before it; 'cap' = none (the kernel stops logging at 65,000)..",
       "run     start     " + "  ".join(f"+{o:>3d}s" for o in offs)]
for r in ("pre_1", "post_2", "post_3", "pre_4", "pre_5"):
    t0 = starts[r]
    a = t0 - dt.timedelta(hours=8) - dt.timedelta(seconds=5)
    b = t0 - dt.timedelta(hours=8) + dt.timedelta(seconds=610)
    p = subprocess.run(["/usr/bin/log", "show", "--start", a.strftime("%Y-%m-%d %H:%M:%S"), "--end", b.strftime("%Y-%m-%d %H:%M:%S"),
                        "--style", "compact", "--predicate", 'eventMessage CONTAINS "Thermal Budget"'], capture_output=True, text=True)
    pts = []
    for l in p.stdout.splitlines():
        m = re.match(r"(\d+-\d+-\d+ \d+:\d+:\d+)\.\d+ .*Thermal Budget (\d+)$", l)
        if m: pts.append((dt.datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S") + dt.timedelta(hours=8), int(m.group(2))))
    cells = []
    for o in offs:
        t = t0 + dt.timedelta(seconds=o)
        c = [v for (tt, v) in pts if t - dt.timedelta(seconds=5) <= tt <= t]
        cells.append(f"{c[-1]:>6,}" if c else "   cap")
    out.append(f"{r:7s} {t0.strftime('%H:%M:%S')}  " + "  ".join(cells) + f"   ({len(pts)} msgs)")
open(F + "/thermal_starts.log", "w").write("\n".join(out) + "\n")
print("\n".join(out))
