import sys, json, re, inspect
sys.path.insert(0, "/home/sprite/w361z2/solver/inner_conv")
import numpy as np, nk_pilot as P
from fractions import Fraction
src = inspect.getsource(P.Inner.K).replace("max(L1, L0) + 24", "max(L1, L0) + MARGIN")
import textwrap
ns = {"np": np, "P": P, "conv2": P.conv2}
exec(textwrap.dedent(src).replace("def K(s,", "def Kn(s, MARGIN,").replace("Kn(s, MARGIN, Y", "Kn(s, MARGIN, Y"), ns)
o = json.load(open(sys.argv[1])); J, M = int(sys.argv[2]), int(sys.argv[3]); rf = float(Fraction(sys.argv[4])); w = float(o["omega"]); g = rf / float(Fraction(o["rho"]))
Jc, Mc = 100, 45
yfull = np.zeros((Jc + 1, 2 * Mc + 1), complex)
for j, m, a, b in o["Y"]: yfull[j, m + Mc] = (a + 1j * b) * g ** j
s = P.Inner(J, M, rf, Jc + 40, Mc + 60); f, fl = s.F(yfull, w, True)
n = (J + 1) * (M + 1)
def build(mg, Y):
    K = ns["Kn"](s, mg, Y, w, fl, J, M, J, M); return np.eye(n) - K
Ys = {"block": yfull[:J + 1, Mc - M:Mc + M + 1], "full": yfull}
ref = build(100, Ys["full"])
for name, Y in Ys.items():
    for mg in (24, 60):
        d = np.abs(build(mg, Y) - ref).max(); print(name, mg, "max diff vs full/margin100:", d, flush=True)
