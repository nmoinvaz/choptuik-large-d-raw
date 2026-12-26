import os, sys
os.environ["LADDER_THREADS"] = "2"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
O = "/home/nathan/Source/out-1326s78/ser"; F = f"{O}/jc"; os.makedirs(F, exist_ok=True)
D = sys.argv[1]; M = int(sys.argv[2]); src = sys.argv[3]; prev = None
for a in [float(x) for x in sys.argv[4].split(",")]:
    for J in [int(x) for x in sys.argv[5].split(",")]:
        dst = f"{F}/D{D}_M{M}_a{a}_J{J}.npz"; r = N.solve(src, dst, D, M, J, a=a)
        if not r: print("JCONV", D, M, a, J, "no solve", flush=True); break
        print("JCONV", D, M, a, J, f"{r[0]:.12f}", "step", None if prev is None else f"{abs(r[0]-prev):.1e}", f"{r[2]:.0f}s", flush=True); prev = r[0]; src = dst
