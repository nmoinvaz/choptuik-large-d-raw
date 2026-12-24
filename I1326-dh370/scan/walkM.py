#!/usr/bin/env python3
"""walkM.py LIST H0 DSTOP [--M=96] [--threads=8] [--up=1e-8] [--hmax=0.25] [--hmin=0.0078125] [--mutate]
Degree 5 walk of the M (default 96, venv-1326k) all-free state down in D (t5's recipe, #1326): LIST holds one state path per line (any order, one
grid). Each step: D = lowest D - h, solve.sh with the six states nearest in D (degree 5 in 1/(D-2)), --it_max 6. After a
step: first |dz| < --up (1e-8) doubles h, first lam < 1 halves h (also on more than 4 steps), and the top harmonic of the grid above --thmax (5e-5) stops the walk (exit 3). Rows (D, h, start |F|, first |dz|, first lam, steps, Delta) go
to start_errors.tsv; the path is appended to LIST. Stops on a step that does not converge ("^  converged;" in the log, never
"NOT converged"), on 90 min for one D, or at DSTOP. --mutate: tests the converged pattern against a planted failed log and
exits 1 if the failed log is accepted."""
import json, os, re, subprocess, sys, time
OUT = os.path.expanduser("~/Source/out-1326d")
R = os.path.expanduser("~/Source/rawpush.1326d/I1326-dh370/scan/full/lift/")
CONV = r"^  converged;"
a = [x for x in sys.argv[1:] if not x.startswith("--")]
opt = {k: v for k, v in (x[2:].split("=") for x in sys.argv[1:] if x.startswith("--") and "=" in x)}
if "--mutate" in sys.argv:
    bad = re.search("converged;", "    NOT converged; Delta 3.8", re.M)
    ok = re.search(CONV, "    NOT converged; Delta 3.8", re.M)
    print("old pattern accepts the failed log:", bool(bad), "| new pattern accepts it:", bool(ok)); sys.exit(1 if ok else 0)
lst, h, dstop = a[0], float(a[1]), float(a[2])
up = float(opt.get("up", 1e-8))
thmax = float(opt.get("thmax", 1e-5))
M = int(opt.get("M", 96))
PY = os.path.expanduser("~/Source/venv-1326k/bin/python")
th, hmax, hmin = opt.get("threads", "8"), float(opt.get("hmax", 0.25)), float(opt.get("hmin", 0.0078125))
lscale, dry = float(opt.get("limit_scale", 1)), "--dry" in sys.argv
last_log = opt.get("last_log", f"{OUT}/logs/solve_rs96_M96_knone_D7.5_s.log")
def contraction(log):
    # C = gain x |F after| / |dz|^2, largest over the steps of the log with |dz| > 1e-9 (t5's measure of the basin)
    pat = r"^  it \d+: \|F\| \S+ -> (\S+), \|dz\| (\S+), .*?Delta's gain (\S+),"
    return max(float(g) * float(f) / float(dz) ** 2 for f, dz, g in re.findall(pat, open(log).read(), re.M) if float(dz) > 1e-9)
def states():
    out = []
    for p in open(lst).read().split():
        m = re.search(rf"/(?:M{M}_knone|rs{M}_M{M}_knone)_D([0-9.]+?)(?:_d5|_s)?/", p) or re.search(r"jump_s_D([0-9.]+?)(?:_x[0-9.]+)?\.npz$", p)
        out.append((float(m.group(1)), p))
    return sorted(out)
while True:
    st = states(); D = round(st[0][0] - h, 6)
    if D < dstop - 1e-9: break
    while True:
        six = sorted(st, key=lambda t: abs(t[0] - D))[:6]
        out = subprocess.run([PY, f"{OUT}/guess_spread.py", f"{D:g}", ",".join(p for _, p in six)], capture_output=True, text=True).stdout
        sp = float(out.split()[0]); C = contraction(last_log); lim = 0.3 / C * lscale
        print(time.strftime("%H:%M", time.gmtime()), f"D {D} h {h:g}: guess spread {sp:.2e}, limit 0.3/C {lim:.2e} (C {C:.2e})", flush=True)
        if sp <= lim: break
        if h <= hmin: print("stop: spread above the limit at hmin"); sys.exit(4)
        h = max(h / 2, hmin); D = round(st[0][0] - h, 6)
    if dry: sys.exit(0)
    tag =f"M{M}_knone_D{D:g}_d5"; log = f"{OUT}/logs/solve_{tag}.log"
    env = dict(os.environ, EXTRA="--it_max 6", DEG="5", KC="330", PYV=PY)
    t0 = time.time()
    cmd = ["timeout", "5400", "bash", f"{OUT}/solve.sh", tag, f"{D:g}", ",".join(p for _, p in six), "1", "200", "none", "dd", "qd", "1e-26", th]
    print(time.strftime("%H:%M", time.gmtime()), "D", D, "h", h, "from", [d for d, _ in six], flush=True)
    subprocess.run(cmd, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    txt = open(log).read()
    m0 = re.search(r"start: max \|F\| ([0-9.e+-]+)", txt)
    its = re.findall(r"^  it (\d+): \|F\| ([0-9.e+-]+) -> ([0-9.e+-]+), \|dz\| ([0-9.e+-]+), .*?lam ([0-9.e+-]+)", txt, re.M)
    conv = re.search(CONV + r" Delta (\S+); saved (\S+)", txt, re.M)
    row = [str(D), f"{h:g}", m0.group(1) if m0 else "-", its[0][3] if its else "-", its[0][4] if its else "-", str(len(its)),
           conv.group(1)[:25] if conv else "NOT CONVERGED", f"{time.time()-t0:.0f}s"]
    open(f"{OUT}/start_errors.tsv", "a").write("\t".join(row) + "\n")
    print("\t".join(row), flush=True)
    if not conv:
        print("stop: D", D, "did not converge (see", log, ")"); sys.exit(2)
    open(lst, "a").write(conv.group(2) + "\n"); last_log = log
    dz, lam = float(its[0][3]), float(its[0][4])
    ph = subprocess.run([PY, f'{OUT}/p1harm.py', conv.group(2)], capture_output=True, text=True, env=dict(os.environ, OPENBLAS_NUM_THREADS="1")).stdout
    thv = json.loads(ph.strip().splitlines()[-1])["top"]
    open(f'{OUT}/start_errors.tsv', 'a').write(f'#\t{D}\tp1 top harmonic of M {M} {thv:.2e}\n')
    if thv > thmax: print('stop: top harmonic', thv, 'above', thmax, 'at D', D); sys.exit(3)
    if lam < 1 or len(its) > 4: h = max(h / 2, hmin)
    elif dz < up: h = min(h * 2, hmax)
