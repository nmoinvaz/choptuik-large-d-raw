"""scratch: |det S| on a complex grid (locates guesses for `growth_count.py root`). usage: scan_grid.py M xi1 parity x_csv out re0,re1,dre im0,im1,dim procs"""
import sys, json, numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/sprite/w1326g/solver/inner_pert')
import growth_count as G
M, xi1, par = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
x = [float(v) for v in sys.argv[4].split(',')]
r0, r1, dr = (float(v) for v in sys.argv[6].split(','))
i0, i1, di = (float(v) for v in sys.argv[7].split(','))
g = G.Growth(x, M, xi1, parity=par)
pts = [complex(a, b) for b in np.arange(i0, i1 + 1e-9, di) for a in np.arange(r0, r1 + 1e-9, dr)]
parts = [pts[i:i+4] for i in range(0, len(pts), 4)]
def f(part):
    return [(z, f_[0]*f_[1]) for z, f_ in zip(part, g.factors(part))]
if __name__ == '__main__':
    out = []
    with Pool(int(sys.argv[8])) as p:
        for res in p.imap(f, parts):
            for z, d in res:
                out.append([z.real, z.imag, d.real, d.imag])
                print(f"{z.real:6.2f} {z.imag:6.3f}  |det| {abs(d):.3e}  arg {np.angle(d):+.3f}", flush=True)
    json.dump(out, open(sys.argv[5], 'w'))
