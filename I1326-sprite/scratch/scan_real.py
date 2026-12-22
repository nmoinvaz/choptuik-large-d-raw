"""scratch: det S of growth_count at real lam on a grid (locates guesses for `growth_count.py root`). usage: scan_real.py M xi1 lo,hi,step parity x_csv out"""
import sys, json, numpy as np
sys.path.insert(0, sys.argv[0].rsplit('/',3)[0] + '/../w1326g/solver/inner_pert') if False else None
sys.path.insert(0, '/home/sprite/w1326g/solver/inner_pert')
import growth_count as G
M, xi1 = int(sys.argv[1]), float(sys.argv[2])
lo, hi, st = (float(v) for v in sys.argv[3].split(','))
par = sys.argv[4]
x = [float(v) for v in sys.argv[5].split(',')]
g = G.Growth(x, M, xi1, parity=par)
lams = list(np.arange(lo, hi + 1e-9, st))
out = []
for i in range(0, len(lams), 6):
    part = lams[i:i+6]
    for z, f in zip(part, g.factors(part)):
        d = f[0] * f[1]
        out.append([float(z), d.real, d.imag, abs(f[0]), abs(f[1]), f[3]])
        print(f"lam {z:6.3f} det {d.real:+.4e} {d.imag:+.2e}i  |Sch| {abs(f[0]):.3e}", flush=True)
json.dump(out, open(sys.argv[6], 'w'))
