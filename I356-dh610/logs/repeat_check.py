import sys, json, os
sys.path.insert(0, sys.argv[1] + "/../raw-i314/I356-dh610")
import lam_scan as L
H, x = L.setup(sys.argv[1], 5)
for t in range(2):
    r = L.evaluate(H, x, 5, 0.5)
    print(f"run {t}: sv {r['sv'][0]!r} {r['sv'][1]!r} det {r['det']!r}", flush=True)
