"""desc.py D T [TAU_C]: solution 4's start at D with the period T, from the states of st/ (48 points); the period is not fixed by the equations.
desc.py mix A B T OUT: the point with the period T on the line through the states A and B."""
import os, re, subprocess, sys, numpy as np
from rt_shoot import read, write
X = os.path.expanduser("~/Source/out-rt3start/target/quick/rtshoot")
os.environ.update(RAYON_NUM_THREADS="4", OPENBLAS_NUM_THREADS="1")
def run(log, *a):
    r = subprocess.run([X, *a], capture_output=True, text=True); t = r.stdout + r.stderr
    with open(log, "w") as f: f.write(" ".join(a) + "\n" + t + f"END rc {r.returncode}\n")
    return t
def period(f):
    t = run(f[:-4] + ".resid", "resid", f, "--kc=160", "--ks=320"); m = re.search(r"max\|F\| (\S+); Delta (\S+)", t); return float(m[1]), float(m[2])
def mix(a, b, T, out):
    (h, A), (_, B) = read(a), read(b); A, B = sum(A), sum(B); da, db = period(a)[1], period(b)[1]; c = (T - da) / (db - da)
    if abs(c) > 1.5: c = 1.0; print("weight too large: the second state itself", flush=True)
    write(out, h["D"], h["M"], h["nodes"], [A + c * (B - A)]); print(f"mix {a} {da:.9f}, {b} {db:.9f}: weight {c:+.3f} on the second, |change| {abs(c) * abs(B - A).max():.1e}", flush=True)
if __name__ == "__main__":
    if sys.argv[1] == "mix": mix(sys.argv[2], sys.argv[3], float(sys.argv[4]), sys.argv[5]); sys.exit()
    D, T, tau = sys.argv[1], float(sys.argv[2]), (sys.argv[3:] + ["1e-8"])[0]
    near = sorted((f for f in os.listdir("st") if re.fullmatch(r"[0-9.]+\.rts", f)), key=lambda f: abs(1 / float(f[:-4]) - 1 / float(D)))
    for n in (5, 6):
        run(f"q{n}_{D}.log", "predict", f"q{n}_{D}.rts", *(f"st/{f}" for f in near[:n]), f"--to={D}", "--by=1/D"); print(f"D {D} from {' '.join(near[:n])}: |F|, Delta {period(f'q{n}_{D}.rts')}", flush=True)
    mix(f"q5_{D}.rts", f"q6_{D}.rts", T, f"start_{D}.rts"); print("start:", period(f"start_{D}.rts"), flush=True)
    t = run(f"b_{D}.log", "newton", f"start_{D}.rts", f"b_{D}.rts", "--kc=160", "--ks=320", "--weak=130", "--fast=1", f"--tau_c={tau}", "--pass=1e-4", "--tol=1e-5", "--noise=1e-12,1e-15", "--iter=8")
    print("\n".join(l[:230] for l in t.splitlines() if "lowest" not in l), flush=True)
