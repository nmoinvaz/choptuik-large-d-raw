import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FASTDD"
T = "/home/nathan/Source/out-1326s78/ser/chk"; D, J, a = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
r = N.solve(f"{T}/M57_J{J}_a{a}_D{D}.npz", f"{T}/M57b_J{J}_a{a}_D{D}.npz", D, 57, J, 0.0, a)
print("M57b", D, None if r is None else f"Delta {r[0]:.12f} res {r[1]:.1e} {r[2]:.0f}s", flush=True)
