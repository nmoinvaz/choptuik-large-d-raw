"""Follow-up of dir_probe.py (t5, 2026-12-11): (a) where dz lives (centre 2M | nodes K x 4M | horizon 2M | Delta);
(b) F(z0 + t dz) at the same t with the centre series order kc raised (400, 600, 800): is the growth of block 0 a truncation
effect (falls with kc) or the series' own (stays).
    python -I dir_probe2.py Z0.npz Z1.npz --hp=<hp dir> --lam=0.03125 [--ts=1/16,1/8] [--kcs=400,600,800]"""
import os
import sys

import numpy as np

opt = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
pos = [a for a in sys.argv[1:] if not a.startswith("--")]
sys.path.insert(0, os.path.abspath(opt["hp"]))
from multidouble import dd_axpy, dd_scale  # noqa: E402
from hpkernel import driver as drv  # noqa: E402
import lowD_dd  # noqa: E402

lam = float(opt.get("lam", 0.03125))
ts = [float(eval(t)) for t in opt.get("ts", "1/16,1/8").split(",")]
kcs = [int(k) for k in opt.get("kcs", "400,600,800").split(",")]
z0h, z0l, m = drv.load(pos[0])
z1h, z1l, _ = drv.load(pos[1])
M, nodes = int(m["M"]), list(m["nodes"])
K = len(nodes)
dzh, dzl = dd_scale(*drv.dd_axpy(-1.0, z0h, z0l, z1h, z1l), 1.0 / lam)
dz = np.asarray(dzh)
z = np.asarray(z0h)
seg = [("centre", 0, 2 * M)] + [(f"node{j}", 2 * M + j * 4 * M, 2 * M + (j + 1) * 4 * M) for j in range(K)] + [("horizon", 2 * M + K * 4 * M, 4 * M + K * 4 * M), ("Delta", len(dz) - 1, len(dz))]
print("segment: max|dz| , max|z0|, ratio")
for n, a, b in seg:
    print(f"  {n:8s} {np.abs(dz[a:b]).max():.3e}  {np.abs(z[a:b]).max():.3e}")
c = dz[:2 * M].reshape(2, M)
print("centre dz by field (p,m): max by harmonic band of 40 (field rows on the half grid):")
for j in range(2):
    cc = np.abs(np.fft.rfft(np.r_[c[j], -c[j]]) / M)[1::2]
    k = np.arange(1, len(np.fft.rfft(np.r_[c[j], -c[j]])), 2)
    print("   ", " ".join(f"{lo}-{lo + 39}:{cc[(k >= lo) & (k < lo + 40)].max():.1e}" for lo in range(0, M // 2, 40)))
for kc in kcs:
    s = drv.make_solver(m["D"], M, nodes=nodes, kt=m["kt"], kc=kc, ks=int(m["ks"]), segs=m["segs"], threads=int(opt.get("threads", 8)))
    for t in [0.0] + ts:
        th, tl = dd_axpy(t, dzh, dzl, z0h, z0l)
        Fh, Fl = s.residual(th, tl)
        F = np.asarray(Fh) + np.asarray(Fl)
        tc, _ = lowD_dd.tails(s, th, tl, nodes, M)
        print(f"kc {kc} t {t:.5g}: block0 {np.abs(F[:4 * M]).max():.3e} total {np.abs(F).max():.3e} tail_c {tc:.2e}", flush=True)
