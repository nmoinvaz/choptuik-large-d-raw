"""M 32 unit check of columns_c / factor_cols_c against factor_block_c (S13): same bits at equil 0, the same solution under
the scales, and a perturbed block that the solve must see (the control)."""
import sys
import numpy as np
sys.path.insert(0, ".")
import complexd as cd
import complexd_check as cc
from multidouble import dd_norm
ETA = 1e-4
s, zh, zl = cc.fixture(32, ".")
ch, cl = cd.lift(s, zh, zl)
nrm = lambda a, b: float(dd_norm(a, b))
Hs, Ls = s.residual_jet_c([ch], [cl], 2, ETA, 0.0, 0, 0)
bh, bl = -np.asarray(Hs[1]), -np.asarray(Ls[1])
lane = dict(tangents=4, dd_base=True)
f0 = s.factor_block_c(ch, cl, ETA, 0.0, **lane)
x0 = s.lu_solve(bh, bl)
blocks = s.columns_c(ch, cl, ETA, 0.0, **lane)
print("blocks", len(blocks), [b.size for b in blocks][:3])
f1 = s.factor_cols_c(blocks, ETA, 0.0, equil=0)
x1 = s.lu_solve(bh, bl)
same = (f0[3], f0[4]) == (f1[3], f1[4]) and np.array_equal(x0[0], x1[0]) and np.array_equal(x0[1], x1[1])
print("equil 0 vs factor_block_c: pivots", f0[3:], f1[3:5], "solve bit-identical:", same)
f2 = s.factor_cols_c(blocks, ETA, 0.0, equil=8)
x2 = s.lu_solve(bh, bl)
d = nrm(*(np.asarray(a) - np.asarray(b) for a, b in ((x0[0], x2[0]), (x0[1], x2[1])))) / nrm(*x0)
print("equil 8: pivots", f2[3:5], "ratio", f2[4] / f2[3], "(plain ratio", f0[4] / f0[3], "); exponents", f2[5:], "|x_eq - x|/|x|", f"{d:.2e}")
bad = [b.copy() for b in blocks]
mid = bad[len(bad) // 2]
mid[int(np.argmax(np.abs(mid)))] *= 1 + 1e-6  # the largest entry: a zero would be blind
s.factor_cols_c(bad, ETA, 0.0, equil=0)
x3 = s.lu_solve(bh, bl)
dc = nrm(*(np.asarray(a) - np.asarray(b) for a, b in ((x0[0], x3[0]), (x0[1], x3[1])))) / nrm(*x0)
print(f"control (one entry x (1 + 1e-6)): |x - x_bad|/|x| {dc:.2e}")
ok = same and d < 1e-9 and dc > 1e-9
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
