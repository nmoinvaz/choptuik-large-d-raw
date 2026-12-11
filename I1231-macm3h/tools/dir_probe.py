"""Directional diagnostics at a Newton start state z0 with the direction of an accepted step (t5, 2026-12-11).
dz = (z1 - z0)/lam in double-double (lam a power of two, so exact); z1 the checkpoint after the call.
  1. F(z0 + t dz) in double-double for t in --ts: per t block 0's max|F|, the total max|F|, tail_c, the other blocks' max,
     and |F(t)| - (1 - t)|F0| (the excess over the linear model; t^2 growth: curvature, linear in t: wrong slope).
  2. In block 0, in block --ctl and in the last block: relative max-norm differences of a = the exact J dz (Solver.jvp, double-double),
     b = -F0 (= J_f64 dz by construction of the step, up to the solve), and the forward differences (F(z0 + h dz) - F0)/h.
    python -I dir_probe.py Z0.npz Z1.npz --hp=<hp dir> --lam=0.03125 [--ts=...] [--hs=1e-3,1e-4,1e-5] [--ctl=8] [--threads=8] [--out=f.json]"""
import json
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
ts = [float(eval(t)) for t in opt.get("ts", "1/128,1/64,1/32,1/16,1/8,1/4,1/2,1").split(",")]
hs = [float(h) for h in opt.get("hs", "1e-3,1e-4,1e-5").split(",")]
ctl = int(opt.get("ctl", 8))
z0h, z0l, m = drv.load(pos[0])
z1h, z1l, m1 = drv.load(pos[1])
M, nodes = int(m["M"]), list(m["nodes"])
s = drv.make_solver(m["D"], M, nodes=nodes, kt=m["kt"], kc=int(m["kc"]), ks=int(m["ks"]), segs=m["segs"],
                    threads=int(opt.get("threads", 8)))
dzh, dzl = drv.dd_axpy(-1.0, z0h, z0l, z1h, z1l)
dzh, dzl = dd_scale(dzh, dzl, 1.0 / lam)
nb = (len(z0h) - 1) // (4 * M)


def blocks(F):
    return [float(np.abs(F[b * 4 * M:(b + 1) * 4 * M]).max()) for b in range(nb)] + [abs(float(F[-1]))]


def res(t):
    th, tl = dd_axpy(t, dzh, dzl, z0h, z0l)
    Fh, Fl = s.residual(th, tl)
    return np.asarray(Fh), np.asarray(Fl), (th, tl)


F0h, F0l, _ = res(0.0)
F0 = F0h + F0l
B0 = blocks(F0)
out = dict(z0=pos[0], z1=pos[1], lam=lam, kc=int(m["kc"]), M=M, nb=nb, dz_max=float(np.abs(dzh).max()), F0_blocks=B0, scan=[], dirs=[])
print(f"z0 {pos[0]}: kc {m['kc']} |F0| {np.abs(F0).max():.4e} block0 {B0[0]:.4e}; |dz|max {out['dz_max']:.3e}; nb {nb}", flush=True)
nF0 = float(np.abs(F0).max())
for t in ts:
    try:
        Fh, Fl, (th, tl) = res(t)
        F = Fh + Fl
        bl = blocks(F)
        tc, thh = lowD_dd.tails(s, th, tl, nodes, M)
        r = dict(t=t, block0=bl[0], total=float(np.abs(F).max()), tail_c=tc, tail_h=thh, excess=float(np.abs(F).max()) - (1 - t) * nF0,
                 other_max=max(bl[1:]), blocks=[f"{v:.1e}" for v in bl])
    except Exception as e:  # noqa: BLE001
        r = dict(t=t, error=repr(e))
    out["scan"].append(r)
    print("t", f"{t:.5g}", {k: (f"{v:.3e}" if isinstance(v, float) else v) for k, v in r.items() if k not in ("blocks", "t")}, flush=True)

Jh, Jl = s.jvp(z0h, z0l, dzh, dzl, cut=True)[:2]
J = np.asarray(Jh) + np.asarray(Jl)
nega = -F0
fds = {}
for h in hs:
    Fh, Fl, _ = res(h)
    d = dd_axpy(-1.0, F0h, F0l, Fh, Fl)
    d = dd_scale(d[0], d[1], 1.0 / h)
    fds[h] = np.asarray(d[0]) + np.asarray(d[1])


def rel(a, b, sl):
    return float(np.abs(a[sl] - b[sl]).max() / np.abs(b[sl]).max())


for name, sl in (("block0", slice(0, 4 * M)), (f"block{ctl}", slice(ctl * 4 * M, (ctl + 1) * 4 * M)), (f"block{nb - 1}", slice((nb - 1) * 4 * M, nb * 4 * M)),
                 ("all", slice(0, len(F0)))):
    r = dict(block=name, ref_max=float(np.abs(nega[sl]).max()), jvp_max=float(np.abs(J[sl]).max()), jvp_vs_negF0=rel(J, nega, sl))
    for h in hs:
        r[f"fd{h:g}_vs_jvp"] = rel(fds[h], J, sl)
        r[f"fd{h:g}_vs_negF0"] = rel(fds[h], nega, sl)
    out["dirs"].append(r)
    print(name, {k: (f"{v:.3e}" if isinstance(v, float) else v) for k, v in r.items() if k != "block"}, flush=True)
if "out" in opt:
    json.dump(out, open(opt["out"], "w"), indent=1)
