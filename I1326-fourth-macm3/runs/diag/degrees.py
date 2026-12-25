# degrees.py DIR... : each D below 45 less the polynomial through the deg+1 nearest D above it, states from known/ and DIRs
import glob, os, sys
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1328s4/hp")
import second_full as sf

mp.mp.dps = 60
paths = [p for d in ["known", *sys.argv[1:]] for p in glob.glob(d + "/D*.npz") if "_" not in os.path.basename(p)]
S = sorted((sf.read(p) for p in paths), key=lambda p: -p["D"])
for i, p in enumerate(S):
    if p["D"] >= 45:
        continue
    above = S[:i][::-1]  # nearest first
    out = [f"{deg}: {float(p['Delta'] - sf.lagrange(above[:deg + 1], p['D'])):+.2e}" for deg in range(2, len(above))]
    print(f"D {float(p['D'])}: Delta {mp.nstr(p['Delta'], 14)}, less the polynomial;  " + "  ".join(out))
