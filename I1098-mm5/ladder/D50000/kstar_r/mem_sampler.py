"""Samples the k* re-converge's and the #1146 h19 fix's resident memory, cpu and the machine's free memory once a
minute into mem.log (UTC), until run.log holds a "job rc" line. Started with the run; read-only."""
import os, re, subprocess, time
K = os.path.dirname(os.path.abspath(__file__))
out = open(os.path.join(K, "mem.log"), "a")
def sample():
    ps = subprocess.run(["ps", "-axo", "pid,rss,pcpu,command"], capture_output=True, text=True).stdout.splitlines()
    row = {}
    for l in ps:
        f = l.split(None, 3)
        if len(f) < 4 or not f[3].startswith(("/Users/nathan/venv-314/bin/python -u form_s.py", "/Users/nathan/venv-314/bin/python -u kstar_gain")):
            continue
        tag = "kstar_r" if "kstar_r" in f[3] else "h19fix" if "i1146-h19fix" in f[3] else "other"
        row[tag] = (int(f[1]) / 1048576, float(f[2]))
    vm = subprocess.run(["vm_stat"], capture_output=True, text=True).stdout
    pg = int(re.search(r"page size of (\d+)", vm).group(1))
    g = lambda n: int(re.search(n + r":\s+(\d+)", vm).group(1)) * pg / 2**30
    free = g("Pages free") + g("Pages inactive") + g("Pages speculative")
    out.write(time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()) + " " + " ".join(f"{k} rss {v[0]:.2f} GB cpu {v[1]:.0f}%" for k, v in sorted(row.items()))
              + f" free+inactive {free:.1f} GB\n")
    out.flush()
while True:
    sample()
    try:
        if re.search(r"^job rc", open(os.path.join(K, "run.log")).read(), re.M):
            break
    except OSError:
        pass
    time.sleep(60)
