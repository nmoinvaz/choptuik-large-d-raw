#!/usr/bin/env python3
"""Samples a build's process tree and the machine's available memory every INTERVAL s.

usage: sample_1294.py ROOT_PID LOG [--interval 10] [--kill_below GB]

Available = free + inactive + speculative pages (the measure of the build gates). Logs one line per sample: time, available GB,
the tree's summed RSS, its largest process, the process count. The tree is the descendants of ROOT_PID, never ROOT_PID itself
and never this process. With --kill_below, two samples in a row below GB end the tree (SIGTERM, then SIGKILL after 20 s):
it protects the other jobs of the machine and stops nothing outside the tree. Ends when ROOT_PID does.
"""
import os, re, signal, subprocess, sys, time
from datetime import datetime, timezone


def avail_gb():
    out = subprocess.run(["vm_stat"], capture_output=True, text=True).stdout
    page = int(re.search(r"page size of (\d+) bytes", out).group(1))
    n = 0
    for key in ("Pages free", "Pages inactive", "Pages speculative"):
        n += int(re.search(key + r":\s+(\d+)", out).group(1))
    return n * page / 1e9


def tree(root):
    out = subprocess.run(["ps", "-axo", "pid=,ppid=,rss="], capture_output=True, text=True).stdout
    rows = {}
    kids = {}
    for line in out.splitlines():
        p, pp, rss = (int(x) for x in line.split())
        rows[p] = rss
        kids.setdefault(pp, []).append(p)
    seen, stack = [], list(kids.get(root, []))
    me = os.getpid()
    while stack:
        p = stack.pop()
        if p != me and p not in seen:
            seen.append(p)
            stack.extend(kids.get(p, []))
    return seen, rows


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


def main():
    a = sys.argv[1:]
    root, log = int(a[0]), a[1]
    interval, kill_below = 10.0, None
    for i, x in enumerate(a):
        if x == "--interval":
            interval = float(a[i + 1])
        if x == "--kill_below":
            kill_below = float(a[i + 1])
    low = 0
    peak_sum = peak_one = 0.0
    min_av = 1e9
    with open(log, "a") as f:
        while alive(root):
            pids, rows = tree(root)
            av = avail_gb()
            s = sum(rows[p] for p in pids) / 1e6
            m = max((rows[p] for p in pids), default=0) / 1e6
            peak_sum, peak_one, min_av = max(peak_sum, s), max(peak_one, m), min(min_av, av)
            t = datetime.now(timezone.utc).strftime("%H:%M:%S")
            f.write(f"{t} avail {av:.2f} GB tree {s:.2f} GB largest {m:.2f} GB procs {len(pids)}\n")
            f.flush()
            low = low + 1 if (kill_below is not None and av < kill_below) else 0
            if low >= 2:
                f.write(f"{t} KILL: available {av:.2f} GB below {kill_below} GB twice; ending the tree of {root}\n")
                f.flush()
                for p in pids:
                    try:
                        os.kill(p, signal.SIGTERM)
                    except ProcessLookupError:
                        pass
                time.sleep(20)
                for p in pids:
                    try:
                        os.kill(p, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                low = 0
            time.sleep(interval)
        f.write(f"END peak_tree {peak_sum:.2f} GB peak_largest {peak_one:.2f} GB min_avail {min_av:.2f} GB\n")


if __name__ == "__main__":
    main()
