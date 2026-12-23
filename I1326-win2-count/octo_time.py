import sys, time, math
import numpy as np
sys.path.insert(0, '.'); sys.path.insert(0, 'modecount_cx/build')
from modecount_common import setup
st = setup(sys.argv[1], threads=1, kf=13, log=lambda m: None, fmax=float(sys.argv[5]))
z8 = [st.zh, st.zl] + [np.zeros_like(st.zh)] * 6
lr, li = float(sys.argv[2]), float(sys.argv[3])
t = time.time()
re, im = st.s.mode_matrix_o(z8, (lr, 0.0), (li, 0.0), 0)
print('octo build', round(time.time() - t, 1), 's', len(re), re[0].shape, flush=True)
from flint import acb, acb_mat, arb, ctx
prec = int(sys.argv[4])
ctx.prec = prec
t = time.time()
n = np.asarray(re[0]).shape[0]
# the matrix in balls: sum the parts of each entry exactly in arb
R = [np.asarray(p) for p in re]; I = [np.asarray(p) for p in im]
A = None
for k in range(8):
    nz = np.any(R[k] != 0) or np.any(I[k] != 0)
    print('part', k, 'nonzero', nz, flush=True)
    if not nz:
        continue
    Ak = acb_mat([[acb(float(R[k][i, j]), float(I[k][i, j])) for j in range(n)] for i in range(n)])
    A = Ak if A is None else A + Ak
print('convert', round(time.time() - t, 1), 's', flush=True)
t = time.time()
d = A.det()
lg = d.log()
print('det', round(time.time() - t, 1), 's', 'ln|det|', float(lg.real.mid()), 'arg', float(lg.imag.mid()), 'rad', float(lg.real.rad()), float(lg.imag.rad()))
# dd matrix for comparison
h, l, ih, il = [np.ascontiguousarray(x) for x in st.c.mode_matrix(st.zh, st.zl, lr, li)]
from modecount_qdet import ball_det
b = ball_det(h, l, ih, il, 320)
print('dd-matrix exact det: ln|det|', b[0], 'arg', b[1])
