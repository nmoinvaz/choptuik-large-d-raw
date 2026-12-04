"""mags.py TREE BOX.json: the terms |d_j| R^j near the optimal truncation of the centre run at p^ (start_cover_M2's p^)."""
import json
import os
import sys

tree, boxf = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(tree, "solver", "proof"))
os.chdir(os.path.join(tree, "solver", "proof"))
import start_cover_M2 as SC  # noqa: E402
from flint import acb, arb, ctx  # noqa: E402

FPM = SC.FPM
bx = json.load(open(boxf))
cd = SC.cert_data(bx)
p = cd["p"]
M, r0 = cd["M"], cd["r0"]
ctx.prec = 320
x = [acb(v.mid()) for v in p]
w = FPM.W0() * acb(x[1])
Fh = FPM.fh_from(x, M)
J = int(1 / (2 * (float(r0) * float(r0)))) + 30
sa = FPM.SeriesArb(Fh, w, M=M, prec=320)
d, s, g = sa.series(J)
R = arb(r0) ** 2
mags = [max(abs(d[j][mu]) for mu in sa.odd) * R ** j for j in range(J)]
N = min(range(1, J), key=lambda j: float(mags[j].mid()))
print("N", N, "from SC", cd["N"], "p^[A] - 2.7264758856311463335934955:", (p[0] - arb("2.7264758856311463335934955")).mid().str(6))
for j in range(N - 3, N + 4):
    print(f"  mags[{j}] = {mags[j].mid().str(12, radius=False)}  ratio to mags[{N}] - 1 = {((mags[j]/mags[N]) - 1).mid().str(4, radius=False)}")
