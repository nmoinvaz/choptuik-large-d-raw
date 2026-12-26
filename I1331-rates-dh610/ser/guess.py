# usage: guess.py OUT.txt D SRC.txt:Dsrc ...   Lagrange guess in x = 1/(D - 2) of the series states
import sys
import numpy as np
sys.path.insert(0, "/home/nathan/Source/choptuik-1331rates/solver/inner_conv")
import ladder_n as L
out, D = sys.argv[1], float(sys.argv[2])
src = [(a.split(":")[0], float(a.split(":")[1])) for a in sys.argv[3:]]
xs = [1 / (d - 2) for _, d in src]
x0 = 1 / (D - 2)
w = []
for i, xi in enumerate(xs):
    c = 1.0
    for j, xj in enumerate(xs):
        if j != i:
            c *= (x0 - xj) / (xi - xj)
    w.append(c)
print("weights", w)
S = [L.read(p) for p, _ in src]
M, J, a = S[0][:3]
om = sum(c * s[3] for c, s in zip(w, S))
Y = sum(c * s[4] for c, s in zip(w, S))
Z = sum(c * s[5] for c, s in zip(w, S))
L.write(out, M, J, a, om, Y, Z)
print("omega", om, "Delta", 2 * np.pi / om)
