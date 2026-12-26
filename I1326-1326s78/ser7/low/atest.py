import os, sys
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST35"
F = "/home/nathan/Source/out-1326s78/ser/march7"; T = f"{F}/atest"; os.makedirs(T, exist_ok=True)
D = sys.argv[1]; target = float(sys.argv[2]); tag = sys.argv[3]
src = f"{F}/m33_J210_a0.04_D{D}.npz"; a = 0.04
def one(src, M, J, a, name):
    dst = f"{T}/{tag}_{name}_D{D}.npz"; r = N.solve(src, dst, D, M, J, 0.0, a)
    if r is None: print("ATEST", tag, name, "no solve", flush=True); return None, None
    print("ATEST", tag, name, f"a {r[3]:.4g} Delta {r[0]:.10f} res {r[1]:.1e} {r[2]:.0f}s", flush=True); return dst, r
while abs(a - target) > 1e-9:
    a = round(min(target, a + 0.01), 4); src, r = one(src, 33, 210, a, f"M33J210a{a}")
    if src is None: sys.exit(1)
s210, r1 = one(src, 41, 210, target, "M41J210")
if s210 is None: sys.exit(1)
s250, r2 = one(s210, 41, 250, target, "M41J250")
if r1 and r2: print("ATEST", tag, f"RESULT a {target} Delta M41J250 {r2[0]:.10f} J step (210 to 250) {abs(r2[0]-r1[0]):.2e} res {r2[1]:.1e}", flush=True)
