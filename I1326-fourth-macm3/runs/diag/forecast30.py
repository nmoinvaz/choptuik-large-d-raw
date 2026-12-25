# forecast30.py : Delta of the walk's 32-point points carried to D 32 and 30 by polynomials in 1/(D - 2), several point sets
import glob, os, sys
sys.path.insert(0, "/Users/nathan/Source/choptuik-1328s4/hp")
import mpmath as mp
import second_full as sf

paths = [p for g in ("own32/D*.npz", "walk2/D*.npz", "walk3/D*.npz", "again/D4[567].npz") for p in glob.glob(g)
         if "_" not in os.path.basename(p)]
pts = {float(p["D"]): p for p in map(sf.read, paths)}
low = sorted(pts)
sets = dict(nearest5=low[:5], nearest6=low[:6], spread5=[low[0], 37.0, 40.0, 42.75, 46.0], spread6=[low[0], 36.0, 39.0, 41.75, 43.75, 46.0])
for D in (32, 30):
    for name, s in sets.items():
        print(f"D {D} {name} from {s[0]}: {mp.nstr(sf.lagrange([pts[x] for x in s], mp.mpf(D)), 11)}")
