#!/usr/bin/env python3
"""walk5.py LIST H0 DSTOP [--threads=8] [--up=1e-8] [--hmax=0.25] [--hmin=0.0078125] [--mutate]
Degree 5 walk of the M 64 all-free state down in D (t5's recipe, #1326): LIST holds one state path per line (any order, one
grid). Each step: D = lowest D - h, solve.sh with the six states nearest in D (degree 5 in 1/(D-2)), --it_max 6. After a
step: first |dz| < --up (1e-8) doubles h, first lam < 1 halves h (also on more than 4 steps), and the top harmonic of the grid above --thmax (5e-5) stops the walk (exit 3). Rows (D, h, start |F|, first |dz|, first lam, steps, Delta) go
to start_errors.tsv; the path is appended to LIST. Stops on a step that does not converge ("^  converged;" in the log, never
"NOT converged"), on 90 min for one D, or at DSTOP. --mutate: tests the converged pattern against a planted failed log and
exits 1 if the failed log is accepted."""
import os, re, subprocess, sys, time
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
thmax = float(opt.get("thmax", 5e-5))
th, hmax, hmin = opt.get("threads", "8"), float(opt.get("hmax", 0.25)), float(opt.get("hmin", 0.0078125))
def states():
    out = []
    for p in open(lst).read().split():
        m = re.search(r"/(?:M64_knone|rg035_M64_knone|rs64_M64_knone)_D([0-9.]+?)(?:_d5|c330)?/", p) or re.search(r"jump_s_D([0-9.]+?)(?:_x[0-9.]+)?\.npz$", p)
        out.append((float(m.group(1)), p))
    return sorted(out)
while True:
    st = states(); D = round(st[0][0] - h, 6)
    if D < dstop - 1e-9: break
    six = sorted(st, key=lambda t: abs(t[0] - D))[:6]
    tag = f"M64_knone_D{D:g}_d5"; log = f"{OUT}/logs/solve_{tag}.log"
    env = dict(os.environ, EXTRA="--it_max 6", DEG="5", KC="330")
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
    open(lst, "a").write(conv.group(2) + "\n")
    dz, lam = float(its[0][3]), float(its[0][4])
    th_s = subprocess.run([os.path.expanduser('~/Source/venv-1326m/bin/python'), f'{OUT}/th_M.py', conv.group(2)], capture_output=True, text=True).stdout
    thv = float(re.search(r'grid ([0-9.e+-]+)', th_s).group(1))
    open(f'{OUT}/start_errors.tsv', 'a').write(f'#\t{D}\ttop harmonic of M 64 {thv:.2e}\n')
    if thv > thmax: print('stop: top harmonic', thv, 'above', thmax, 'at D', D); sys.exit(3)
    if lam < 1 or len(its) > 4: h = max(h / 2, hmin)
    elif dz < up: h = min(h * 2, hmax)
