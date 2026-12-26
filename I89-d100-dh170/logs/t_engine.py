import sys, time
sys.path.insert(0, "/home/nathan/Source/choptuik-89hb/solver/inner_conv")
import numpy as np
import far_weighted_whole as W
S = "/home/nathan/Source/out-89hb/raw0/I89-low-dh370/states/u_13_90_100.npz"
J, M2, Lm, N1 = 10, 15, 27, 24
t = time.time(); fl = W.fw.Fields(S, 0.04, 130, 40); print("fields", time.time() - t, fl.res, fl.D)
ff = W.FloatFields(fl, N1, fl.L); t = time.time(); mt = W.Mats(ff, J, M2, Lm, N1); print("mats", time.time() - t, mt.V.shape, mt.m_it, mt.rem)
L = fl.L
for (q, nu) in [(5, 3), (11, 7), (0, 1)]:
    K = fl.far.K(fl.far.unit(q, nu))
    i = [k for k in range(mt.nc - 1) if mt.cols[0][k] == q and mt.cols[1][k] == nu][0]
    col = mt.V[:, i].reshape(N1 + 1, len(mt.o))
    ref = K[:N1 + 1][:, L + mt.o]
    print(q, nu, "max |V|", np.abs(col).max(), "max diff", np.abs(col - ref).max())
# omega column by central difference
dw = 1e-4; b1 = W.fw.ls.Basis(fl.e, fl.w + dw, fl.N, L, r=0.04); b2 = W.fw.ls.Basis(fl.e, fl.w - dw, fl.N, L, r=0.04)
cw = (W.fw.ls.phi(b1, fl.Y)[0] - W.fw.ls.phi(b2, fl.Y)[0]) / (2 * dw)
col = mt.V[:, -1].reshape(N1 + 1, len(mt.o)); ref = cw[:N1 + 1][:, L + mt.o]
print("omega", np.abs(col).max(), np.abs(col - ref).max(), np.abs(col + ref).max())
