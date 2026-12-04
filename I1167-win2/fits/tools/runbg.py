"""runbg.py CWD OUT.txt -- COMMAND...: runs the command in CWD at below-normal priority, stdout and stderr to OUT.txt, then writes OUT.txt.exit."""
import os
import subprocess
import sys
import time

cwd, out = sys.argv[1], sys.argv[2]
cmd = sys.argv[sys.argv.index("--") + 1:]
env = dict(os.environ, PYTHONUTF8="1", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONUNBUFFERED="1")
t0 = time.time()
with open(out, "wb") as fo:
    p = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=fo, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, creationflags=0x00004000)
    rc = p.wait()
with open(out + ".exit", "w") as fh:
    fh.write(f"{rc} {time.time() - t0:.0f} s\n")
