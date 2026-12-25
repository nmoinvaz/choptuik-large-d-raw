import sys, numpy as np
from conv_v import ConvV
for p in sys.argv[1:]:
    z = np.load(p); s = ConvV(int(z["M"]), int(z["J"]), float(z["a"]), float(z["e"])); x = z["x"]; Y = s.unpack(x)[0][0, s.o[s.p]]
    print(p.split('/')[-1], "Delta %.8f" % (2*np.pi/x[s.n]), "Y1 %.5f" % abs(Y[0]), "|Yk/Yk-2|", " ".join("%.4f" % abs(Y[i]/Y[i-1]) for i in range(1, len(Y))), "Y3/Y1 %.4f%+.4fi" % ((Y[1]/Y[0]).real, (Y[1]/Y[0]).imag))
