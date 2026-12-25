#!/usr/bin/env python3
"""The fifth on 48 points, down in D: each D from the polynomial in 1/(D-2) through the nearest 48-point states
(sixth_walk.py --guess), solved by sixth_grid.py with one Jacobian. A D that fails is put off and the D halfway in 1/(D-2)
to the nearest state is solved first (up to 3 deep). usage: down48.py STATEDIR D1,D2,... [threads] [kf]"""
import glob, json, os, subprocess, sys, time
sd, grid = sys.argv[1], sys.argv[2].split(",")
th, kf = (sys.argv[3] if len(sys.argv) > 3 else "2"), (sys.argv[4] if len(sys.argv) > 4 else "5")
hp, py = "/home/nathan/Source/choptuik-1326s5/hp", "/home/nathan/Source/venv-1326s5/bin/python"
env = dict(os.environ, HP_EXACT_RECIP="1", HP_EXACT_DMAT="1", HP_HORIZON_RELAXED="1", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
           PYTHONPATH=f"{hp}:/home/nathan/Source/choptuik-1326s5/solver/proof")


def sh(args, log):
    with open(log, "a") as f:
        return subprocess.run(["nice", "-n", "12", py, "-u", *args], stdout=f, stderr=subprocess.STDOUT, env=env).returncode


def states():
    out = {}
    for p in glob.glob(f"{sd}/D*.npz"):
        b = os.path.basename(p)[1:-4]
        if "_" not in b and ".failed" not in b and os.path.exists(p + ".jsonl"):
            out[float(b)] = p
    return out


def solve(D, depth=0):
    Ds = f"{D:.8f}".rstrip("0").rstrip(".")
    st = states()
    n = len(st)
    log = f"{sd}/D{Ds}.log"
    t0 = time.time()
    rc = sh([f"{hp}/sixth_walk.py", "--guess", Ds, f"{sd}/D{Ds}_guess.npz", "--states", ",".join(st.values()), "--M", "48",
             "--deg", str(min(n - 1, 4))], log)
    if rc == 0:
        rc = sh([f"{hp}/sixth_grid.py", f"{sd}/D{Ds}_guess.npz", f"{sd}/D{Ds}.npz", "--M", "48", "--kf", kf, "--threads", th,
                 "--ks", "500", "--allow_unraw"], log)
    print(f"D {Ds}: exit {rc}, {time.time() - t0:.0f} s, {n} states, deg {min(n - 1, 4)}", flush=True)
    if rc == 0:
        return True
    for f in glob.glob(f"{sd}/D{Ds}.npz*") + glob.glob(f"{sd}/D{Ds}.log"):
        os.rename(f, f.replace(f"D{Ds}", f"D{Ds}.failed{depth}", 1))
    if depth >= 3:
        return False
    near = min(st, key=lambda d: abs(1 / (d - 2) - 1 / (D - 2)))
    mid = 2 + 1 / (0.5 * (1 / (near - 2) + 1 / (D - 2)))
    mid = round(mid * 16) / 16
    if mid == near or mid == D:
        return False
    return solve(mid, depth + 1) and solve(D, depth + 1)


for D in grid:
    if float(D) in states() or not solve(float(D)):
        if float(D) not in states():
            print(f"STOP at D {D}", flush=True)
            sys.exit(1)
print("grid done", flush=True)
