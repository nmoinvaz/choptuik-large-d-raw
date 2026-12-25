"""ks.py STATE.npz KS:XLAST... : the horizon block's dependence on m_h alone, by the horizon series' length ks and the last node's x. Prints, for
each, how far the block's value moves from the first choice's, and second differences in m_h along cos(n theta)."""
import sys, time
sys.path[:0] = ["/Users/nathan/Source/choptuik-1328s4/hp", "/Users/nathan/Source/choptuik-1328s4/solver/proof"]
import mpmath as mp
import numpy as np
from multidouble import qd_axpy
from ladder_reduce import move
from ladder_solve import C, setup
from octo_corrector import load_o

mp.mp.dps = 60
z8, meta = load_o(sys.argv[1])
meta = dict(meta, kc=330)
M, K = int(meta["M"]), len(meta["nodes"])
z = [C(np.array(q)) for q in z8[:4]]
th = np.pi * np.arange(M) / M
L = len(z[0])
base = {}
prev = {}
for ks, xl in [(int(a.split(":")[0]), float(a.split(":")[1])) for a in sys.argv[2:]]:
    t = time.time()
    c = setup(dict(meta, nodes=meta["nodes"][:-1] + [xl]), meta["D_str"], 13, ks, 5, z[0])
    f = c.F(z)
    r0 = 3 * M * K
    block = [np.asarray(x)[r0:] for x in f]
    moved = np.abs(np.asarray(qd_axpy(-1.0, *[C(x) for x in prev.get(xl, block)], *[C(x) for x in block])[0])).max()
    prev[xl] = block
    out = []
    for n in (8, 16, 32, 48, 62):
        u = np.zeros(L)
        u[L - 1 - M:L - 1] = np.cos(n * th)
        e, o = 2.0 ** -80, np.zeros(L)
        v = [C(np.asarray(x)) for x in qd_axpy(-2.0, *f, *c.F(move(z, e * u, o)))]
        v = np.asarray(qd_axpy(1.0, *c.F(move(z, -e * u, o)), *v)[0])[r0:]
        out.append(f"{n}: {np.abs(v).max() / e ** 2:.1e}")
    print(f"ks {ks}, last node {xl}: block moved {moved:.1e} from the shorter series; second derivative by harmonic of m_h "
          + ", ".join(out) + f"; {time.time() - t:.0f} s", flush=True)
