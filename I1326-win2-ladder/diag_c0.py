import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from form_s import scale_s
from octo_corrector import load_o
from ladder_start import weights
M, th = 32, np.pi*np.arange(32)/32
ys = {}
for k in range(1, 7):
    z, m = load_o(f"in/d46/{k}_D46.npz")
    z = sum(np.asarray(q) for q in z[::-1]); K = len(m["nodes"])
    y = scale_s(z, float(m["D"]), M, K)
    at = M*2 + 3*M*m["nodes"].index(0.3)
    ys[k] = (y[M:2*M], y[at+2*M:at+3*M], y[:M])
h = lambda v, n: 2/M*complex(v@np.cos(n*th), v@np.sin(n*th))
for k, (c0, c3, p1) in ys.items():
    print(k, "c0: mean %.4f |h2| %.4f |h4| %.4f |h8| %.4f" % (c0.mean(), abs(h(c0,2)), abs(h(c0,4)), abs(h(c0,8))),
          "c@0.3: mean %.4f |h2| %.4f |h4| %.4f" % (c3.mean(), abs(h(c3,2)), abs(h(c3,4))))
for use in ([1,2,3,4,5], [3,4,5], [4,5]):
    w = weights([1/(k+1) for k in use], 1/7)
    for i, nm in ((0, "c0"), (1, "c@0.3")):
        g = sum(a*ys[k][i] for a, k in zip(w, use))
        print("predict 6 from", use, nm, "max|diff| %.2e" % np.abs(g - ys[6][i]).max())
