"""Jacobian consistency at complex eta: solve J x = (F(z + e d) - F(z - e d)) / 2e with the dd staircase factor at z and
compare x with d. The factor at eta 0 applied to the FD of eta 1/32 is the control (must be off)."""
import sys, time
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import s9_check as sc
from complexd import dd_add
s, zh, zl, M = sc.stored(sys.argv[1], 4)
eta = float(sys.argv[2])
ch, cl = cd.lift(s, zh, zl)
_, tail = cd.blocks(s, M)
rng = np.random.default_rng(7)
d = rng.standard_normal(len(ch))
d *= np.abs(ch).max() / np.abs(d).max()

def fd(e, eps):
    ph, pl = dd_add(ch, cl, eps * d, np.zeros_like(d))
    mh, ml = dd_add(ch, cl, -eps * d, np.zeros_like(d))
    fph, fpl = s.residual_c(ph, pl, e, 0.0)[:2]
    fmh, fml = s.residual_c(mh, ml, e, 0.0)[:2]
    h, l = dd_add(np.asarray(fph), np.asarray(fpl), -np.asarray(fmh), -np.asarray(fml))
    return h / (2 * eps), l / (2 * eps)

def solve_err(tag, e_fd, eps):
    h, l = fd(e_fd, eps)
    xh, xl = s.lu_solve(h, l)
    x = np.asarray(xh) + np.asarray(xl)
    r = np.abs(x - d)
    print(f"{tag}: max|x-d|/max|d| {r.max() / np.abs(d).max():.3e}; tail (Re, Im Delta) err {r[tail]:.2e} {r[tail + 1]:.2e} vs d {d[tail]:.2e} {d[tail + 1]:.2e}; "
          f"worst index {int(r.argmax())}", flush=True)
    return r

t = time.time()
cd.factor_dd(s, ch, cl, (0.0, 0.0))
print(f"factor at eta 0: {time.time() - t:.0f} s", flush=True)
for k in (45, 40, 35):
    solve_err(f"eta 0: LU(0) on FD(0), eps 2^-{k} [consistency at eta 0]", 0.0, 2.0 ** -k)
solve_err(f"control: LU(0) on FD({eta}), eps 2^-45 [must be off]", eta, 2.0 ** -45)
t = time.time()
cd.factor_dd(s, ch, cl, (eta, 0.0))
print(f"factor at eta {eta}: {time.time() - t:.0f} s", flush=True)
for k in (45, 40, 35):
    r = solve_err(f"eta {eta}: LU(eta) on FD(eta), eps 2^-{k} [target]", eta, 2.0 ** -k)
np.save("diag_jac_r.npy", r)
