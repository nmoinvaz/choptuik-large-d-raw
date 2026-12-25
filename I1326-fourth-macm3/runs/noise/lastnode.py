"""lastnode.py IN.npz QUOT M XLAST OUT.npz : the state on M points with its last node moved to XLAST, that node's fields set from the
horizon series (the m and c rows of the horizon block are then 0; the p rows keep the tie's rounding). --top=N and --kf=N are the solve's (33, 13); with --kf at --top, p1 is left as it is. --mutate=off skips that setting, and the check below must fail."""
import json, sys
sys.path[:0] = ["/Users/nathan/Source/choptuik-1328s4/hp", "/Users/nathan/Source/choptuik-1328s4/solver/proof"]
import mpmath as mp
import numpy as np
from multidouble import qd_axpy
from form_s import resample_s
from ladder_reduce import move, with_tail
from ladder_solve import C, setup
from octo_corrector import load_o, save_o

mp.mp.dps = 60
src, qf, M, xl, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
z8, meta = load_o(src)
if M != int(meta["M"]):
    z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M)
meta = {k: v for k, v in meta.items() if k != "segs"}
K = len(meta["nodes"])
meta.update(kc=330, nodes=list(meta["nodes"][:-1]) + [xl], source="lastnode.py from " + src)
z = [C(np.array(q)) for q in z8[:4]]
quot = json.load(open(qf))["quotients"]
opt = dict(a[2:].split("=", 1) for a in sys.argv[6:])
top, kf = int(opt.get("top", 33)), int(opt.get("kf", 13))
q = {}
if kf < top:
    z, q = with_tail(z, M, 5, top, None, quot)        # p1 on its tie: the p rows also hold p1's high harmonics
L = len(z[0])
r0 = 3 * M * K
last = np.s_[2 * M + 3 * M * (K - 1):L - 1 - M]
o = np.zeros(L)
c = setup(meta, meta["D_str"], kf, 500, 5, z[0])
if q:
    c.tie_tail({n: v for n, v in q.items() if n > kf})
if "--mutate=off" not in sys.argv:
    block = [np.asarray(x)[r0:r0 + 3 * M] for x in c.F(z)]
    d = [np.zeros(L) for _ in range(4)]
    for p, v in zip(d, block):
        p[last] = v
    z = [C(np.asarray(x)) for x in qd_axpy(1.0, *[C(p) for p in d], *z)]
left = np.abs(np.asarray(c.F(z)[0])[r0:r0 + 3 * M]).reshape(3, M).max(axis=1)
print(f"D {meta['D_str']}, M {M}, last node {xl}: horizon rows left, p {left[0]:.1e} (with p1's tie), m {left[1]:.1e}, c {left[2]:.1e}; Delta {z[0][-1]:.13f}")
if not (left[0] <= 1e-12 and left[1:].max() <= 1e-30):
    raise SystemExit("FAIL: the last node is not on the horizon series")
save_o(out, list(z) + [o] * 4, meta)
