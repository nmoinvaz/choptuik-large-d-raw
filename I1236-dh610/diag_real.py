"""t5's control for cr and the Newton floor: the same two measurements on main's real solver at the M 32 state.
1. Newton floor: s.newton (real, dd LU) from the converged state moved by 1e-6 relative; the last |dz|/|z|.
2. cr's analogue on the real solver: its series (real_coefficients) against the series of another valid dd LU of the
   same matrix (the doubled system at Im D = 0, interleaved layout, Re direction), per order k = 1..5; and cr itself
   at Im D = 0 for both layouts. Control: the series at a state moved by 1e-12 relative must differ by far more."""
import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
from multidouble import dd_add, dd_norm
import complexd as cd
import complexd_check as cc
M, N = 32, 5
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(M, cc.OUT)
zh, zl = np.array(zh), np.array(zl)

def floor_run(name, step, z0h, z0l):
    h, l = z0h.copy(), z0l.copy()
    out = []
    for i in range(7):
        dh, dl, fh, fl = step(h, l)
        r = float(dd_norm(dh, dl) / dd_norm(h, l))
        out.append((float(dd_norm(fh, fl)), r))
        h, l = dd_add(h, l, dh, dl)
    print(f"{name}: |F| {['%.1e' % a for a, _ in out]}\n  |dz|/|z| {['%.2e' % b for _, b in out]}", flush=True)
    return out

u = np.sin(np.arange(len(zh)) + 1.0)
z1h = zh * (1 + 1e-6 * u)
r = floor_run("real solver Newton", lambda h, l: s.newton(h, l)[:4], z1h, np.zeros_like(z1h))
ch, cl = cd.lift(s, z1h, np.zeros_like(z1h))
c = floor_run("doubled system at Im D 0 (interleaved)", lambda h, l: s.newton_c(h, l, 0.0, 0.0, 0), ch, cl)

Rh, Rl = cc.real_coefficients(s, zh, zl, N)
ch, cl = cd.lift(s, zh, zl)
s.factor_c(ch, cl, 0.0, 0.0)
A = cd.coefficients_c(s, ch, cl, (0.0, 0.0), N, 0)
Ai = cd.coefficients_c(s, ch, cl, (0.0, 0.0), N, 1)
o = cd.factor_ordered(s, ch, cl, (0.0, 0.0), M)
B = cd.coefficients_c(s, ch, cl, (0.0, 0.0), N, 0, 0, o)
Bi = cd.coefficients_c(s, ch, cl, (0.0, 0.0), N, 1, 0, o)
z2h = zh * (1 + 1e-12 * u)
Ph, Pl = cc.real_coefficients(s, z2h, np.zeros_like(z2h), N)
print("k  real vs interleaved-LU  real vs real-first  cr interleaved  cr real-first  control (state moved 1e-12)")
for k in range(1, N + 1):
    lh, ll = cd.lift(s, Rh[k], Rl[k])
    a = cc.rel(A[0][k], A[1][k], lh, ll)
    b = cc.rel(B[0][k], B[1][k], lh, ll)
    ci = cc.rel(Ai[0][k], Ai[1][k], *cd.rotate(A[0][k], A[1][k], s, M, k))
    cb = cc.rel(Bi[0][k], Bi[1][k], *cd.rotate(B[0][k], B[1][k], s, M, k))
    ctl = cc.rel(Ph[k], Pl[k], Rh[k], Rl[k])
    print(f"{k}  {a:.2e}  {b:.2e}  {ci:.2e}  {cb:.2e}  {ctl:.2e}", flush=True)
