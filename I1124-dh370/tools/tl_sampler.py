"""#1124: per-thread timeline of a process from /proc, no stop and no signal.

    python3 tl_sampler.py PID OUT.tsv [INTERVAL_S]

One line per thread per tick: t (seconds since the start of sampling, monotonic), tid, state (R, S, D, ...),
cumulative CPU ticks (utime + stime, 100 per second), comm. A line "# t rss_kb" per tick gives the process's RSS.
Stops when the process is gone.
"""
import os
import sys
import time

pid, out = int(sys.argv[1]), sys.argv[2]
dt = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
t0 = time.monotonic()
nxt = t0
with open(out, "w") as f:
    f.write(f"# start {time.strftime('%F %T', time.gmtime())} UTC pid {pid} interval {dt}\n")
    while os.path.exists(f"/proc/{pid}"):
        t = time.monotonic() - t0
        try:
            tids = os.listdir(f"/proc/{pid}/task")
            for tid in tids:
                try:
                    s = open(f"/proc/{pid}/task/{tid}/stat").read()
                except OSError:
                    continue
                name = s[s.index("(") + 1:s.rindex(")")]
                rest = s[s.rindex(")") + 2:].split()
                f.write(f"{t:.2f}\t{tid}\t{rest[0]}\t{int(rest[11]) + int(rest[12])}\t{name}\n")
            with open(f"/proc/{pid}/statm") as m:
                f.write(f"# {t:.2f} {int(m.read().split()[1]) * 4}\n")
        except OSError:
            break
        f.flush()
        nxt += dt
        time.sleep(max(0.0, nxt - time.monotonic()))
