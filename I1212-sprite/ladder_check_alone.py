# Evaluates check_numbers.ladder_fit_band alone (the sprite has no hpkernel for the full run) (#1212).
import sys
sys.path.insert(0, "/home/sprite/w1212")
import check_numbers as C
C.ROOT = "/home/sprite/w1212"
items = C.ladder_fit_band()
bad = C.evaluate(items)
print(f"ladder_fit_band: {len(items) - len(bad)} of {len(items)} items pass")
for b in bad:
    print("FAIL", b)
shifted = C.evaluate(C.ladder_fit_band(shift=1))
print(f"ladder_fit_band with the first check's fit shifted by 1e-18: {len(shifted)} failures (must be > 0)")
sys.exit(1 if bad else 0)
