"""margins.py NAME M H RUNSDIR_OR_TAG: per row, the double-precision errors the c1check tolerance must cover and the
displacements it must stay below. Prints excess values (the smallest inflation that puts a point in a set)."""
import json, os, sys
sys.path.insert(0, os.getcwd())
import lemma6b1_cover_M as L
from flint import arb_mat

name, M, h, where = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
if os.path.isdir(where):
    L.RUNSDIR = where
else:
    L.TAG = where
with open(os.path.join(L.runs_dir(M), "ray.json")) as fh:
    ray = json.load(fh)
L.FPM.ZEROS[M] = list(ray["x"])
rows = (1, 6, 9, 11)
pts, vals = L.c1_values(M, h, rows)
nd = L.UM.SysUM(M).nd
print(f"== {name}: M {M}, h {h}")
print("row   centre-in-clean  max(off,clean)  centre-in-nov   min(off,nov) [per parameter: min over +- of excess in nov set]")
for j in rows:
    lo = L.lohner_restore(M, ray["sets"][str(j)])
    Xc = lo.box()[:nd]
    n = lo.s.n
    Qq = lo.Q * arb_mat([[x] for x in lo.q])
    Xn = [lo.c[i] + L.acb(Qq[i, 0], Qq[n + i, 0]) for i in range(nd)]
    ec = {nm: L.c1_excess(Xc, vals[nm][j]) for nm, _ in pts}
    en = {nm: L.c1_excess(Xn, vals[nm][j]) for nm, _ in pts}
    off = [nm for nm, _ in pts if nm != "centre"]
    per = ", ".join(f"x{i} {min(en[f'x{i}+h'], en[f'x{i}-h']):.1e}" for i in range(M + 1))
    print(f"{j:3d}   {ec['centre']:.1e}         {max(ec[k] for k in off):.1e}        {en['centre']:.1e}       "
          f"{min(en[k] for k in off):.1e}   [{per}]")
