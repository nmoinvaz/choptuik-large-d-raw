import os, sys
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD"
F = "/home/nathan/Source/out-1326s78/ser/march7"; T = f"{F}/jtest"; os.makedirs(T, exist_ok=True)
D, src, a, J = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
dst = f"{T}/M33_J{J}_a{a}_D{D}.npz"; r = N.solve(src, dst, D, 33, J, 0.0, a)
print("JTEST", D, f"a {a} J {J}", r and f"Delta {r[0]:.10f} res {r[1]:.1e} {r[2]:.0f}s", flush=True)
