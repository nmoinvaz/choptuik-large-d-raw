#!/usr/bin/env python3
"""Stand-in stop rules for a lift that is already running (#1231): memory over 12 GB or the deadline kills the child's
tree. run_point.py (the lift's parent, which reads its output through a pipe) is stopped while this runs, and continued
when the child ends so that it writes its log and exit files.

  watch_pid.py CHILD_PID RUN_POINT_PID DEADLINE_EPOCH LOGFILE
"""
import os
import signal
import subprocess
import sys
import time

child, rp, deadline, logf = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]


def rows():
    out = subprocess.run(["ps", "-axo", "pid=,ppid=,rss="], capture_output=True, text=True).stdout.split("\n")
    return [tuple(map(int, ln.split())) for ln in out if ln.strip()]


def tree(pid):
    r = rows()
    keep, grew = {pid}, True
    while grew:
        grew = False
        for q, pp, _ in r:
            if pp in keep and q not in keep:
                keep.add(q)
                grew = True
    return keep, sum(x for q, _, x in r if q in keep) / 1048576.0


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


def note(s):
    with open(logf, "a") as f:
        f.write(f"# watch_pid {time.strftime('%F %T', time.gmtime())} UTC: {s}\n")


peak = 0.0
why = None
while alive(child):
    keep, gb = tree(child)
    peak = max(peak, gb)
    if gb > 12:
        why = f"memory {gb:.1f} GB over 12 GB"
    elif time.time() > deadline:
        why = "deadline"
    if why:
        note(f"STOP {why}")
        for q in keep:
            os.system(f"kill -9 {q} 2>/dev/null")
        break
    time.sleep(5)
note(f"child ended, peak RSS {peak:.2f} GB; continuing run_point {rp}")
os.kill(rp, signal.SIGCONT)
