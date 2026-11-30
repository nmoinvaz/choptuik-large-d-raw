"""#1129: one Newton step of the one-node system with the full horizon series (the source state's ks and Moebius a)
in place of A_0, from the converged factored state z, for planted truth at D 1e3 (criteria in I1129-mac/README.md).
The Jacobian is J_A0 + B: J_A0 is jacobian_s's at z (octo-double), B = d(F_full - F_A0)/dz by forward differences
(step h) in the columns the horizon series reads (m_h and Delta); three other columns must give B = 0 (guard).
The step delta = -(J_A0 + B)^-1 F_full(z) is solved in arb (python-flint) at 640 bits, then F_full(z + delta) is
evaluated. Control (must FAIL the Delta criterion): the A_0-only step -J_A0^-1 F_A0(z). Also reported: the full
system's Delta gain sum |(J_A0 + B)^-T e_Delta|, and the step in sub.py's 32-direction near-null subspace,
-(Sigma + U^T B V)^-1 U^T F_full(z).
Usage: full1.py FACT.npz SUB.npz KS_FULL A_FULL OUT.npz [h]"""
import sys
import time
import json
import numpy as np
import mpmath as mp
import flint
from flint import arb, arb_mat, ctx as fctx
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s
from factored_check import kernel_report
from octo_corrector import load_o, o8
from multidouble import od_axpy
fctx.prec = 640
print("kernel", kernel_report(), "python-flint", flint.__version__, flush=True)
z8, mt = load_o(sys.argv[1])
sub = np.load(sys.argv[2])
ksf, af, out = int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
h = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-24
M = int(mt["M"])
with mp.workdps(60):
    D = mp.mpf(mt["D_str"])
z = [np.ascontiguousarray(p) for p in o8(z8)]
L = len(z[0])
Z7 = [np.zeros(L)] * 7
MH = list(range(5 * M, 6 * M))
COLS = MH + [L - 1]
GUARD = [1, M, 2 * M + 1]
def solver(ks, a):
    s = form_s.make_solver_s(D, M, mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]), ks=ks, threads=2,
                             kfreeze=mt["kfreeze"], segs=None, mob=a)
    s.set_two_pi(int(mt["two_pi"]))
    s.set_freeze_m(int(mt["freeze_m"]))
    return s
def asum(parts, i):
    r = arb(0)
    for p in parts:
        r += arb(float(p[i]))
    return r
def rows(s, zz):
    F = [np.asarray(p) for p in s.residual_s([np.ascontiguousarray(p) for p in zz])]
    return [asum(F, i) for i in range(L)]
def amax(v):
    return max(abs(float(x.mid())) for x in v)
def shifted(j, hj):
    e = np.zeros(L); e[j] = hj
    return [np.ascontiguousarray(p) for p in o8(od_axpy(1.0, *([e] + Z7), *z))]
def to_parts(v):
    P = np.zeros((8, L))
    for i, x in enumerate(v):
        r = x.mid()
        for k in range(8):
            d = float(r)
            P[k, i] = d
            r = r - d
    return list(P)
Dz = asum(z, L - 1)
t0 = time.time()
sA, sF = solver(int(mt["ks"]), float(mt["hmob"])), solver(ksf, af)
FA, FF = rows(sA, z), rows(sF, z)
t_res = time.time() - t0
band0 = [FF[i] - FA[i] for i in range(L)]
print(f"D {mt['D_str']} M {M} L {L}: A_0 ks {mt['ks']} a {mt['hmob']}, full ks {ksf} a {af}; max |F_A0(z)| "
      f"{amax(FA):.3e}, max |F_full(z)| {amax(FF):.3e}; both residuals {t_res:.0f} s; h {h:g}", flush=True)
Bc = {}
for j in GUARD + COLS:
    t1 = time.time()
    zj = shifted(j, h)
    FAj, FFj = rows(sA, zj), rows(sF, zj)
    Bc[j] = [((FFj[i] - FAj[i]) - band0[i]) / h for i in range(L)]
    nz = [i for i in range(L) if abs(float(Bc[j][i].mid())) > 0]
    if j in GUARD or j in (COLS[0], COLS[-1]) or j % 12 == 0:
        print(f"  column {j}: max |B e_j| {amax(Bc[j]):.3e}, nonzero rows {min(nz) if nz else '-'}..{max(nz) if nz else '-'} "
              f"({len(nz)}); {time.time() - t1:.0f} s", flush=True)
    if j in GUARD and amax(Bc[j]) > 1e-80:
        print(f"GUARD FAILED: column {j} outside m_h and Delta moves the band: stop", flush=True)
        sys.exit(2)
t1 = time.time()
JA = [np.asarray(p) for p in sA.jacobian_s(z, 0, None)]
print(f"jacobian_s (A_0): {time.time() - t1:.0f} s", flush=True)
def amat(extra):
    A = arb_mat(L, L)
    for i in range(L):
        for j in range(L):
            v = arb(0)
            for p in JA:
                v += arb(float(p[i, j]))
            if extra and j in Bc:
                v += Bc[j][i]
            A[i, j] = v
    return A
t1 = time.time()
JAa, JFa = amat(False), amat(True)
def col(v):
    c = arb_mat(L, 1)
    for i in range(L):
        c[i, 0] = v[i]
    return c
res = {}
for name, A, F in (("A_0 only (control)", JAa, FA), ("full one-node", JFa, FF)):
    d = A.solve(col([-x for x in F]))
    eD = arb_mat(L, 1); eD[L - 1, 0] = arb(1)
    g = A.transpose().solve(eD)
    dD = d[L - 1, 0]
    gain = sum(abs(float(g[i, 0].mid())) for i in range(L))
    res[name] = dict(dD=dD, gain=gain, d=[d[i, 0] for i in range(L)])
    print(f"{name}: step Delta {float(dD.mid()):+.10e}, max |step| {max(abs(float(d[i, 0].mid())) for i in range(L)):.3e}, "
          f"Delta gain {gain:.3e}; arb solve {time.time() - t1:.0f} s", flush=True)
# Delta_ref: the source state's Delta (40 digits), from the factored solve's summary
ref_json = sys.argv[1].replace(".npz", ".json")
Dref = arb(json.load(open(ref_json))["Delta_ref"])
off = Dz - Dref
for name in res:
    rem = off + res[name]["dD"]
    res[name]["rem"] = float(rem.mid())
    print(f"  {name}: Delta(z) - Delta_ref {float(off.mid()):+.10e}; after the step {float(rem.mid()):+.6e} "
          f"(criterion |.| <= 1e-12: {'PASS' if abs(float(rem.mid())) <= 1e-12 else 'FAIL'})", flush=True)
zn = [np.ascontiguousarray(p) for p in o8(od_axpy(1.0, *[np.ascontiguousarray(p) for p in to_parts(res['full one-node']['d'])], *z))]
FFn = rows(sF, zn)
cut = amax(FF) / amax(FFn)
print(f"F_full(z + delta): max {amax(FFn):.3e} (from {amax(FF):.3e}, cut {cut:.3e}; criterion >= 10: "
      f"{'PASS' if cut >= 10 else 'FAIL'}); Delta(z + delta) - Delta_ref {float((asum(zn, L - 1) - Dref).mid()):+.6e}",
      flush=True)
V, U, sig = sub["V"], sub["U"], sub["sigma"]
k = int(np.sum(sig < 1e-50))
Bd = np.zeros((L, L))
for j in COLS:
    Bd[:, j] = [float(x.mid()) for x in Bc[j]]
Ff = np.array([float(x.mid()) for x in FF])
for kk in (1, k):
    P = np.diag(sig[:kk]) + U[:, :kk].T @ Bd @ V[:, :kk]
    s = -np.linalg.solve(P, U[:, :kk].T @ Ff)
    sv = np.linalg.svd(U[:, :kk].T @ Bd @ V[:, :kk], compute_uv=False)
    print(f"projection on {kk} near-null directions: step Delta {(V[:, :kk] @ s)[-1]:+.6e}; singular values of U^T B V "
          f"{sv.max():.3e} .. {sv.min():.3e}", flush=True)
np.savez(out, B=Bd, cols=np.array(COLS), d_full=np.array([float(x.mid()) for x in res["full one-node"]["d"]]),
         d_A0=np.array([float(x.mid()) for x in res["A_0 only (control)"]["d"]]))
ok = abs(res["full one-node"]["rem"]) <= 1e-12 and cut >= 10
ctl = abs(res["A_0 only (control)"]["rem"]) > 1e-12
print(f"verdict: full one-node step {'PASS' if ok else 'FAIL'}; control (A_0 only) {'FAILS as it must' if ctl else 'PASSES: control broken'}",
      flush=True)
sys.exit(0 if ok and ctl else 1)
