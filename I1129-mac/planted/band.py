"""#1129 scratch: does the band carry Delta? At a converged factored state z (A_0 horizon), with the near-null right
direction d and left direction g of the A_0 system (t_null2's npz), the horizon series with the band (the source
state's ks and Moebius a, one node at x_l) gives B = d(full horizon - A_0)/dz. First order: the full one-node system
moves z along d by s* = -g.(F_full(z)) / g.(B d), which changes Delta by s* d_Delta. If the band carries Delta's
condition, that change is Delta_ref - Delta(z) (here -1e-10, the planted offset).
Usage: t_band.py FACT.npz NULL2.npz KEY KS_FULL A_FULL"""
import sys
import time
import numpy as np
import mpmath as mp
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s
from factored_check import kernel_report
from octo_corrector import load_o, o8
from multidouble import od_axpy
print("kernel", kernel_report(), flush=True)
z8, mt = load_o(sys.argv[1])
nz = np.load(sys.argv[2])
key, ksf, af = sys.argv[3], int(sys.argv[4]), float(sys.argv[5])
d, g = nz[key + "_d"], nz[key + "_g"]
M = int(mt["M"])
with mp.workdps(60):
    D = mp.mpf(mt["D_str"])
z = [np.ascontiguousarray(p) for p in o8(z8)]
L = len(z[0])
def solver(ks, a):
    s = form_s.make_solver_s(D, M, mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]), ks=ks, threads=2,
                             kfreeze=mt["kfreeze"], segs=None, mob=a)
    s.set_two_pi(int(mt["two_pi"]))
    s.set_freeze_m(int(mt["freeze_m"]))
    return s
def rows(s, zz):
    t0 = time.time()
    F = [np.asarray(p) for p in s.residual_s(zz)]
    with mp.workprec(64 * 53):
        r = [mp.fsum(mp.mpf(float(p[i])) for p in F) for i in range(L)]
    return r, time.time() - t0
sA, sF = solver(int(mt["ks"]), float(mt["hmob"])), solver(ksf, af)
dh = d / np.abs(d).max()
gh = g / np.linalg.norm(g)
dn2 = np.linalg.norm(dh)
with mp.workprec(64 * 53):
    Dz = mp.fsum(mp.mpf(float(p[-1])) for p in z)
FA0, tA = rows(sA, z)
FF0, tF = rows(sF, z)
print(f"D {mt['D_str']}: A_0 (ks {mt['ks']}, a {mt['hmob']}) residual {tA:.1f} s, full (ks {ksf}, a {af}) {tF:.1f} s; "
      f"max |F_A0| {float(max(abs(x) for x in FA0)):.3e}, max |F_full| {float(max(abs(x) for x in FF0)):.3e}; "
      f"band at z {float(max(abs(x - y) for x, y in zip(FF0, FA0))):.3e}", flush=True)
with mp.workprec(64 * 53):
    gF = mp.fsum(mp.mpf(float(gh[i])) * FF0[i] for i in range(L))
    gA = mp.fsum(mp.mpf(float(gh[i])) * FA0[i] for i in range(L))
print(f"  g.F_full(z) {mp.nstr(gF, 6)}, g.F_A0(z) {mp.nstr(gA, 6)}; d: d_Delta/|d| {dh[-1] / dn2:+.6f}", flush=True)
for h in (1e-10, 1e-12):
    zt = od_axpy(h, *([np.ascontiguousarray(dh)] + [np.zeros(L)] * 7), *z)
    zt = [np.ascontiguousarray(p) for p in o8(zt)]
    FA1, _ = rows(sA, zt)
    FF1, _ = rows(sF, zt)
    with mp.workprec(64 * 53):
        Bd = [((FF1[i] - FA1[i]) - (FF0[i] - FA0[i])) / h for i in range(L)]
        gBd = mp.fsum(mp.mpf(float(gh[i])) * Bd[i] for i in range(L))
        sstar = -gF / gBd
        dD = sstar * mp.mpf(float(dh[-1]))
        gain_pred = abs(dh[-1]) / dn2 * np.abs(g).sum() / np.linalg.norm(g) / abs(float(gBd) / dn2)
    print(f"  h {h:g}: max |B d| {float(max(abs(x) for x in Bd)):.3e}, g.(B d)/|d| {float(gBd) / dn2:.6e}; "
          f"s* {mp.nstr(sstar, 8)}, Delta change s* d_Delta {mp.nstr(dD, 10)} (Delta(z) - Delta_ref target "
          f"{mt.get('dDelta_start', 'n/a')}); predicted gain with the band {gain_pred:.3e}", flush=True)
print(f"Delta(z) {mp.nstr(Dz, 40)}", flush=True)
