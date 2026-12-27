"""follow one D 12 mode of solution 2 up in D on polished states, from the previous vector and the rate extrapolated in 1/(D-2)
python3 follow_up.py TAG LAMBDA0 THREADS LEVELS D D ... : LEVELS is the list of M, e.g. 32,48 or 48,64; each level starts from the
vector of the same M at the previous D (the D 12 starts are bey/r_<TAG>_M<M>.bin, a file of one refined vector)"""
import math, os, re, subprocess, sys
import numpy as np
os.chdir("/home/nathan/Source/out-1331rates")
tag, lam0, th, levels = sys.argv[1], float(sys.argv[2]), sys.argv[3], [int(m) for m in sys.argv[4].split(",")]
ds = sys.argv[5:]
PY = "/home/nathan/Source/venv-1326n/bin/python"
MOD = "/home/nathan/Source/choptuik-1331rates/solver/rt/rt_shoot_modes.py"
CSV = "/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv"
env = dict(os.environ, RAYON_NUM_THREADS=th, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")


def sh(cmd):
    r = subprocess.run(cmd, shell=True, env=env, capture_output=True, text=True)
    return r.stdout + r.stderr


def state(d, m):
    if d == "12":
        return {32: "states/s2_d12_M32.rts", 48: "states/s2_d12_M48.rts", 64: "states/q12_M64.rts"}[m]
    return f"states/q{d}_M{m}.rts"


def delta(d):
    return float(re.search(r"Delta ([0-9.]+)", sh(f"target/quick/rtshoot resid {state(d, 32)} 2>&1 | grep -m1 Delta"))[1])


def vec(path):
    k, n = (int(q) for q in np.fromfile(path, "<u8", 2))
    a = np.fromfile(path, "<f8", offset=16).reshape(k, 2 + 2 * n)
    return a[0, 0], a[0, 1], a[0, 2:2 + n] + 1j * a[0, 2 + n:]


def put(path, rate, v):
    n = len(v)
    with open(path, "wb") as f:
        np.array([1, n], "<u8").tofile(f)
        np.concatenate([[rate, 0.0], v.real, v.imag]).astype("<f8").tofile(f)


def extrap(pts, d):
    pts = pts[-3:]
    if len(pts) == 1:
        return pts[0][1]
    x = [1 / (p[0] - 2) for p in pts]
    return float(np.polyval(np.polyfit(x, [p[1] for p in pts], len(pts) - 1), 1 / (d - 2)))


def judge(k):
    mm = re.search(r"([+-]\d\S*) ([+-]\S+)i\s+lambda (\S+) (\S+)i\s+\|Mv\|\s*(\S+)\s+constraint (\S+)\s+angle (\S+)\s+(\w+)", k)
    return mm and dict(rate=float(mm[1]), lam=float(mm[3]), mv=mm[5], con=mm[6], kind=mm[8])


def overlap(a, b):
    return round(float(abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b))), 4)


hist = [(12.0, lam0)]
prev = vec(f"bey/r_{tag}_M32.bin")[2]
for d in ds:
    dd, dl = float(d), delta(d)
    lam = extrap(hist, dd)
    rate = lam * dl / (4 * math.pi)
    t = f"f{tag}_{d}"
    k = sh(f"TH={th} bash ell1.sh {state(d, 32)} {t} {rate:.8f} 0.012 0.012 16 2 {CSV}")
    res = {32: judge(k)}
    if res[32]:
        res[32]["guess"] = round(lam, 6)
        res[32]["overlap"] = overlap(prev, vec(f"bey/r_{t}.bin")[2])
        for m in levels:
            if m == 32:
                continue
            if not os.path.exists(state(d, m)):
                res[m] = dict(err="no polished state")
                continue
            sh(f"{PY} {MOD} lift {state(d, 32)} bey/r_{t}.bin {state(d, m)} bey/vl_{t}_{m}.bin")
            out = sh(f"timeout 5400 nice -n 12 target/quick/rtshoot modes {state(d, m)} --vectors=bey/vl_{t}_{m}.bin --refine=3 --out=bey/r_{t}_{m}.bin")
            open(f"logs/r_{t}_{m}.log", "w").write(out)
            res[m] = judge(sh(f"{PY} {MOD} kinds 2 {state(d, m)} bey/r_{t}_{m}.bin logs/r_{t}_{m}.log --csv={CSV}")) or dict(err="not converged")
        hist.append((dd, res[32]["lam"]))
        prev = vec(f"bey/r_{t}.bin")[2]
    print(tag, "D", d, os.popen("date -u +%T").read().strip(), res, flush=True)
    top = res[max(m for m in levels if m in res and "lam" in (res[m] or {}))] if res[32] else None
    if not res[32] or not top or res[32]["overlap"] < 0.9 or float(top["con"]) >= 1e-3:
        print(tag, "STOP at D", d, flush=True)
        break
print(tag, "FOLLOWDONE", flush=True)
