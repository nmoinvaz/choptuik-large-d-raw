import sys, numpy as np
a = sys.argv[1:]; sys.argv = sys.argv[:1]
sys.path.insert(0,'/home/sprite/wmodeheat/solver/inner_conv')
import conv, conv_center as cc
src, out, J, rho = a[0], a[1], int(a[2]), float(a[3])
z = np.load(src); M, J0, A, x = int(z["M"]), int(z["J"]), float(z["a"]), z["x"]
K = (M + 1) // 2; n = 4 * K * (J0 + 1); assert len(x) == n + 1
Y = x[:n].reshape(2, J0 + 1, K, 2); Yc = Y[0, ..., 0] + 1j * Y[0, ..., 1]; w = x[n]
s = conv.Conv(M, J, rho); P = np.zeros((J + 1, K), complex)
for i in range(K):
    col = cc.to_u(list(Yc[:, i]), A, cc.mp.mpf(rho)/1, J)
    P[:, i] = [complex(c) for c in col]
x2 = s.pack(P, w); conv.save(out, s, x2); print(M, J, rho, 2*np.pi/w, s.report(x2)['radius'], np.linalg.norm(s.res(x2)))
