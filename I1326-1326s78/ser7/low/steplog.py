import os, subprocess
import ladder_n
_run = subprocess.run
def run(cmd, *a, **k):
    r = _run(cmd, *a, **k)
    try:
        if "FASTDD" in cmd[2] or "FASTDD" in cmd[3]:
            tag = os.path.basename(cmd[5]).replace(".txt.part", "")
            open(f"/home/nathan/Source/out-1326s78/ser/steplogs/{tag}.out", "w").write(r.stdout)
    except Exception: pass
    return r
class _P:
    def __getattr__(self, n): return getattr(subprocess, n)
    run = staticmethod(run)
ladder_n.subprocess = _P()
