"""#1129, option (a) step 1: the relative precision b_0 (the band's first coefficient, A_1 = b_0 + b_1 t + ...) needs
at D 1e3, by first-order response at full1's state z (criteria in I1129-mac/README.md, 14:12 UTC).
g = (J_A0 + B)^-T e_Delta at 640 bits: J_A0 is jacobian_s's at z (octo-double), B is full1's (f64). Check: -g^T F_full
reproduces full1's Delta step. b_0's part of the band at the join, per row, is Y_N/(1 - t_l)^N, Y_N the order-N
increment of the Moebius series (a 1, tau units): E_N b_0 = sum_j (1 + a)^N b_0 C(N + j - 1, j) t^(N + j), and
y_N = (1 + a)^N b_0. Rows p = (U + x_l V)/2, m = (U - x_l V)/2, c: U = p + m, x_l V = p - m per harmonic.
Usage: b0prec.py FACT.npz FULL1.npz KS_FULL A_FULL [--mutate=b]"""
import sys
import time
import numpy as np
import mpmath as mp
import flint
from flint import arb, arb_mat, ctx as fctx
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s
from factored_check import kernel_report
from octo_corrector import load_o, o8
fctx.prec = 640
MUT = [a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")]
MUT = MUT[0] if MUT else ""
args = [a for a in sys.argv[1:] if not a.startswith("--")]
print("kernel", kernel_report(), "python-flint", flint.__version__, "mutate", MUT or "none", flush=True)
z8, mt = load_o(args[0])
f1 = np.load(args[1])
ksf, af = int(args[2]), float(args[3])
STEP_FULL1 = -1.0000003498e-10
M = int(mt["M"])
with mp.workdps(60):
    D = mp.mpf(mt["D_str"])
z = [np.ascontiguousarray(p) for p in o8(z8)]
L = len(z[0])
n = float(mt["D_str"]) - 2
N = int(round(n / 2))
assert abs(N - n / 2) < 1e-12, "n/2 not an integer: the split of check 4 needs integer N"
xl = float(mt["nodes"][-1])
a0 = float(mt["hmob"])
HP, HM, HC = range(3 * M, 4 * M), range(4 * M, 5 * M), range(5 * M, 6 * M)


def solver(ks, a):
    s = form_s.make_solver_s(D, M, mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]), ks=ks, threads=2,
                             kfreeze=mt["kfreeze"], segs=None, mob=a)
    s.set_two_pi(int(mt["two_pi"]))
    s.set_freeze_m(int(mt["freeze_m"]))
    return s


def rows(s):
    F = [np.asarray(p) for p in s.residual_s([np.ascontiguousarray(p) for p in z])]
    out = []
    for i in range(L):
        r = arb(0)
        for p in F:
            r += arb(float(p[i]))
        out.append(r)
    return out


t0 = time.time()
sA = solver(int(mt["ks"]), a0)
JA = [np.asarray(p) for p in sA.jacobian_s(z, 0, None)]
print(f"D {mt['D_str']} M {M} L {L} N {N} x_l {xl} a {a0} ks {mt['ks']}: jacobian_s {time.time() - t0:.0f} s", flush=True)
Bd = f1["B"] * (1.01 if MUT == "b" else 1.0)
J = arb_mat(L, L)
for i in range(L):
    for j in range(L):
        v = arb(0)
        for p in JA:
            v += arb(float(p[i, j]))
        J[i, j] = v + arb(float(Bd[i, j]))
eD = arb_mat(L, 1)
eD[L - 1, 0] = arb(1)
t1 = time.time()
g = J.transpose().solve(eD)
g = [g[i, 0] for i in range(L)]
print(f"g = (J_A0 + B)^-T e_Delta: sum |g| {sum(abs(float(x.mid())) for x in g):.4e}; {time.time() - t1:.0f} s", flush=True)

# validity: g reproduces full1's Delta step
t1 = time.time()
FF = rows(solver(ksf, af))
step = -sum((g[i] * FF[i] for i in range(L)), arb(0))
rel = abs(float(step.mid()) / STEP_FULL1 - 1)
okv = rel <= 1e-6
print(f"check: -g^T F_full(z) {float(step.mid()):+.10e} against full1's {STEP_FULL1:+.10e}: relative {rel:.2e} "
      f"(<= 1e-6: {'PASS' if okv else 'FAIL'}); F_full {time.time() - t1:.0f} s", flush=True)
if MUT:
    sys.exit(0 if okv else 1)

# the residual at ks K (a 1) for K in N - 1, N, A_0's ks, 1200
t1 = time.time()
R = {K: rows(solver(K, a0)) for K in (N - 1, N, int(mt["ks"]), 1200)}
print(f"residuals at ks {sorted(R)}: {time.time() - t1:.0f} s", flush=True)
with mp.workdps(60):
    zl = mp.mpf(xl) ** 2
    tl = (1 - zl) / (1 + mp.mpf(a0) * zl)
    amp = (1 - tl) ** (-N)
    print(f"t_l {mp.nstr(tl, 10)}, (1 - t_l)^-N {mp.nstr(amp, 8)}, E_N(t_l) {mp.nstr(((1 - zl) / zl) ** N, 8)}",
          flush=True)
amp = arb(mp.nstr(amp, 60))
YN = [R[N][i] - R[N - 1][i] for i in range(L)]
b0 = [YN[i] * amp for i in range(L)]
band = [R[1200][i] - R[int(mt["ks"])][i] for i in range(L)]
print(f"max |b0 rows| {max(abs(float(x.mid())) for x in b0):.4e}, max |band rows| "
      f"{max(abs(float(x.mid())) for x in band):.4e}; outside the horizon block: "
      f"{max(abs(float(b0[i].mid())) for i in range(L) if i not in range(3 * M, 6 * M)):.1e}", flush=True)


def response(v):
    """first-order Delta shift per unit relative error: all alike (signed), and the worst case over independent errors
    in U, V and c per harmonic"""
    su = sum((g[i] * v[i] for i in range(L)), arb(0))
    sw = arb(0)
    for h in range(M):
        ip, im, ic = HP[h], HM[h], HC[h]
        U, XV = v[ip] + v[im], v[ip] - v[im]
        sw += abs((g[ip] + g[im]) * U) / 2 + abs((g[ip] - g[im]) * XV) / 2 + abs(g[ic] * v[ic])
    return float(su.mid()), float(sw.mid())


ok_all = True
for name, v in (("b_0 alone", b0), ("whole band", band)):
    su, sw = response(v)
    eps_star = 1e-26 / sw
    print(f"{name}: per unit relative error, Delta shift {-su:+.4e} (all alike), at most {sw:.4e} (worst case); "
          f"eps* = 1e-26/worst {eps_star:.3e}", flush=True)
    for eps in (1e-2, 1e-4, 1e-6, 1e-8):
        print(f"  eps {eps:.0e}: shift {-eps * su:+.3e} ({'PASS' if abs(eps * su) < 1e-26 else 'FAIL'}), worst "
              f"{eps * sw:.3e} ({'PASS' if eps * sw < 1e-26 else 'FAIL'})", flush=True)
    if name == "b_0 alone":
        rule = "f64" if eps_star >= 1e-12 else ("double-double" if eps_star >= 1e-28 else "octo-double")
        print(f"  decision rule (README): the continued series in {rule}", flush=True)
print("utc", time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), flush=True)
sys.exit(0 if okv else 1)
