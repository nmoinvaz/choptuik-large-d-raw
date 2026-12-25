"""the stored D 46 state's residual in jump's solver: the horizon block's p, m, c rows by harmonic, for several kfreeze"""
import os, sys
os.environ.update(HP_EXACT_RECIP="1", HP_EXACT_DMAT="1", HP_HORIZON_RELAXED="1")
sys.path.insert(0, "/Users/nathan/Source/choptuik-1328s4/hp")
import mpmath as mp, numpy as np
from octo_corrector import load_o
from form_s import make_solver, make_solver_s, s_to_a
from octo_corrector import o8
mp.mp.dps = 60
z8, m = load_o("known/D46.npz")
M, nodes = m["M"], m["nodes"]
K = len(nodes)
D = mp.mpf(m["D_str"])
zS = z8[0]
zA = s_to_a(zS, float(D), M, K, nodes)
for kf in (13, 23, None):
    kw = dict(kt=36, kc=260, ks=500, threads=4, kfreeze=kf)
    segs = m.get("segs") or make_solver(D, M, nodes=nodes, **kw).plan(np.ascontiguousarray(zA), np.zeros(len(zA)), 1e-40, 0.05)
    segs = [list(map(float, g)) for g in segs]
    s = make_solver_s(D, M, nodes, segs=segs, mob=8.0, **kw)
    F = np.asarray(s.residual_s(list(o8(z8)))[0])
    last = F[3 * M * K:]
    print(f"kfreeze {kf}: len F {len(F)}, len z {len(zS)}, last block {len(last)}, max |F| inner {np.abs(F[:3*M*K]).max():.1e}")
    th = np.pi * np.arange(M) / M
    for name, v in (("p", last[:M]), ("m", last[M:2*M]), ("c", last[2*M:3*M])):
        h = {k: abs(2 / M * np.sum(v * np.exp(-1j * k * th))) for k in range(0, M)}
        big = {k: f"{x:.1e}" for k, x in h.items() if x > 1e-25}
        print("  ", name, f"max {np.abs(v).max():.1e}", big)
    print("   rest", np.abs(last[3*M:]).max() if len(last) > 3*M else None)
