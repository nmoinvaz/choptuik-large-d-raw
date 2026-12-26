"""ddcheck.py: D 96.5449, M 49 J 210 a 0.028 with ladder_newton_dd from the walk's state at the neighbor D 85.9535 (climbed in a at M 25),
against the stored fixed-point state of the same D, M, J and a"""
import sys
from decimal import Decimal

sys.path.insert(0, "D:/choptuik-1326s10/solver/inner_conv")
import ladder_low as W
import ladder_ten as T

T.low_priority(); T.SOLVER = "ladder_newton_dd"
BIN, R = "D:/choptuik-1326s10-out/bin", "D:/choptuik-1326s10-out/run"; D = "96.5449"
s = W.load(f"{R}/walk10b/s10_D85.9535_M25_J210_a0.0224349.txt"); a = s["a"]; sec = []
while a < 0.028:
    a = min(float(f"{a * 1.06:.6g}"), 0.028)
    s = T.solve(BIN, f"{R}/ddcheck", "10", D, T.reshaped(s, 25, 210, a, 100), 1); sec.append(s["seconds"])
new = T.solve(BIN, f"{R}/ddcheck", "10", D, T.reshaped(s, 49, 210, 0.028, 100), 1)
old = W.load(f"{R}/nodes10/s10_D96.5449_M49_J210_a0.028.txt")
with open(f"{R}/nodes10/s10_D96.5449_M49_J210_a0.028.log") as f: oldsec = f.readline().strip().rsplit(" ", 2)[1]
dn, do = 2 * 3.141592653589793 / new["w"], 2 * 3.141592653589793 / old["w"]
diff = float(Decimal(do) * (old["wd"] - new["wd"]) / new["wd"])
print(f"stored (fixed point): Delta {do:.15f}  omega {old['wd']:.30f}  {oldsec} s (from an M 25 state at this D)")
print(f"double-double:        Delta {dn:.15f}  omega {new['wd']:.30f}  {new['seconds']:.0f} s (from D 85.9535, after {len(sec)} M 25 solves of {sum(sec):.0f} s)")
print(f"difference {diff:+.2e}: {'MEETS 1e-9' if abs(diff) <= 1e-9 else 'DOES NOT MEET 1e-9'}")
sys.exit(0 if abs(diff) <= 1e-9 else 1)
