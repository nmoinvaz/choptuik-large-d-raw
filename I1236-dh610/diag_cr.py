"""cr's 6.7e-21: is it rounding between valid factorizations of one matrix, or a defect?
Re and Im seeds each solved with the interleaved factor and with the real-first factor; per order."""
import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
import numpy as np
import complexd as cd
import complexd_check as cc
M, eta, N = 32, 0.01, 5
cc.OUT = "/home/nathan/Source/out-1236"
s, zh, zl = cc.fixture(M, cc.OUT)
ch, cl, hist = cc.complex_state(s, M, zh, zl, eta)
n_im = (eta, 0.0)
s.factor_c(ch, cl, *n_im)
R = cd.coefficients_c(s, ch, cl, n_im, N, 0)
I = cd.coefficients_c(s, ch, cl, n_im, N, 1)
o = cd.factor_ordered(s, ch, cl, n_im, M)
Ro = cd.coefficients_c(s, ch, cl, n_im, N, 0, 0, o)
Io = cd.coefficients_c(s, ch, cl, n_im, N, 1, 0, o)
print("k  cr(inter)  cr(ordered)  Re inter-vs-ord  Im inter-vs-ord")
for k in range(1, N + 1):
    a = cc.rel(I[0][k], I[1][k], *cd.rotate(R[0][k], R[1][k], s, M, k))
    b = cc.rel(Io[0][k], Io[1][k], *cd.rotate(Ro[0][k], Ro[1][k], s, M, k))
    c = cc.rel(R[0][k], R[1][k], Ro[0][k], Ro[1][k])
    d = cc.rel(I[0][k], I[1][k], Io[0][k], Io[1][k])
    print(f"{k}  {a:.2e}  {b:.2e}  {c:.2e}  {d:.2e}", flush=True)
