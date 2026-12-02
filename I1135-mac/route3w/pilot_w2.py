"""Pilot for #1135 item 10 (hW): exact rational bounds with X = (omega/2)^2 >= X_lo, omega = 2 pi / 1.64389375."""
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 40
X = (mp.pi / mp.mpf("1.64389375")) ** 2
print("X =", mp.nstr(X, 20))
lo6 = (Fr(3141592, 10 ** 6) / Fr(164389375, 10 ** 8)) ** 2
print("X from pi > 3.141592:", mp.nstr(mp.mpf(lo6.numerator) / lo6.denominator, 20))
Xlo = Fr(36521, 10000)
Xhi = Fr(36522, 10000)
assert Xlo <= lo6 and mp.mpf(Xhi.numerator) / Xhi.denominator > X
W2 = Fr(4729, 10 ** 7) ** 2


def G(x, c, l):
    g = Fr(1)
    for m in range(l):
        A, B = Fr(2 * m + 1, 2) ** 2, Fr(m + 1) ** 2
        g *= (A + x) * (B + x) / ((A + c * x) * (B + c * x))
    return g


def f(q):
    return mp.mpf(q.numerator) / q.denominator


for nu in (3, 4):
    v = nu * nu * G(Xlo, nu * nu, 10)
    print("nu", nu, "nu^2 G(Xlo) / W^2 =", mp.nstr(f(v / W2), 10), " nu|rho| <=", mp.nstr(mp.sqrt(f(v)), 10))
K2 = Fr(1)
for m in range(10):
    A, B = Fr(2 * m + 1, 2) ** 2, Fr(m + 1) ** 2
    K2 *= (1 + A / Xlo) * (1 + B / Xlo)
print("nu >= 5: K^2 / 5^38 / W^2 =", mp.nstr(f(K2 / Fr(5) ** 38 / W2), 6))
c = Fr(4728, 10 ** 7) ** 2
print("control tight: 9 G(Xhi, 9, 10) / 4.728e-4^2 =", mp.nstr(f(9 * G(Xhi, 9, 10) / c), 10))
for nu, l in ((2, 10), (3, 9), (3, 8), (3, 2)):
    print("control nu", nu, "l", l, ": nu^2 G(Xhi) / W^2 =", mp.nstr(f(nu * nu * G(Xhi, nu * nu, l) / W2), 6))
