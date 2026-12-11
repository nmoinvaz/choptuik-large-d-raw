"""List the M 384 states of the raw repository (origin/main of the clone it is run in, from its root) by chart type: designed (meta has h, design) or fixed tilt (no h).
Usage, from the raw repo root: python3 I1153-mm5/tools/chart_scan.py OUT.txt"""
import subprocess, io, json, re, sys, numpy as np
files = [f for f in subprocess.run(["git", "ls-tree", "-r", "--name-only", "origin/main"], capture_output=True, text=True).stdout.split()
         if f.endswith(".npz") and "M384" in f and not re.search(r"ckpt|_F\.npz|_weak|Fnew|tmap|series|_plan|jets|_X\.npz", f)]
rows = []
for f in files:
    d = subprocess.run(["git", "show", "origin/main:" + f], capture_output=True)
    try:
        a = np.load(io.BytesIO(d.stdout), allow_pickle=True)
        m = json.loads(str(a["meta"])); D = float(m["D"])
        if int(m.get("M", 0)) != 384: continue
        rows.append((D, "designed" if "h" in m else "fixed-tilt", "fail" if "fail" in f else "converged?", len(m.get("nodes", [])), f))
    except Exception: pass
rows.sort()
with open(sys.argv[1], "w") as o:
    for r in rows: o.write("%.4f  %-10s %-10s nodes %2d  %s\n" % r)
    for t in ("designed", "fixed-tilt"):
        Ds = [r[0] for r in rows if r[1] == t]
        o.write(f"{t}: {len(Ds)} files, D {min(Ds):.4f} .. {max(Ds):.4f}\n")
print(open(sys.argv[1]).read()[-200:])
