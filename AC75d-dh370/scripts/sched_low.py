#!/usr/bin/env python3
"""Runs queue.txt (one `NAME ARGS...` per line, in order) one job per core. cores.txt (a cpu list such as `8 9 10 11`) is
re-read before every launch, so cores can be added while it runs. A job whose NAME.exit exists is skipped."""
import os, sys, time, subprocess, shlex
S = os.path.expanduser('~/Source/ac75d-raw-stage/AC75d-dh370')
jobs = [l.split(None, 1) for l in open(S + '/queue_low.txt') if l.strip() and not l.startswith('#')]
running = {}  # core -> (Popen, name)
while jobs or running:
    for c, (p, n) in list(running.items()):
        if p.poll() is not None:
            del running[c]
    cores = [int(x) for x in open(S + '/cores_low.txt').read().split()]
    free = [c for c in cores if c not in running]
    while jobs and free:
        name, args = jobs.pop(0)
        if os.path.exists('%s/counts/%s.exit' % (S, name)):
            continue
        c = free.pop(0)
        running[c] = (subprocess.Popen([S + '/scripts/count_job.sh', name] + shlex.split(args), env=dict(os.environ, CORES=str(c))), name)
    time.sleep(15)
open(S + '/queue_low.done', 'w').write(time.strftime('%F %T', time.gmtime()) + '\n')
