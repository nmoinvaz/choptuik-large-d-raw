import sys, numpy as np, ladder_n as L
from conv_v import ConvV
for p, D in (("mut_s7_D74", 74), ("mut_one", 250)):
    M, J, a, w, Y, Z = L.read(f"{sys.argv[1]}/{p}.txt.part"); s = ConvV(M, J, a, 1 / (D - 2)); x = s.pack(L.turn(Y, np.pi / 2), L.turn(Z, np.pi / 2), w)
    print(f"mutant {p}: D {D} M {M} J {J}  Delta {2 * np.pi / w:.12f}  largest residual by conv_v.py {np.abs(s.res(x)).max():.1e}")
