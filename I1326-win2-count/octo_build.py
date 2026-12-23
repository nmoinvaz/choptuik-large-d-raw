import sys, time
import numpy as np
sys.path.insert(0, '.'); sys.path.insert(0, 'modecount_cx/build')
from modecount_common import setup
st = setup(sys.argv[1], threads=1, kf=13, log=print, fmax=1e-20)
print('Delta', st.Delta, 'F', st.F, flush=True)
z8 = [st.zh, st.zl] + [np.zeros_like(st.zh)] * 6
lr, li = float(sys.argv[2]), float(sys.argv[3])
t = time.time()
re, im = st.s.mode_matrix_o(z8, (lr, 0.0), (li, 0.0), 0)
print('octo build', round(time.time() - t, 1), 's', flush=True)
