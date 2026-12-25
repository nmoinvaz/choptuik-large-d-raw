"""full.py STATE.npz M QUOT : ladder_reduce's solve at kf 13 up to the stall, then, then 14 Newton steps with no cut,
printing |F| and the step's sizes. Saves the state after each in full_<M>.npz."""
import json, sys, time
sys.path[:0] = ["/Users/nathan/Source/choptuik-1328s4/hp", "/Users/nathan/Source/choptuik-1328s4/solver/proof"]
import mpmath as mp
import numpy as np
from multidouble import DDLu, qd_axpy
from form_s import resample_s
from ladder_reduce import Reduced, approach, move, with_tail
from ladder_solve import C, setup
from octo_corrector import load_o, save_o

path, M, qf = sys.argv[1], int(sys.argv[2]), sys.argv[3]
mp.mp.dps = 60
z8, meta = load_o(path)
if M != int(meta["M"]):
    z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M)
meta = dict(meta, kc=330)
z = [C(np.array(q)) for q in z8[:4]]
quot = json.load(open(qf))["quotients"]
z, q = with_tail(z, M, 5, 33, None, quot)
D = meta["D_str"]


def system(z):
    c = setup(meta, D, 13, 500, 5, z[0])
    c.tie_tail({n: v for n, v in q.items() if n > 13})
    return c


z, nF, ok = approach(system(z), z, None, 14, 1e-6, False)
c = system(z)
r = Reduced(c, z, None, 14)
L, K, o = c.L, c.K, np.zeros(c.L)
s = (np.zeros(14), np.zeros(14))


f = r.F(z, s)
h0 = 3 * M * K
for it in range(14):
    t = time.time()
    nF, nH = np.abs(np.asarray(f[0])).max(), np.abs(np.asarray(f[0]))[h0:h0 + 3 * M].max()
    lu = DDLu(*r.border(z))
    g = r.along(z)
    d = lu.solve(C(-np.append(np.asarray(f[0]), g)), C(-np.append(np.asarray(f[1]), 0 * g)))
    dh, dl = np.asarray(d[0]), np.asarray(d[1])
    print(f"it {it}: |F| {nF:.2e} (horizon {nH:.2e}), |g| {np.abs(g).max():.1e}, |w d| {np.abs(r.w * dh[:L]).max():.2e}, "
          f"d m_h {np.abs(dh[L - 1 - M:L - 1]).max():.1e}, d Delta {dh[L - 1]:.2e}, Delta {float(z[0][-1]):.13f}, {time.time() - t:.0f} s",
          flush=True)
    if nF <= 1e-30 and np.abs(r.w * dh[:L]).max() <= 1e-24:
        break
    zn = move(z, dh[:L], dl[:L])
    sn0 = s[0] + dh[L:]
    z, s = zn, (sn0, (s[0] - sn0) + dh[L:] + s[1] + dl[L:])
    save_o(f"full_{M}.npz", list(z) + [o] * 4, meta)
    f = r.F(z, s)
