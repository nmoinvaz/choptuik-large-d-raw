import os, subprocess, sys
log, cmd = sys.argv[1], sys.argv[2:]
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
with open(log, "a") as fh:
    p = subprocess.Popen(["/bin/bash", "-c", 'nice -n 19 "$@"; echo "job rc $?"', "job", *cmd], stdout=fh,
                         stderr=subprocess.STDOUT, start_new_session=True, env=env)
print(p.pid)
