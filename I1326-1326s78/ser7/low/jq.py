import os, sys, csv
os.environ["LADDER_THREADS"] = "1"
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/solver/inner_conv"); sys.path.insert(0, "/home/nathan/Source/choptuik-1326s78/hp")
import ladder_nodes as N, ladder_series as S
S.EXE = "/home/nathan/Source/out-1326s78/bin/FAST"
C = "/home/nathan/Source/out-1326s78/ser/m7c"
for D in ["186.746", "300", "682.33", "2668.2"]:
    b = f"{C}/s7_D{D}_M41_J210.npz"; lo = N.solve(f"{C}/guess_D{D}.npz", f"{C}/s7_D{D}_M33_J210.npz", D, 33, 210)
    jn = N.solve(b, f"{C}/s7_D{D}_M41_J240.npz", D, 41, 240, 1e-4)
    row = [r for r in csv.reader(open(f"{C}/rows.csv")) if r[1] == D][-1]; d0 = float(row[2])
    ms, js = abs(d0 - lo[0]), abs(jn[0] - d0); row[7] = f"{max(ms, js):.1e}"; row[8] = f"{js:.1e}"
    open(f"{C}/rowsq.csv", "a").write(",".join(row) + "\n"); print("JQ", D, f"M step {ms:.1e} J step {js:.1e}", flush=True)
