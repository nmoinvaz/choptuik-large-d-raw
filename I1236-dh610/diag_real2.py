import sys, time
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(32, cc.OUT)
zh, zl = np.asarray(zh), np.asarray(zl)
ch, cl = cd.lift(s, zh, zl)
def bits(a, b): return int(np.sum(np.asarray(a) != np.asarray(b)))
s.newton(zh, zl)
Hs, Ls = s.residual_jet([zh], [zl], 2, 0)
xr_h, xr_l = s.lu_solve(-np.asarray(Hs[1]), -np.asarray(Ls[1]))
s.factor_c(ch, cl, 0.0, 0.0)
HC, LC = s.residual_jet_c([ch], [cl], 2, 0.0, 0.0, 0, 0)
for k in (0, 1):
    lh, ll = cd.lift(s, Hs[k], Ls[k])
    print(f"jet order {k}: lift(real) vs complex: entries differing in hi {bits(lh, HC[k])}, lo {bits(ll, LC[k])}, rel {cc.rel(HC[k], LC[k], lh, ll):.2e}", flush=True)
rh, rl = cd.lift(s, -np.asarray(Hs[1]), -np.asarray(Ls[1]))
xc_h, xc_l = s.lu_solve(rh, rl)
lh, ll = cd.lift(s, xr_h, xr_l)
print(f"same rhs, real solve vs complex solve: differing hi {bits(lh, xc_h)} of {len(lh)}, rel {cc.rel(xc_h, xc_l, lh, ll):.2e}", flush=True)
xc2_h, xc2_l = s.lu_solve(*cd.lift(s, -np.asarray(Hs[1]), -np.asarray(Ls[1])))
print("complex solve repeat bit-equal:", bits(xc_h, xc2_h) == 0)
# residual of each solution against the other's operator: J x - b via jvp where available
print([n for n in dir(s) if 'jvp' in n or n.startswith('jacobian')], flush=True)
