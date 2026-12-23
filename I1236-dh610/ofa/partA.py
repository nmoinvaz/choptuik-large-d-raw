import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-1236/hp")
from decimal import Decimal
import mpmath as mp
import formulas as f
import delta_formula as df
print("control: mpmath f57 at real D vs hp/delta_formula.py (Decimal, 50 digits)")
for D in ("3.5", "4", "5", "12.25"):
    a = f.f57(D); b = df.delta(D, f.F57, 50)
    print(f"  D {D}: |diff| {float(abs(a - mp.mpf(str(b)))):.1e}  Delta {mp.nstr(a, 20)}")
print("README values: rat(4) =", mp.nstr(f.rat(4), 10), "(README 3.4454524)")
print("D_re  y      Delta57 (re, im) | ref57 (re, im) | rat (re, im) | |f57-rat|  |f57-ref57|  |ref57-rat|")
for Dr in (4, 5):
    for y in ("0.0625", "0.125", "0.25", "0.5", "1"):
        D = mp.mpc(Dr, mp.mpf(y))
        a, b, c = f.f57(D), f.ref57(D), f.rat(D)
        print(f"{Dr} {y:>6}  {mp.nstr(a.real,13)} {mp.nstr(a.imag,10):>14} | {mp.nstr(b.real,13)} {mp.nstr(b.imag,10):>14} | "
              f"{mp.nstr(c.real,13)} {mp.nstr(c.imag,10):>14} | {float(abs(a-c)):.2e} {float(abs(a-b)):.2e} {float(abs(b-c)):.2e}")
