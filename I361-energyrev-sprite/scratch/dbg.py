import sys, random, faulthandler
faulthandler.dump_traceback_later(40, exit=True)
sys.argv = ["x"]
sys.path.insert(0, "/home/sprite/wenergyrev/solver/inner_conv")
import mode_energy_review as M
from fractions import Fraction as Fr
n = 5
for k in (0, 1, 2):
    print("start", k, flush=True)
    N = 40; bg = M.background(n, N, random.Random(1)); Xr = Fr(8, 5)
    rnd = random.Random(3)
    F = [Fr(rnd.randint(-9, 9), 2) for _ in range(5)]; G = [Fr(rnd.randint(-9, 9), 3) for _ in range(5)]
    c = bg["c"]; cs = M.pder(c)
    A = M.level_S(F, k, n); B = M.level_V(G, k, n)
    ka, kb = ("S", "V") if k % 2 == 0 else ("V", "S")
    sgn = (-1) ** k
    def xdx(f, kind): return M.pscale(M.pmuls(M.pder(f)), 2) if kind == "S" else M.padd(f, M.pscale(M.pmuls(M.pder(f)), 2))
    def val(f, kind, X): return M.peval(f, X * X) * (X if kind == "V" else 1)
    for nm, f, kd in (("A", A, ka), ("B", B, kb)):
        tr = M.pscale(M.padd(xdx(f, kd), M.pscale(f, k + 1)), -1)
        lhs = M.inner(f, tr, kd, n, Xr); fX = val(f, kd, Xr)
        rhs = -(Xr ** (n + 1)) / 2 * fX * fX + (Fr(n + 1, 2) - (k + 1)) * M.norm2(f, kd, n, Xr)
        print(k, "transport", nm, float(lhs - rhs), flush=True)
    if k % 2 == 0: cpA = M.pscale(M.pmul(c, M.op_ds(B, n)), -1); cpB = M.pmul(c, M.op_d(A, n))
    else: cpA = M.pscale(M.pmul(c, M.op_d(B, n)), -1); cpB = M.pmul(c, M.op_ds(A, n))
    lhs = M.inner(A, cpA, ka, n, Xr) + M.inner(B, cpB, kb, n, Xr)
    cX = M.peval(c, Xr * Xr); aX = val(A, ka, Xr); bX = val(B, kb, Xr)
    integrand = M.pmul(M.pmul(cs, A), B)
    cxAB = 2 * sum(v * Xr ** (n + 3 + 2 * i) / (n + 3 + 2 * i) for i, v in enumerate(integrand) if v)
    b = sgn * Xr ** n * cX * aX * bX
    print(k, "pair", float(lhs), "pred -:", float(b - sgn * cxAB), "pred +:", float(b + sgn * cxAB), flush=True)
