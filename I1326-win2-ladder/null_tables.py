"""quot tables from a solved state, its own quotients from all parts: A (7 9 11 own, BASE above), B (7 to 23 own): BASE STATE A B"""
import json, sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp
from octo_corrector import load_o
mp.mp.dps = 80
z, m = load_o(sys.argv[2])
M = 32
p = [mp.fsum(mp.mpf(float(q[i])) for q in z) for i in range(M)]
c = {n: mp.fsum(v * mp.expjpi(mp.mpf(n * i) / M) for i, v in enumerate(p)) for n in range(1, 24, 2)}
r = {n: c[n] / c[n - 2] for n in range(3, 24, 2)}
own = {j: complex(r[j] / r[j - 2]) for j in range(7, 24, 2)}
for out, top in ((sys.argv[3], 11), (sys.argv[4], 23)):
    t = json.load(open(sys.argv[1]))
    for j in own:
        if j <= top:
            t["quotients"][str(j)] = [own[j].real, own[j].imag]
    json.dump(t, open(out, "w"))
base = json.load(open(sys.argv[1]))["quotients"]
print("own quotient over the base table's, minus 1: " + " ".join(f"q{j} {abs(own[j] / complex(*base[str(j)]) - 1):.1e}" for j in own))
