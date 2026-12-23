"""launch.py LOG CWD CMD...: run CMD detached in its own session at nice 10, one BLAS thread; LOG ends 'job rc N'"""
import os
import subprocess
import sys

log, cwd, cmd = sys.argv[1], sys.argv[2], sys.argv[3:]
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1", PYTHONUNBUFFERED="1")
sh = 'nice -n 10 "$@"; echo "job rc $? $(date -u "+%Y-%m-%d %H:%M:%S")"'
with open(log, "a") as fh:
    fh.write("cwd " + cwd + "\ncmd " + " ".join(cmd) + "\n")
    fh.flush()
    p = subprocess.Popen(["/bin/bash", "-c", sh, "job"] + cmd, cwd=cwd, stdout=fh, stderr=subprocess.STDOUT, env=env,
                         start_new_session=True)
print("pgid", p.pid)
