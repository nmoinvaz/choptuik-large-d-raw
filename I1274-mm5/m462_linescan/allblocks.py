# m462 post-hoc: reading of every block by the registered bands (max norm and 2-norm ratios at strides 1, 2, 4, centre 0)
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lscan, dscan
vd = os.path.expanduser("~/Source/i1274-scratch/m462_vectors")
V = {j: lscan.to_int(*lscan.load_pair(vd, dscan.vname("f", j))) for j in lscan.J}
A = lscan.analyse(V)
from collections import Counter
cnt = Counter((a["read21"], a["read42"]) for a in A.values())
print("blocks:", len(A), dict(cnt))
for n, a in sorted(A.items(), key=lambda kv: -kv[1]["max"][0]):
    if (a["read21"], a["read42"]) != ("smooth", "smooth") or n in lscan.FIXED:
        print(f"  {n:6s} max {a['max'][0]:.2e} {a['max'][1]:.2e} {a['max'][2]:.2e}  R21 {a['R21'][0]}, {a['R21'][1]} -> {a['read21']}; R42 {a['R42'][0]}, {a['R42'][1]} -> {a['read42']}")
sm = [(n, a) for n, a in A.items() if a["read21"] == a["read42"] == "smooth"]
print("smooth in both bands:", len(sm), "; largest d6 at stride 1 among them:", max(a["max"][0] for _, a in sm))
print("R21 range among them (max norm):", min(a["R21"][0] for _, a in sm), max(a["R21"][0] for _, a in sm), "; R42:", min(a["R42"][0] for _, a in sm), max(a["R42"][0] for _, a in sm))
print("at the floor (ratio not read):", [n for n, a in A.items() if "floor" in (a["read21"], a["read42"])])
