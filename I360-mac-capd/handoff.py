"""How each start set of the M = 7 covering is handed to CAPD, and the box around the stored set's error part.
1. For each stored set J (ray.json "sets"): the longest and shortest half-length of Q q in its frame, the largest radius of the box around
   Q q, and the largest ratio, over the components, of that box's radius to the parameter spread |V| dx.
2. For each pair (log of a run that saved a set, log of a run started from it): whether every interval printed at the start equals the one
   printed at the stop where the set was saved."""
import os, sys
from fractions import Fraction
O = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.expanduser("~/Source/choptuik-sa-i360/solver/proof/capd_flow"))
import flow_io as F
S = F.S
def mag(a): return max(abs(a[0]), abs(a[1]))
def sets(fn, only=None):
    d = F.load(fn); M = d["M"]; nc = F.ncomp(M)
    print(f"M = {M}: {len(d['sets'])} stored sets, {len(d['rho'])} rows")
    print("set   |u|     longest q  shortest q>0  box radius  largest box / parameter spread")
    worst = (0, None)
    for J in sorted(d["sets"], key=int):
        st = d["sets"][J]; n, m = len(st["c"]), len(st["dx"])
        q = [mag(S.arb_str(v)) for v in st["q"]]; dx = [mag(S.arb_str(v[0])) for v in st["dx"]]
        Q, QV = ([[mag(S.arb_str(v)) for v in r] for r in st[k]] for k in ("Q", "QV")); qV = [[mag(S.arb_str(v)) for v in r] for r in st["qV"]]
        box = [sum(a * b for a, b in zip(r, q)) for r in Q]
        big, rat = 0.0, (0.0, None)
        for k in range(nc + 1):
            for p in range(2 if k < nc else 1):
                i = k + p * n
                f = float(F.unit(M, k)) if k < nc else 1.0
                spread = sum((mag(S.arb_str(st["cV"][k][j][p])) + sum(QV[i][l] * qV[l][j] for l in range(2 * n))) * dx[j] for j in range(m))
                big = max(big, float(box[i]) * f)
                if spread: rat = max(rat, (float(box[i] / spread), i))
        pos = [float(v) for v in q if v > 0]
        print(f"{J:>3} {float(d['rho'][int(J)]):8.2f}  {max(pos or [0]):.2e}   {min(pos or [0]):.2e}     {big:.2e}    {rat[0]:.2e}", flush=True)
        worst = max(worst, (rat[0], J))
    print(f"worst: {worst[0]:.2e} at set {worst[1]}")
def same(a, tag, b):
    A, B = F.read_log(a)[0][tag], F.read_log(b)[0]["start"]
    print(f"{os.path.relpath(a, O)} {tag} -> {os.path.relpath(b, O)}: {sum(A[i] == B[i] for i in A)} of {len(A)} intervals equal, "
          f"largest change of a radius {max(float(abs(S.rad(B[i]) / S.rad(A[i]) - 1)) if S.rad(A[i]) else 0 for i in A):.1e}")
sets(f"{O}/raw_in/ray.json"); sets(f"{O}/m5_in/ray.json")
same(f"{O}/drive/m5/logs/ray.log", "ray16", f"{O}/drive/m5/logs/row_16.log"); same(f"{O}/drive/m5/logs/ray.log", "ray17", f"{O}/drive/m5/logs/row_17.log")
same(f"{O}/m7_scout/part1.log", "arc4", f"{O}/m7_scout/part2.log")
