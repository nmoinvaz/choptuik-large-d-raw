import sys; sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import numpy as np, scipy.linalg as sl
import fluid_css_modes as fm
bg, sol, r = fm.build('/home/sprite/outac78/ec/ec_k13_za05_d20.json')
for N in (30, 40):
  for mapping in ('lin', 'quad'):
    M0, M1, xn, info = fm.assemble(bg, N, None, mapping)
    sc = np.maximum(np.abs(M0).max(axis=1), np.abs(M1).max(axis=1)); sc[sc == 0] = 1
    M0, M1 = M0 / sc[:, None], M1 / sc[:, None]
    for sig in (1.0, 2.8105525488):
        s = sl.svdvals(M0 - sig * M1)
        print(N, mapping, 'sigma', sig, 'smallest singular values', s[-3:], 'cond M1 rank', np.linalg.matrix_rank(M1))
