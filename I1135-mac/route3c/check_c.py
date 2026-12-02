"""Independent check of lean/DSS/Route3Sup.lean (#1135, FORMAL.md row 21, hC's component 0): route 3's sup
j²‖C_ν‖ ≤ 1.1028|p|ν for the family ν of μ = ν, every natural ν ≥ 3 and j ≥ 2ν, at ω = 2π/1.64389375.

    python3 check_c.py [--mutate=defs|ident|S|K105|wit]      (from this folder; exit 0 iff every part passes)

(1) C_ν three ways at 40 digits, p = 1 and p = −2: from route3_bound.families('0') (route3_cancel.tail(), sympy), from
    a transcription of the Lean definitions (near, far, single, Cg with the inputs M3), and as p(P_R + iP_I)/Q with
    the Lean file's P_R, P_I (parsed from it); and ‖C‖²·4j⁴∏F = p²ν²(n_R² + n_I²) with famNu's lists (parsed).
(2) The sup of j²|C_ν|/(|p|ν) from tail()'s rational function alone: every integer j in [2ν, 4000], 200 values of j
    up to 10⁹ and j = ∞, for ν = 3..400, and a 401 × 601 grid of the region s ∈ [0, 1/3], u ∈ [0, 1/2]; each ≤ 1.1028.
(3) The Lean box check mirrored in exact fractions: the 25 × 25 cover passes, the 13 × 13 cover fails, the 48 rows of
    the 48 × 48 cover pass, famNu1.bad boxCtl holds and famNu.bad boxCtl does not.
(4) Each statement of review/MustFail1135zj.lean is false at the point its docstring names, and the true statement
    holds there (or its hypotheses fail).
Mutations: defs (ψ term doubled in the transcription; (1) must fail), ident (P_R's 60 → 61; (1) must fail), S (1 in
place of 1.1028; (2) must fail), K105 (1.05 in the mirror; (3) must fail), wit (each mutated statement judged by its
true statement's test; (4) must fail)."""
import os
import re
import sys
import time
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np
import sympy as sp

MUT = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutate=")), "")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "solver", "proof"))
_argv, sys.argv = sys.argv, sys.argv[:1]
import route3_bound as RB                                                     # noqa: E402
import route3_cancel as RC                                                    # noqa: E402
sys.argv = _argv
mp.mp.dps = 40
I = mp.mpc(0, 1)
OM = 2 * mp.pi / mp.mpf("1.64389375")
LEAN = open(os.path.join(ROOT, "lean", "DSS", "Route3Sup.lean"), encoding="utf-8").read()
FAIL = []


def verdict(part, ok, msg):
    print("part %s: %s  %s" % (part, "PASS" if ok else "FAIL", msg))
    if not ok:
        FAIL.append(part)


# ---------------------------------------------------------------- the Lean file's polynomials and lists, parsed
def body(name):
    m = re.search(r"\ndef %s [^\n]*:=\n(.*?)\n\n" % name, LEAN, re.S)
    return "(" + m.group(1).replace("^", "**") + ")"


PAB, PRS, PIS = body("Pab"), body("PRg"), body("PIg")
if MUT == "ident":
    assert PRS.count("+ 60 * j") == 1
    PRS = PRS.replace("+ 60 * j", "+ 61 * j")


def Pab(J, a, b, i, w, p):
    return eval(PAB, {"J": J, "a": a, "b": b, "i": i, "w": w, "p": p})


def PRg(j, nu, w):
    return eval(PRS, {"j": j, "nu": nu, "w": w})


def PIg(j, nu, w):
    return eval(PIS, {"j": j, "nu": nu, "w": w})


fam_txt = re.search(r"\ndef famNu : Fam where\n(.*?)\n\n", LEAN, re.S).group(1)
fam_d = {k: v for k, v in re.findall(r"(nR|nI|Fs|K) := (.*?)(?=\n  [a-zA-Z]+ :=|\Z)", fam_txt, re.S)}
NR, NI, FS = eval(fam_d["nR"]), eval(fam_d["nI"]), eval(fam_d["Fs"])
assert fam_d["K"].strip() == "4 * (11028 / 10000) ^ 2", fam_d["K"]
S0 = Fr(11028, 10000)
K0 = 4 * S0 ** 2


def ev(s, u, w, P):
    return sum(c * s ** a * u ** b * w ** e for c, a, b, e in P)


def evP(s, u, w, Fs):
    out = 1
    for F in Fs:
        out *= ev(s, u, w, F)
    return out


# ---------------------------------------------------------------- a transcription of the Lean definitions
def al(w, lam):
    return (1 + I * lam * w) / 2


def be(w, lam):
    return (2 + I * lam * w) / 2


def A(w, lam, l):
    return (l + al(w, lam)) * (l + be(w, lam)) / (l + 1)


def cj(w, nu, J):
    return (2 * J + 2 + I * nu * w) / (4 * (J + 1))


def r0(w, nu, J):
    return 1 / A(w, nu, J)


def r1(w, nu, lam, J):
    return 1 / (A(w, nu, J) * A(w, lam, J - 1))


def r2(w, nu, lam, J):
    return 1 / (A(w, nu, J) * A(w, lam, J - 1) * A(w, lam, J - 2))


def T1(w, lam):
    return al(w, lam) * be(w, lam)


def near(w, nu, lp, lq, lr, dp, dq, dr, J):
    return (-(cj(w, nu, J) * (dp * dq / 8) * (2 * J - 1 + I * lr * w) * dr * r1(w, nu, lr, J))
            - dp * dq / 8 * dr * r0(w, nu, J)
            - cj(w, nu, J) * (dp * dq * (T1(w, lq) + T1(w, lp)) / 16) * (2 * J - 3 + I * lr * w) * dr
            * r2(w, nu, lr, J)
            - dp * dq * (T1(w, lq) + T1(w, lp)) / 16 * dr * r1(w, nu, lr, J))


def far(w, nu, dp, dq, dr, J):
    return -(dr * dp * dq) / (8 * (J + 1)) * r0(w, nu, J)


def single(w, nu, lr, kE, kP, F2, dr, J):
    if nu - lr == 0:
        return kP * (F2 / 2) * dr * (1 / (J + al(w, nu)) + 1 / (J + be(w, nu)))
    return -F2 / (I * (nu - lr) * w) * kE * dr * (A(w, lr, J) / A(w, nu, J) - 1)


def M3(mu, p):
    return [1, -1, mu], [-I, I, p], [0, 0, 1], (lambda n: n == 1)


def F2(M, nu, r):
    lam, d, g, ok = M
    return sum((d[a] * d[b] / 4 for a in range(3) for b in range(3)
                if ok(g[a] + g[b] + g[r]) and lam[a] + lam[b] == nu - lam[r]), mp.mpc(0))


def Cg(M, w, nu, k, J):
    """Cg M w nu id k J"""
    lam, d, g, ok = M
    kP = 2 if MUT == "defs" else 1
    tot = mp.mpc(0)
    for a in range(3):
        for b in range(3):
            for c in range(3):
                if ok(g[a] + g[b] + g[c]) and lam[a] + lam[b] + lam[c] == nu:
                    if c == k:
                        tot += near(w, nu, lam[a], lam[b], lam[c], d[a], d[b], d[c], J)
                    if b == k:
                        tot += far(w, nu, d[a], d[b], d[c], J)
                    if a == k:
                        tot += far(w, nu, d[a], d[b], d[c], J)
    return tot + single(w, nu, lam[k], 1, kP, F2(M, nu, k), d[k], J)


def Qc(w, nu, J):
    a, b = al(w, nu), be(w, nu)
    return 64 * nu ** 2 * ((J + a) * (J + b) * (J + (a - 1)) * (J + (b - 1)) * (J + (b - 2)))


def Cz(nu, j, p, w=None):
    """C_ν = Cg (M3 ν p) ω ν id 2 j from the transcription"""
    nu, j = mp.mpf(nu), mp.mpf(j)
    return Cg(M3(nu, p), OM if w is None else w, nu, 2, j)


def close(x, y, tol=mp.mpf(10) ** -30):
    return abs(x - y) <= tol * max(1, abs(x), abs(y))


# ---------------------------------------------------------------- (1) the identity, three ways
t0 = time.time()
fams = RB.families("0")
num, den, d = fams[RC.nu]
assert d == 1
s_, u_, w_ = RB.s_, RB.u_, RC.w
phi_mp = sp.lambdify((s_, u_, w_), num / den, "mpmath")
print("families('0') in %.1f s; family nu: numerator degree %d in u" % (time.time() - t0, sp.degree(num, u_)))


def C_tail(nu, j, p):
    nu, j = mp.mpf(nu), mp.mpf(j)
    return p * phi_mp(1 / nu, nu / j, OM) * nu / j ** 2


worst = {"defs": 0, "poly": 0, "norm": 0}
npts = 0
for nu in (3, 4, 5, 8, 11, 30, 101):
    for j in sorted({2 * nu, 2 * nu + 1, 3 * nu + 2, 50 * nu, 10 ** 4, 10 ** 7}):
        if j < 2 * nu:
            continue
        for p in (mp.mpf(1), mp.mpf(-2)):
            ct, cd = C_tail(nu, j, p), Cz(nu, j, p)
            cp = p * (PRg(mp.mpf(j), mp.mpf(nu), OM) + I * PIg(mp.mpf(j), mp.mpf(nu), OM)) / Qc(OM, mp.mpf(nu), j)
            s, u = 1 / mp.mpf(nu), mp.mpf(nu) / j
            lhs = abs(ct) ** 2 * 4 * mp.mpf(j) ** 4 * evP(s, u, OM, FS)
            rhs = p ** 2 * nu ** 2 * (ev(s, u, OM, NR) ** 2 + ev(s, u, OM, NI) ** 2)
            worst["defs"] = max(worst["defs"], abs(cd - ct) / abs(ct))
            worst["poly"] = max(worst["poly"], abs(cp - ct) / abs(ct))
            worst["norm"] = max(worst["norm"], abs(lhs - rhs) / abs(rhs))
            npts += 1
ok1 = all(v < mp.mpf(10) ** -30 for v in worst.values())
verdict(1, ok1, "%d points; largest relative differences to tail(): transcription %s, p(P_R + iP_I)/Q %s, "
        "‖C‖²·4j⁴∏F vs p²ν²(n_R² + n_I²) %s (bound 1e-30)"
        % (npts, mp.nstr(worst["defs"], 3), mp.nstr(worst["poly"], 3), mp.nstr(worst["norm"], 3)))

# ---------------------------------------------------------------- (2) the sup, from tail() alone
t0 = time.time()
phi_np = sp.lambdify((s_, u_, w_), num / den, "numpy")
om = float(OM)
S_CHECK = 1.0 if MUT == "S" else 1.1028
best = (0.0, None, None)
for nu in range(3, 401):
    js = np.concatenate([np.arange(2 * nu, max(4001, 2 * nu + 1), dtype=float),
                         np.geomspace(4001.0, 1e9, 200)])
    u = np.concatenate([nu / js, [0.0]])
    r = np.abs(phi_np(np.full_like(u, 1.0 / nu), u, om))
    k = int(np.argmax(r))
    if r[k] > best[0]:
        best = (float(r[k]), nu, "inf" if k == len(u) - 1 else "%.6g" % js[k])
sg, ug = np.meshgrid(np.linspace(0, 1 / 3, 401), np.linspace(0, 0.5, 601), indexing="ij")
rg = np.abs(phi_np(sg, ug, om))
kg = np.unravel_index(int(np.argmax(rg)), rg.shape)
reg = (float(rg[kg]), float(sg[kg]), float(ug[kg]))
r3 = abs(phi_mp(mp.mpf(1) / 3, mp.mpf(3) / 10 ** 4, OM))
rinf = abs(phi_mp(mp.mpf(1) / 3, mp.mpf(0), OM))
ok2 = best[0] <= S_CHECK and reg[0] <= S_CHECK
verdict(2, ok2, "max j²|C|/(|p|ν) over ν = 3..400 = %.7f at ν = %d, j = %s; region max %.7f at s = %.5f, u = %.5f; "
        "ν = 3: %s at j = 10⁴, %s at j = ∞ (bound %s; %.1f s)"
        % (best[0], best[1], best[2], reg[0], reg[1], reg[2], mp.nstr(r3, 10), mp.nstr(rinf, 10), S_CHECK,
           time.time() - t0))

# ---------------------------------------------------------------- (3) the Lean box check in exact fractions
W0, W1 = Fr(38221, 10000), Fr(38222, 10000)


def loM(B, m):
    return B[0] ** m[1] * B[2] ** m[2] * B[4] ** m[3]


def hiM(B, m):
    return B[1] ** m[1] * B[3] ** m[2] * B[5] ** m[3]


def hiB(B, P):
    return sum((m[0] * hiM(B, m) if m[0] >= 0 else m[0] * loM(B, m) for m in P), Fr(0))


def loB(B, P):
    return sum((m[0] * loM(B, m) if m[0] >= 0 else m[0] * hiM(B, m) for m in P), Fr(0))


def loP(B, Fs):
    out = Fr(1)
    for F in Fs:
        out *= loB(B, F)
    return out


def hiP(B, Fs):
    out = Fr(1)
    for F in Fs:
        out *= hiB(B, F)
    return out


def posP(B, Fs):
    return all(loB(B, F) >= 0 for F in Fs)


def sqB(lo, hi):
    return max(lo ** 2, hi ** 2)


def sqLo(lo, hi):
    return lo ** 2 if lo >= 0 else hi ** 2 if hi <= 0 else Fr(0)


def f_ok(f, B):
    nR, nI, Fs, K = f
    return K >= 0 and posP(B, Fs) and sqB(loB(B, nR), hiB(B, nR)) + sqB(loB(B, nI), hiB(B, nI)) <= K * loP(B, Fs)


def f_bad(f, B):
    nR, nI, Fs, K = f
    return K >= 0 and posP(B, Fs) and K * hiP(B, Fs) < sqLo(loB(B, nR), hiB(B, nR)) + sqLo(loB(B, nI), hiB(B, nI))


def grid(n, w0, w1, a, c):
    return (Fr(a, 3 * n), Fr(a + 1, 3 * n), Fr(c, 2 * n), Fr(c + 1, 2 * n), w0, w1)


def row(f, n, w0, w1, a):
    return all(f_ok(f, grid(n, w0, w1, a, c)) for c in range(n + 1))


def cover(f, n, w0, w1):
    return all(row(f, n, w0, w1, a) for a in range(n + 1))


t0 = time.time()
famNu = (NR, NI, FS, 4 * Fr(105, 100) ** 2 if MUT == "K105" else K0)
famNu1 = (NR, NI, FS, Fr(4))
boxCtl = (Fr(1, 3), Fr(1, 3), Fr(3, 10000), Fr(3, 10000), W0, W1)
c24, c12 = cover(famNu, 24, W0, W1), cover(famNu, 12, W0, W1)
rows47 = [row(famNu, 47, W0, W1, a) for a in range(48)]
b1, b0 = f_bad(famNu1, boxCtl), f_bad(famNu, boxCtl)
ok3 = c24 and not c12 and all(rows47) and b1 and not b0
verdict(3, ok3, "cover 24: %s (true required), cover 12: %s (false required), rows of 47: %d of 48 pass, "
        "famNu1.bad boxCtl: %s, famNu.bad boxCtl: %s (%.1f s)" % (c24, c12, sum(rows47), b1, b0, time.time() - t0))

# ---------------------------------------------------------------- (4) the MustFail statements' points
U = (Fr(0), Fr(1), Fr(0), Fr(1), Fr(0), Fr(1))                # [0, 1]³
m1 = (1, 1, 0, 0)                                             # the monomial s
M1 = [m1]
nu3, j10, one = mp.mpf(3), mp.mpf(10), mp.mpf(1)


def prodF(nu, j, w):
    out = 1
    for c in (1, 2, -1, 0, -2):
        out *= (2 * j + c) ** 2 + (nu * w) ** 2
    return out


def T_cg_zero(f2):
    w, nu, p, J = OM, nu3, one, j10
    rhs = (near(w, nu, 1, -1, nu, -I, I, p, J) + near(w, nu, -1, 1, nu, I, -I, p, J) + far(w, nu, -I, p, I, J)
           + far(w, nu, I, p, -I, J) + far(w, nu, p, -I, I, J) + far(w, nu, p, I, -I, J)
           + single(w, nu, nu, 1, 1, f2, p, J))
    return close(Cz(nu, J, p), rhs)


def T_cg_ab(swap):
    w, nu, p, j = OM, nu3, one, j10
    a, b = al(w, nu), be(w, nu)
    lhs = Cz(nu, j, p) * ((j + a) * (j + b) * (j + (a - 1)) * (j + (b - 1)) * (j + (b - 2)))
    return close(lhs, Pab(j, b, a, I, w, p) if swap else Pab(j, a, b, I, w, p))


def T_pab_red(k):
    J, nu, w, p = mp.mpf(3), one, mp.mpf(0), one
    return close(k * nu ** 2 * Pab(J, (1 + I * nu * w) / 2, (2 + I * nu * w) / 2, I, w, p),
                 p * (PRg(J, nu, w) + I * PIg(J, nu, w)))


def T_cg_mul(sgn):
    w, nu, p, j = OM, nu3, one, j10
    return close(Cz(nu, j, p) * Qc(w, nu, j), p * (PRg(j, nu, w) + sgn * I * PIg(j, nu, w)))


def T_norm_c(k):
    w, nu, p, j = OM, nu3, one, j10
    s, u = 1 / nu, nu / j
    return close(abs(Cz(nu, j, p)) ** 2 * (4 * j ** k * evP(s, u, w, FS)),
                 p ** 2 * nu ** 2 * (ev(s, u, w, NR) ** 2 + ev(s, u, w, NI) ** 2))


def T_bound(S):
    return abs(Cz(3, 10 ** 4, one)) <= S * 1 * 3 / mp.mpf(10) ** 8


f_ok0 = ([], [], [], Fr(0))
f_bad0 = ([(1, 0, 0, 0)], [], [], Fr(0))
f_cov = (M1, [], [], Fr(4, 9))
W = [  # (break, the true statement's test, the mutated statement's test), at the docstring's point
    ("famNu_cover", lambda: cover(famNu, 24, W0, W1), lambda: cover(famNu, 12, W0, W1)),
    ("loM_le", lambda: loM(U, m1) <= 0 ** 1, lambda: hiM(U, m1) <= 0 ** 1),
    ("le_hiM", lambda: 1 ** 1 <= hiM(U, m1), lambda: 1 ** 1 <= loM(U, m1)),
    ("ev_le_hiB", lambda: ev(1, 0, 0, M1) <= hiB(U, M1), lambda: ev(1, 0, 0, M1) <= loB(U, M1)),
    ("loB_le_ev", lambda: loB(U, M1) <= ev(0, 0, 0, M1), lambda: hiB(U, M1) <= ev(0, 0, 0, M1)),
    ("sq_le_sqB", lambda: 1 <= sqB(-1, 1), lambda: 1 <= sqLo(Fr(-1), Fr(1))),
    ("sqLo_le_sq", lambda: sqLo(Fr(-1), Fr(1)) <= 0, lambda: sqB(-1, 1) <= 0),
    ("loP_le_evP", lambda: posP(U, [M1]) and 0 <= loP(U, [M1]) <= evP(0, 0, 0, [M1]),
     lambda: posP(U, [M1]) and 0 <= loP(U, [M1]) and hiP(U, [M1]) <= evP(0, 0, 0, [M1])),
    ("evP_le_hiP", lambda: posP(U, [M1]) and 0 <= evP(1, 0, 0, [M1]) <= hiP(U, [M1]),
     lambda: posP(U, [M1]) and 0 <= evP(1, 0, 0, [M1]) and evP(1, 0, 0, [M1]) <= loP(U, [M1])),
    ("Fam.ok_sound", lambda: f_ok(f_ok0, U) and 0 <= 0, lambda: f_ok(f_ok0, U) and 0 < 0),
    ("Fam.bad_sound", lambda: f_bad(f_bad0, U) and 0 < 1, lambda: f_bad(f_bad0, U) and 0 + 1 < 1),
    ("Fam.cover_sound", lambda: cover(f_cov, 1, Fr(0), Fr(0)) and (not 1 <= Fr(1, 3) or 1 <= Fr(4, 9)),
     lambda: cover(f_cov, 1, Fr(0), Fr(0)) and 1 <= Fr(4, 9)),
    ("F2_zero", lambda: close(F2(M3(nu3, one), nu3, 2), mp.mpf(1) / 2), lambda: close(F2(M3(nu3, one), nu3, 2), 1)),
    ("Cg_zero_nu", lambda: T_cg_zero(mp.mpf(1) / 2), lambda: T_cg_zero(1)),
    ("T1_sum", lambda: close(T1(1, -1) + T1(1, 1), 1 - mp.mpf(1) / 2),
     lambda: close(T1(1, -1) + T1(1, 1), 1 - mp.mpf(1) / 4)),
    ("Cg_ab", lambda: T_cg_ab(False), lambda: T_cg_ab(True)),
    ("Pab_red", lambda: T_pab_red(64), lambda: T_pab_red(32)),
    ("Cg_mul", lambda: T_cg_mul(1), lambda: T_cg_mul(-1)),
    ("PRg_cast", lambda: PRg(3, 1, 0) == PRg(3, 1, 0), lambda: PRg(3, 1, 0) == PIg(3, 1, 0)),
    ("PIg_cast", lambda: PIg(3, 1, 0) == PIg(3, 1, 0), lambda: PIg(3, 1, 0) == PRg(3, 1, 0)),
    ("sq_norm_Qc", lambda: close(abs(Qc(0, 2, 3)) ** 2, 4 * 2 ** 4 * prodF(2, 3, 0)),
     lambda: close(abs(Qc(0, 2, 3)) ** 2, 4 * 2 ** 2 * prodF(2, 3, 0))),
    ("PR_scale", lambda: PRg(3, 2, 0) == 3 ** 3 * 2 ** 3 * ev(Fr(1, 2), Fr(2, 3), 0, NR),
     lambda: PRg(3, 2, 0) == 3 ** 3 * 2 ** 2 * ev(Fr(1, 2), Fr(2, 3), 0, NR)),
    ("PI_scale", lambda: PIg(3, 2, 1) == 3 ** 3 * 2 ** 3 * ev(Fr(1, 2), Fr(2, 3), 1, NI),
     lambda: PIg(3, 2, 1) == 3 ** 3 * 2 ** 2 * ev(Fr(1, 2), Fr(2, 3), 1, NI)),
    ("prod_scale", lambda: prodF(1, 3, 0) == 3 ** 10 * evP(Fr(1), Fr(1, 3), 0, FS),
     lambda: prodF(1, 3, 0) == 3 ** 9 * evP(Fr(1), Fr(1, 3), 0, FS)),
    ("evP_pos", lambda: not 2 < 1 or 0 < evP(Fr(1), Fr(1), 0, FS), lambda: 0 < evP(Fr(1), Fr(1), 0, FS)),
    ("norm_C_sq", lambda: T_norm_c(4), lambda: T_norm_c(3)),
    ("ω_ge", lambda: mp.mpf(38221) / 10000 <= OM, lambda: mp.mpf(38222) / 10000 <= OM),
    ("ω_le", lambda: OM <= mp.mpf(38222) / 10000, lambda: OM <= mp.mpf(38221) / 10000),
    ("C_zero_nu_le", lambda: T_bound(mp.mpf(11028) / 10000), lambda: T_bound(1)),
    ("hC_zero", lambda: T_bound(mp.mpf(11028) / 10000), lambda: T_bound(1)),
    ("boxCtl_bad", lambda: f_bad(famNu1, boxCtl), lambda: f_bad(famNu, boxCtl)),
]
false_at = []
for name, t_true, t_mut in W:
    holds = bool(t_true())
    mut_false = not (t_true() if MUT == "wit" else t_mut())
    if holds and mut_false:
        false_at.append(name)
    else:
        print("  %s: true statement %s, mutated statement %s" % (name, holds, "false" if mut_false else "true"))
verdict(4, len(false_at) == len(W), "%d of %d mutated statements false at their points, each true statement holding"
        % (len(false_at), len(W)))
print("ω = %s; PRg(3, 1, 0) = %s, PIg(3, 2, 1) = %s; ν = 3, j = 10⁴: j²|C|/ν = %s"
      % (mp.nstr(OM, 12), PRg(3, 1, 0), PIg(3, 2, 1), mp.nstr(abs(Cz(3, 10 ** 4, one)) * 10 ** 8 / 3, 10)))
print("FAIL:" if FAIL else "all parts pass", " ".join(map(str, FAIL)))
sys.exit(1 if FAIL else 0)
