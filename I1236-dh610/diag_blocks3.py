"""Where the dd Jacobian's error is, against the octo-double Jacobian of the real solver at the same state (M 32, D 4):
the real quadrant Jrr (bit-equal to the real solver's dd J) and the imaginary quadrant Jii, rows by the same groups."""
import sys, time
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
M = 32
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(M, cc.OUT)
zh, zl = np.array(zh), np.array(zl)
t0 = time.time()
Jo = s.jacobian_o([zh, zl] + [np.zeros_like(zh)] * 6)
Jo = [np.asarray(p) for p in Jo]
print(f"jacobian_o: {len(Jo)} parts, shape {Jo[0].shape}, {time.time() - t0:.0f} s", flush=True)
ch, cl = cd.lift(s, zh, zl)
Jh, Jl = s.jacobian_c(ch, cl, 0.0, 0.0)
Jh, Jl = np.asarray(Jh), np.asarray(Jl)
rows, cols = cd.order(s, M)
Jh, Jl = Jh[np.ix_(rows, cols)], Jl[np.ix_(rows, cols)]
n = Jh.shape[0] // 2
def err(a_h, a_l):
    return (a_h - Jo[0]) + (a_l - sum(Jo[1:]))
er, ei = err(Jh[:n, :n], Jl[:n, :n]), err(Jh[n:, n:], Jl[n:, n:])
bl, tail = cd.blocks(s, M)
sizes = [(b - a) // 2 for a, b in bl]
cb = np.cumsum([0] + sizes)
rb = [(i * 4 * M, (i + 1) * 4 * M) for i in range((n - 1) // (4 * M))] + [(n - 1, n)]
print(f"max |J_dd - J_octo|: Jrr {np.abs(er).max():.2e}, Jii {np.abs(ei).max():.2e}; max |J| {np.abs(Jo[0]).max():.2e}")
for name, e in (("Jrr", er), ("Jii", ei)):
    print(name, "max error per (row group, column block), x1e-30")
    for i, (r0, r1) in enumerate(rb):
        line = [np.abs(e[r0:r1, cb[j]:cb[j + 1]]).max() * 1e30 if cb[j + 1] > cb[j] else 0 for j in range(len(sizes))]
        print(i, " ".join(f"{x:7.1f}" for x in line))
