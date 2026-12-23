"""Are the four quadrants of the doubled dd Jacobian at Im D = 0 what the real one is: Jrr = Jii bit for bit, Jri = Jir = 0?
Real unknowns and equations first. Control: one lo word of Jii moved by 1 ulp must show."""
import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
M = 32
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(M, cc.OUT)
zh, zl = np.array(zh), np.array(zl)
ch, cl = cd.lift(s, zh, zl)
Jh, Jl = s.jacobian_c(ch, cl, 0.0, 0.0)
Jh, Jl = np.asarray(Jh), np.asarray(Jl)
rows, cols = cd.order(s, M)
Jh, Jl = Jh[np.ix_(rows, cols)], Jl[np.ix_(rows, cols)]
n = Jh.shape[0] // 2
def q(a):
    return a[:n, :n], a[:n, n:], a[n:, :n], a[n:, n:]
(rrh, rih, irh, iih), (rrl, ril, irl, iil) = q(Jh), q(Jl)
def rep(name, a, b):
    d = (a != b)
    print(f"{name}: differing entries {int(d.sum())} of {a.size}, max |diff| {np.abs(a - b).max():.3e}, max |a| {np.abs(a).max():.3e}", flush=True)
rep("Jrr vs Jii hi", rrh, iih)
rep("Jrr vs Jii lo", rrl, iil)
print(f"Jri nonzero hi {int((rih != 0).sum())} lo {int((ril != 0).sum())}; Jir nonzero hi {int((irh != 0).sum())} lo {int((irl != 0).sum())}")
bad = iil.copy(); bad[3, 3] = np.nextafter(bad[3, 3], 1.0)
rep("control: Jii lo with one entry moved 1 ulp", rrl, bad)

from multidouble import DDLu, dd_add, dd_norm
b = np.sin(np.arange(n) + 1.0)
bl_ = np.zeros(n)
def solve(Ah, Al):
    return DDLu(np.ascontiguousarray(Ah), np.ascontiguousarray(Al)).solve(b, bl_)
def relx(x, y):
    dh, dl = dd_add(x[0], x[1], -np.asarray(y[0]), -np.asarray(y[1]))
    return float(dd_norm(dh, dl) / dd_norm(*y))
xr = solve(rrh, rrl)
xi = solve(iih, iil)
print(f"solve with Jii vs with Jrr, the same b: {relx(xi, xr):.3e}", flush=True)
print(f"control, Jrr twice: {relx(solve(rrh, rrl), xr):.3e}", flush=True)
rng = np.random.default_rng(1)
for rel in (1e-32, 1e-30):
    pl = rrl + rrh * rel * rng.standard_normal(rrh.shape) * (rrh != 0)
    print(f"control, Jrr with each entry moved by {rel:.0e} of itself: {relx(solve(rrh, pl), xr):.3e}", flush=True)
