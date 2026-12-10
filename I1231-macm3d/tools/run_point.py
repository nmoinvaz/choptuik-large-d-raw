#!/usr/bin/env python3
"""One resumed lift under t5's stop rules (#1231, 2026-12-10): wall over 2x its prediction, RSS over 12 GB, or a call above
1e-25 that cuts |F| by less than 10x. Output goes to O/logs/<name>.log; a stop writes O/logs/<name>.stop and exits 3.

  run_point.py NAME PRED_WALL_S HP PY -- <highm_check.py lift arguments>
"""
import os
import re
import subprocess
import sys
import time

name, pred, hp, py = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
args = sys.argv[sys.argv.index("--") + 1:]
O = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
log = open(f"{O}/logs/{name}.log", "a")
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
cmd = ["caffeinate", "-is", "nice", "-n", "10", py, "-u", "highm_check.py", "lift"] + args
log.write(f"# {time.strftime('%F %T', time.gmtime())} UTC start, pred {pred:.0f} s, limit {2 * pred:.0f} s\n# {' '.join(cmd)}\n")
log.flush()
t0 = time.time()
p = subprocess.Popen(cmd, cwd=hp, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)


def tree_rss_gb(pid):
    out = subprocess.run(["ps", "-axo", "pid=,ppid=,rss="], capture_output=True, text=True).stdout.split("\n")
    rows = [tuple(map(int, ln.split())) for ln in out if ln.strip()]
    keep, grew = {pid}, True
    while grew:
        grew = False
        for q, pp, _ in rows:
            if pp in keep and q not in keep:
                keep.add(q)
                grew = True
    return sum(r for q, _, r in rows if q in keep) / 1048576.0


stop = []
peak = 0.0
prev = None
pat = re.compile(r"newton 0: \|F\| (\S+) \|dz\| (\S+) lam (\S+)")


def kill(why):
    stop.append(why)
    log.write(f"# STOP {why}\n")
    log.flush()
    for q in subprocess.run(["pgrep", "-P", str(p.pid)], capture_output=True, text=True).stdout.split():
        os.system(f"kill -9 {q} 2>/dev/null")
    p.kill()


import threading


def watch():
    global peak
    while p.poll() is None and not stop:
        peak = max(peak, tree_rss_gb(p.pid))
        if peak > 12:
            kill(f"memory {peak:.1f} GB over 12 GB")
        elif time.time() - t0 > 2 * pred:
            kill(f"wall {time.time() - t0:.0f} s over 2x the prediction {pred:.0f} s")
        time.sleep(5)


threading.Thread(target=watch, daemon=True).start()
for ln in p.stdout:
    log.write(ln)
    log.flush()
    m = pat.search(ln)
    if m and "converged" not in ln and "no decrease" not in ln:
        f = float(m.group(1))
        if prev is not None and prev > 1e-25 and f > 0.1 * prev and not stop:
            kill(f"|F| {prev:.2e} -> {f:.2e} at the next call: cut under 10x above 1e-25")
        prev = f
rc = p.wait()
wall = time.time() - t0
log.write(f"# end rc {rc}, wall {wall:.0f} s, peak RSS {peak:.2f} GB\n")
log.close()
open(f"{O}/logs/{name}.exit", "w").write(f"rc {rc}\nwall {wall:.0f}\npeak_gb {peak:.2f}\nstop {'; '.join(stop)}\n")
sys.exit(3 if stop else rc)
