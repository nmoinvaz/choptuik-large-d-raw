"""lane.py JOBS: run the lines of JOBS one after another, each `LOG SCRIPT ARGS...` through low.py; lines appended to
JOBS while it runs are picked up.  A line `stop` ends the lane."""
import os, shlex, subprocess, sys, time

jobs, done = sys.argv[1], 0
here = os.path.dirname(os.path.abspath(__file__))
idle = 0
while True:
    lines = [l.strip() for l in open(jobs, encoding="utf-8") if l.strip() and not l.startswith("#")]
    if done >= len(lines):
        time.sleep(20); idle += 20
        if idle > 3600: break
        continue
    idle = 0
    line = lines[done]; done += 1
    if line == "stop": break
    subprocess.run([sys.executable, os.path.join(here, "low.py")] + shlex.split(line, posix=True),
                   creationflags=0x4000)
