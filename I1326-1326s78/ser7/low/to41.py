import os, sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
sys.path.insert(0, "/home/nathan/Source/out-1326s78/ser"); import steplog
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD"
F = "/home/nathan/Source/out-1326s78/ser/march7"; M, J, a = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
os.makedirs(f"{F}/m{M}", exist_ok=True)
for D in sys.argv[4:]:
    r = N.solve(f"{F}/g33_J{J}_a{a}_D{D}.npz", f"{F}/m{M}/h{M}_J{J}_a{a}_D{D}.npz", D, M, J, 0.0, float(a))
    print("TO41", D, None if r is None else f"Delta {r[0]:.12f} res {r[1]:.1e} {r[2]:.0f}s", flush=True)
