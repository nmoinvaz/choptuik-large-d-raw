import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from octo_corrector import load_o
def node(p, i=0):
    z, m = load_o(p); z = sum(np.asarray(q) for q in z[::-1]); M = int(m["M"])
    return z[2*M + 3*M*i:2*M + 3*M*(i+1)], m["kc"], m["nodes"][i]
base = node(sys.argv[1])
for p in sys.argv[2:]:
    v = node(p)
    d = np.abs(v[0] - base[0]).reshape(3, -1).max(axis=1)
    print(f"node {v[2]} kc {v[1]} against kc {base[1]}: max |diff| p {d[0]:.1e}, m {d[1]:.1e}, c {d[2]:.1e}")
