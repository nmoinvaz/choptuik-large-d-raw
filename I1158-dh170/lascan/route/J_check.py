"""J = int(1 / (2 r0^2)) + 30 of certify_M1.py and residual_poly.py, with the square from libm pow (before) and from a product
(after), for the default r0 = 0.1 and some other values; fractions.Fraction gives the exact value as the reference"""
from fractions import Fraction
import math
print(f"{'r0':>6} {'pow == product':>15} {'J pow':>6} {'J product':>10} {'J exact':>8}  (product - exact r0^2) in ulp")
for r0 in ("0.1", "0.05", "0.07", "0.14", "0.2", "0.25", "0.3"):
    x = float(r0)
    sq_pow, sq_mul = x ** 2, x * x
    exact = Fraction(r0) ** 2          # the decimal string, as the notes mean it
    Jp, Jm = int(1 / (2 * sq_pow)) + 30, int(1 / (2 * sq_mul)) + 30
    Je = int(Fraction(1) / (2 * exact)) + 30
    ulp = math.ulp(sq_mul)
    print(f"{r0:>6} {str(sq_pow == sq_mul):>15} {Jp:6d} {Jm:10d} {Je:8d}  {float((Fraction(sq_mul) - exact) / ulp):+.3f}")
