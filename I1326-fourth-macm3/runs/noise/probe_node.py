"""lastnode.py IN.npz QUOT M XLAST OUT.npz : the state on M points with its last node moved to XLAST, that node's fields set from the
horizon series (the horizon block's residual is then 0). --mutate=off skips that setting, and the check below must fail."""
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
_, q = with_tail(z, M, 5, 33, None, quot)
L = len(z[0])
r0 = 3 * M * K
last = np.s_[2 * M + 3 * M * (K - 1):L - 1 - M]
o = np.zeros(L)
c = setup(meta, meta["D_str"], 13, 500, 5, z[0])
c.tie_tail({n: v for n, v in q.items() if n > 13})
f = c.F(z)
block = [np.asarray(x)[r0:r0 + 3 * M] for x in f]
print("parts", len(f), "block before", np.abs(block[0]).max(), "by field", [f"{np.abs(block[0][i * M:(i + 1) * M]).max():.1e}" for i in range(3)])
for sign in (1.0, -1.0):
    d = [np.zeros(L) for _ in range(4)]
    for p, v in zip(d, block):
        p[last] = sign * v
    zn = [C(np.asarray(x)) for x in qd_axpy(1.0, *[C(p) for p in d], *z)]
    b = np.asarray(c.F(zn)[0])[r0:r0 + 3 * M]
    print(sign, [f"{np.abs(b[i * M:(i + 1) * M]).max():.1e}" for i in range(3)])
