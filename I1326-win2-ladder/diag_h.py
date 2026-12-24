import sys, json
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from octo_corrector import load_o
th = np.pi*np.arange(32)/32
def h(p):
    z, m = load_o(p); z = sum(np.asarray(q) for q in z[::-1])
    return {n: 2/32*complex(z[:32]@np.cos(n*th), z[:32]@np.sin(n*th)) for n in range(1, 32, 2)}, z[-1], m
for p in sys.argv[1:]:
    c, D, m = h(p)
    print("%-40s Delta %.9f kc %s ks %s kf %s nodes %d" % (p[-40:], D, m["kc"], m["ks"], m.get("kfreeze"), len(m["nodes"])))
    print("  r_n = h_n/h_{n-2}:", " ".join("%d:%.4f%+.4fj" % (n, (c[n]/c[n-2]).real, (c[n]/c[n-2]).imag) for n in (3,5,7,9,11,13,15,17,19,23)))
    print("  |h_n|/|h_1|:", " ".join("%d:%.2e" % (n, abs(c[n]/c[1])) for n in (13,15,17,19,23,29,31)))
