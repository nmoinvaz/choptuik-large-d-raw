import sys, numpy as np
sys.path.insert(0, '/home/nathan/Source/choptuik-1326rt3/solver/inner_conv')
from conv_v import ConvV
from ladder_n import read, turn
src, D0 = sys.argv[1], float(sys.argv[2])
M, J, a, w, Y, Z = read(src); Yt, Zt = turn(Y, np.pi/2), turn(Z, np.pi/2)
def r(D):
    s = ConvV(M, J, a, 1/(D-2)); return np.abs(s.res(s.pack(Yt, Zt, w))).max()
# the residual is linear in |e - e0| near the root: bracket by the two sides
d = 2e-5; rm, r0, rp = r(D0-d), r(D0), r(D0+d)
k = max(abs(rp-r0), abs(r0-rm))/d
D = D0
for it in range(6):
    a1, a2 = r(D-d), r(D+d)
    D = D + (a1-a2)/(a1+a2)*d if False else D + (a1-a2)/(2*k)
    d = d/4
print(src.split('/')[-1], 'D', repr(D), 'res', f'{r(D):.2e}', 'nominal', D0, 'Delta', 2*np.pi/w)
