"""#1129 scratch: the factored Jacobian's near-null directions at a factored state (factored_solve's npz): the right
one from the Newton step, the left one from J^-T e_Delta, by block and theta harmonic"""
import sys
import numpy as np
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s
from octo_corrector import load_o, o8
z8, mt = load_o(sys.argv[1])
M = int(mt["M"])
with mp.workdps(60):
    D = mp.mpf(mt["D_str"])
s = form_s.make_solver_s(D, M, mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]), ks=int(mt["ks"]), threads=2,
                         kfreeze=mt["kfreeze"], segs=None, mob=float(mt["hmob"]))
s.set_two_pi(int(mt["two_pi"]))
s.set_freeze_m(int(mt["freeze_m"]))
z = o8(z8)
L = len(z[0])
d, _, pmin, pmax = s.newton_s([np.ascontiguousarray(p) for p in z], 0)
d0 = np.asarray(d[0])
eD = np.zeros(L); eD[-1] = 1.0
g = np.asarray(s.olu_solve([eD] + [np.zeros(L)] * 7, True)[0])
print(f"pivots {pmin:.3e} .. {pmax:.3e}; |d| {np.abs(d0).max():.3e}, d_Delta {d0[-1]:.3e}; |g| {np.abs(g).sum():.3e}")
th = np.arange(M) * np.pi / M
def harm(x):
    return np.array([abs(np.sum(x * np.exp(-1j * k * th)) / M) for k in range(M)])
cols = [("p1", 0), ("c0", M), ("node p", 2 * M), ("node m", 3 * M), ("node c", 4 * M), ("m_h", 5 * M)]
rows = [("centre p", 0), ("centre m", M), ("centre c", 2 * M), ("horizon p", 3 * M), ("horizon m", 4 * M),
        ("horizon c", 5 * M)]
for name, v, blocks in (("right (step d)", d0 / np.abs(d0).max(), cols), ("left (J^-T e_Delta)", g / np.abs(g).max(), rows)):
    print(name)
    for b, o in blocks:
        h = harm(v[o:o + M])
        top = np.argsort(-h)[:4]
        print(f"  {b:10s} max {np.abs(v[o:o + M]).max():.2e}; harmonics " + ", ".join(f"{k}: {h[k]:.1e}" for k in top))
    print(f"  last entry (Delta or phase row) {v[-1]:.2e}")
