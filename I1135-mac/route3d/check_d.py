"""Independent check of lean/DSS/Route3SupG.lean, Route3SupMinus.lean, Route3SupZero.lean, Route3SupPlus.lean and
Route3SupCtl.lean (#1135, FORMAL.md row 21, route 3's hC): §10.2's sups j²‖C‖ ≤ S|p|ν^d for the six families other
than the family ν of μ = ν, every natural ν ≥ 3 and j ≥ 2ν, at ω = 2π/1.64389375.

    python3 check_d.py [--mutate=defs|ident|S|K|wit]      (from this folder; exit 0 iff every part passes)

(1) C three ways per family at 40 digits, p = 1 and p = −2: from route3_bound.families (route3_cancel.tail(), sympy),
    from a transcription of the Lean definitions (near, far, single, Cg with the inputs M3; at 80 digits, since its
    terms of order 1/j cancel to order 1/j², diag_prec.py), and as
    p(P_R + iP_I)/(K₀·Pr) with the Lean files' P_R, P_I (parsed from them); and ‖C‖²·c₀j⁴∏F = p²ν^{2d}(n_R² + n_I²)
    with the families' lists (parsed).
(2) The sup of j²|C|/(|p|ν^d) from tail()'s rational functions alone: every integer j in [2ν, 4000], 200 values of j
    up to 10⁹ and j = ∞, for ν = 3..400, and a 401 × 601 grid of the region s ∈ [0, 1/3], u ∈ [0, 1/2]; each ≤ S.
(3) The Lean box checks mirrored in exact fractions: each family's n-grid passes (every row), its (n − 4)-grid fails
    first at the row its control names (the rows before pass), z1's 29 × 29 grid passes rows 0..27 and fails row 28,
    and each control box is bad with S′ and not with S.
(4) Each statement of review/MustFail1135zk.lean .. zo.lean is false at the point its docstring names, and the true
    statement holds there (or its hypotheses fail); the tested names are exactly the files' breaks.
Mutations: defs (ψ term doubled in the transcription; (1) must fail), ident (z1's P_R 60 → 61; (1) must fail), S (S′ in
place of S; (2) must fail), K (S′ in the mirror's n-grids; (3) must fail), wit (each mutated statement judged by its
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
LEAN = {g: open(os.path.join(ROOT, "lean", "DSS", "Route3Sup%s.lean" % g), encoding="utf-8").read()
        for g in ("G", "Minus", "Zero", "Plus", "Ctl")}
REVIEW = {s: open(os.path.join(ROOT, "lean", "review", "MustFail1135%s.lean" % s), encoding="utf-8").read()
          for s in ("zk", "zl", "zm", "zn", "zo")}
FAIL = []


def verdict(part, ok, msg):
    print("part %s: %s  %s" % (part, "PASS" if ok else "FAIL", msg))
    if not ok:
        FAIL.append(part)


# family: group, perturbation key, component k, μ − ν, d, c₀, K₀, Fam name, n, failing row of the (n − 4)-grid
FAMS = {
    "m2": ("Minus", "m", 2, -2, 1, 16, 128, "famM2", 28, 23),
    "m0": ("Minus", "m", 0, -2, 2, 4, 64, "famM0", 12, 0),
    "z1": ("Zero", "0", 1, 0, 2, 4, 64, "famZ1", 32, 28),
    "z0": ("Zero", "0", 0, 0, 2, 4, 64, "famZ0", 20, 14),
    "p2": ("Plus", "p", 2, 2, 1, 16, 128, "famP2", 16, 12),
    "p1": ("Plus", "p", 1, 2, 2, 4, 64, "famP1", 60, 56),
}


def lam_of(f, nu):
    """λ of the family: μ for k = 2, −1 for k = 1, 1 for k = 0"""
    g, pk, k, dl, *_ = FAMS[f]
    return nu + dl if k == 2 else (-1 if k == 1 else 1)


# ---------------------------------------------------------------- the Lean files' polynomials, lists and constants
def body(txt, name):
    m = re.search(r"\ndef %s \{R : Type\*\} \[CommRing R\] \(j nu w : R\) : R :=\n(.*?)\n\n" % name, txt, re.S)
    return "(" + m.group(1).replace("^", "**") + ")"


def rat(t):
    """'56383 / 100000' → Fraction"""
    a, b = t.split("/")
    return Fr(int(a), int(b))


POLY, LST, S, SP, CTL = {}, {}, {}, {}, {}
for f, (g, pk, k, dl, d, c0, K0, F, n, row) in FAMS.items():
    txt = LEAN[g]
    pr, pi = body(txt, "PR" + f), body(txt, "PI" + f)
    if MUT == "ident" and f == "z1":
        assert pr.count("+ 60 * j") == 1
        pr = pr.replace("+ 60 * j", "+ 61 * j")
    POLY[f] = (pr, pi)
    ft = re.search(r"\ndef %s : Fam where\n(.*?)\n\n" % F, txt, re.S).group(1)
    fd = {a: b for a, b in re.findall(r"(nR|nI|Fs|K) := (.*?)(?=\n  [a-zA-Z]+ :=|\Z)", ft, re.S)}
    LST[f] = (eval(fd["nR"]), eval(fd["nI"]), eval(fd["Fs"]))
    mK = re.fullmatch(r"(\d+) \* \((\d+ / \d+)\) \^ 2", fd["K"].strip())
    assert mK and int(mK.group(1)) == c0, (f, fd["K"])
    S[f] = rat(mK.group(2))
    mle = re.search(r"theorem C_%s_le .*?\n.*?≤ (\d+ / \d+) \* \|p\|" % f, txt)
    assert rat(mle.group(1)) == S[f], (f, mle.group(1))                 # the bound's S is the cover's S
    mc = re.search(r"def %sc : Fam := \{ %s with K := (\d+) \* \((\d+ / \d+)\) \^ 2 \}" % (F, F), LEAN["Ctl"])
    assert int(mc.group(1)) == c0
    SP[f] = rat(mc.group(2))
    mb = re.search(r"def box_%s : Box :=\n  ⟨1 / (\d+), 1 / \1, \1 / (\d+), \1 / \2, 38221 / 10000, 38222 / 10000⟩"
                   % f, LEAN["Ctl"])
    mr = re.search(r"theorem control_cover_%s : %s\.cover (\d+) .*?\n  cover_false_of_row %s \(a := (\d+)\)"
                   % (f, F, F), LEAN["Ctl"])
    assert int(mr.group(1)) == n - 4 and int(mr.group(2)) == row, (f, mr.groups())
    CTL[f] = (int(mb.group(1)), int(mb.group(2)))


def PR(f, j, nu, w):
    return eval(POLY[f][0], {"j": j, "nu": nu, "w": w})


def PI(f, j, nu, w):
    return eval(POLY[f][1], {"j": j, "nu": nu, "w": w})


def ev(s, u, w, P):
    return sum(c * s ** a * u ** b * w ** e for c, a, b, e in P)


def evP(s, u, w, Fs):
    out = 1
    for Fm in Fs:
        out *= ev(s, u, w, Fm)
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
    return [1, -1, mu], [-I, I, p], [0, 0, 1], (lambda m: m == 1)


def F2(M, nu, r):
    lam, d, g, ok = M
    return sum((d[a] * d[b] / 4 for a in range(3) for b in range(3)
                if ok(g[a] + g[b] + g[r]) and lam[a] + lam[b] == nu - lam[r]), mp.mpc(0))


def Cg(M, w, nu, k, J):
    """Cg M w nu id k J"""
    lam, d, g, ok = M
    kE = 2 if MUT == "defs" else 1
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
    return tot + single(w, nu, lam[k], kE, 1, F2(M, nu, k), d[k], J)


def Pr(w, nu, lr, J):
    return ((J + al(w, nu)) * (J + be(w, nu)) * (J + (al(w, lr) - 1)) * (J + (be(w, lr) - 1))
            * (J + (be(w, lr) - 2)))


def PF(w, nu, lr, j):
    return (((2 * j + 1) ** 2 + (nu * w) ** 2) * ((2 * j + 2) ** 2 + (nu * w) ** 2) * ((2 * j - 1) ** 2 + (lr * w) ** 2)
            * ((2 * j) ** 2 + (lr * w) ** 2) * ((2 * j - 2) ** 2 + (lr * w) ** 2))


def NP(J, b, c, d, e, t):
    return (-(e / 8) * (J * (J + b) * (J + (c - 1)) * (J + (d - 2)) + (J + 1) * (J + (c - 1)) * (J + (d - 1))
                        * (J + (d - 2)))
            - e * t / 16 * (J * (J - 1) * (J + b) + J * (J + 1) * (J + (d - 2))))


def Cf(f, nu, j, p, w=None):
    """the family f's coefficient Cg (M3 (ν + δ) p) ω ν id k j from the transcription"""
    g, pk, k, dl, *_ = FAMS[f]
    nu, j = mp.mpf(nu), mp.mpf(j)
    return Cg(M3(nu + dl, p), OM if w is None else w, nu, k, j)


def close(x, y, tol=mp.mpf(10) ** -30):
    return abs(x - y) <= tol * max(1, abs(x), abs(y))


# ---------------------------------------------------------------- (1) the identity, three ways
t0 = time.time()
TAIL = {}
for pk in ("m", "0", "p"):
    TAIL[pk] = RB.families(pk)
s_, u_, w_ = RB.s_, RB.u_, RC.w
PHI = {}
for f, (g, pk, k, dl, d, *_) in FAMS.items():
    key = RC.nu + dl if k == 2 else sp.Integer(-1 if k == 1 else 1)
    num, den, dd = TAIL[pk][key]
    assert dd == d, (f, dd, d)
    PHI[f] = (num, den)
print("families('m'), ('0'), ('p') in %.1f s; their labels: %s" % (time.time() - t0,
                                                                  {pk: sorted(map(str, v)) for pk, v in TAIL.items()}))
PHI_MP = {f: sp.lambdify((s_, u_, w_), nd[0] / nd[1], "mpmath") for f, nd in PHI.items()}

worst = {f: {"defs": 0, "poly": 0, "norm": 0} for f in FAMS}
npts = 0
for f, (g, pk, k, dl, d, c0, K0, *_) in FAMS.items():
    nR, nI, Fs = LST[f]
    for nu in (3, 4, 5, 8, 11, 30, 101):
        for j in sorted({2 * nu, 2 * nu + 1, 3 * nu + 2, 50 * nu, 10 ** 4, 10 ** 7}):
            for p in (mp.mpf(1), mp.mpf(-2)):
                N, J = mp.mpf(nu), mp.mpf(j)
                ct = p * PHI_MP[f](1 / N, N / J, OM) * N ** d / J ** 2
                with mp.workdps(80):                    # its O(1/j) terms cancel: 11 of 40 digits lost at j = 10⁷
                    cd = +Cf(f, nu, j, p, w=2 * mp.pi / mp.mpf("1.64389375"))
                cp = p * (PR(f, J, N, OM) + I * PI(f, J, N, OM)) / (K0 * Pr(OM, N, lam_of(f, N), J))
                s, u = 1 / N, N / J
                lhs = abs(ct) ** 2 * c0 * J ** 4 * evP(s, u, OM, Fs)
                rhs = p ** 2 * N ** (2 * d) * (ev(s, u, OM, nR) ** 2 + ev(s, u, OM, nI) ** 2)
                worst[f]["defs"] = max(worst[f]["defs"], abs(cd - ct) / abs(ct))
                worst[f]["poly"] = max(worst[f]["poly"], abs(cp - ct) / abs(ct))
                worst[f]["norm"] = max(worst[f]["norm"], abs(lhs - rhs) / abs(rhs))
                npts += 1
ok1 = all(v < mp.mpf(10) ** -30 for wf in worst.values() for v in wf.values())
verdict(1, ok1, "%d points; largest relative differences to tail() (transcription, p(P_R + iP_I)/(K₀Pr), norm "
        "identity), bound 1e-30: %s" % (npts, "; ".join("%s %s %s %s" % (f, mp.nstr(w["defs"], 3),
                                                                         mp.nstr(w["poly"], 3), mp.nstr(w["norm"], 3))
                                                        for f, w in worst.items())))

# ---------------------------------------------------------------- (2) the sups, from tail() alone
t0 = time.time()
om = float(OM)
SUPS = {}
ok2 = True
for f in FAMS:
    phi_np = sp.lambdify((s_, u_, w_), PHI[f][0] / PHI[f][1], "numpy")
    S_CHECK = float(SP[f] if MUT == "S" else S[f])
    best = (0.0, None, None)
    for nu in range(3, 401):
        js = np.concatenate([np.arange(2 * nu, max(4001, 2 * nu + 1), dtype=float), np.geomspace(4001.0, 1e9, 200)])
        u = np.concatenate([nu / js, [0.0]])
        r = np.abs(phi_np(np.full_like(u, 1.0 / nu), u, om))
        kk = int(np.argmax(r))
        if r[kk] > best[0]:
            best = (float(r[kk]), nu, "inf" if kk == len(u) - 1 else "%.6g" % js[kk])
    sg, ug = np.meshgrid(np.linspace(0, 1 / 3, 401), np.linspace(0, 0.5, 601), indexing="ij")
    rg = np.abs(phi_np(sg, ug, om))
    kg = np.unravel_index(int(np.argmax(rg)), rg.shape)
    reg = (float(rg[kg]), float(sg[kg]), float(ug[kg]))
    SUPS[f] = (best, reg)
    ok2 = ok2 and best[0] <= S_CHECK and reg[0] <= S_CHECK
    print("  %s: max over ν = 3..400 %.7f at ν = %d, j = %s; region max %.7f at s = %.5f, u = %.5f; S %s"
          % (f, best[0], best[1], best[2], reg[0], reg[1], reg[2], S_CHECK))
verdict(2, ok2, "every family's scan ≤ its S (%.1f s)" % (time.time() - t0))

# ---------------------------------------------------------------- (3) the Lean box checks in exact fractions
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
    for Fm in Fs:
        out *= loB(B, Fm)
    return out


def hiP(B, Fs):
    out = Fr(1)
    for Fm in Fs:
        out *= hiB(B, Fm)
    return out


def posP(B, Fs):
    return all(loB(B, Fm) >= 0 for Fm in Fs)


def sqB(lo, hi):
    return max(lo ** 2, hi ** 2)


def sqLo(lo, hi):
    return lo ** 2 if lo >= 0 else hi ** 2 if hi <= 0 else Fr(0)


def f_ok(fm, B):
    nR, nI, Fs, K = fm
    return K >= 0 and posP(B, Fs) and sqB(loB(B, nR), hiB(B, nR)) + sqB(loB(B, nI), hiB(B, nI)) <= K * loP(B, Fs)


def f_bad(fm, B):
    nR, nI, Fs, K = fm
    return K >= 0 and posP(B, Fs) and K * hiP(B, Fs) < sqLo(loB(B, nR), hiB(B, nR)) + sqLo(loB(B, nI), hiB(B, nI))


def grid(n, w0, w1, a, c):
    return (Fr(a, 3 * n), Fr(a + 1, 3 * n), Fr(c, 2 * n), Fr(c + 1, 2 * n), w0, w1)


ROWC = {}


def row(fm, n, a):
    key = (id(fm), n, a)
    if key not in ROWC:
        ROWC[key] = all(f_ok(fm, grid(n, W0, W1, a, c)) for c in range(n + 1))
    return ROWC[key]


def cover(fm, n):
    return all(row(fm, n, a) for a in range(n + 1))


def first_bad_row(fm, n):
    return next((a for a in range(n + 1) if not row(fm, n, a)), None)


t0 = time.time()
FM, FMC, BOX = {}, {}, {}
msgs, ok3 = [], True
for f, (g, pk, k, dl, d, c0, K0, F, n, rw) in FAMS.items():
    nR, nI, Fs = LST[f]
    FM[f] = (nR, nI, Fs, c0 * (SP[f] if MUT == "K" else S[f]) ** 2)
    FMC[f] = (nR, nI, Fs, c0 * SP[f] ** 2)
    nu, j = CTL[f]
    BOX[f] = (Fr(1, nu), Fr(1, nu), Fr(nu, j), Fr(nu, j), W0, W1)
    cn = cover(FM[f], n)
    fb = first_bad_row(FM[f], n - 4)
    b1, b0 = f_bad(FMC[f], BOX[f]), f_bad(FM[f], BOX[f])
    good = cn and fb == rw and b1 and not b0
    ok3 = ok3 and good
    msgs.append("%s: %d-grid %s, (n − 4)-grid first failing row %s (expected %d), bad with S′ %s, with S %s"
                % (f, n, "passes" if cn else "FAILS", fb, rw, b1, b0))
z28 = first_bad_row(FM["z1"], 28)
ok3 = ok3 and z28 == 28
for m in msgs:
    print("  " + m)
verdict(3, ok3, "z1's 29 × 29 grid: first failing row %s (28 required) (%.1f s)" % (z28, time.time() - t0))

# ---------------------------------------------------------------- (4) the MustFail statements' points
one, nu3, j10 = mp.mpf(1), mp.mpf(3), mp.mpf(10)


def lean_rhs(txt):
    """a Lean sum of applications `f a b (c d) ...` as a Python expression"""
    terms = []
    for t in re.split(r" \+ (?![^()]*\))", " ".join(txt.split())):
        toks, depth, cur = [], 0, ""
        for ch in t.strip() + " ":
            if ch == " " and depth == 0:
                if cur:
                    toks.append(cur)
                cur = ""
                continue
            depth += (ch == "(") - (ch == ")")
            cur += ch
        terms.append("%s(%s)" % (toks[0], ", ".join(toks[1:])))
    return " + ".join(terms)


def cg_rhs(src, name):
    m = re.search(r"theorem %s \(w nu : ℝ\) \(p J : ℂ\) :\n    Cg .*? id \d J = (.*?) := by" % name, src, re.S)
    return lean_rhs(m.group(1))


def T_cg(f, rhs):
    g, pk, k, dl, *_ = FAMS[f]
    env = {"near": near, "far": far, "single": single, "w": OM, "nu": nu3, "p": one, "J": j10, "I": I}
    return close(Cf(f, 3, 10, one), eval(rhs, env))


def T_f2(f, sgn):
    g, pk, k, dl, *_ = FAMS[f]
    val = {"m2": -one / 4, "p2": -one / 4, "m0": -I / 2, "z1": -I / 2, "z0": I / 2, "p1": I / 2}[f]
    return close(F2(M3(nu3 + dl, one), nu3, k), sgn * val)


def T_cg_mul(f, sgn):
    g, pk, k, dl, d, c0, K0, *_ = FAMS[f]
    return close(K0 * Cf(f, 3, 10, one) * Pr(OM, nu3, lam_of(f, nu3), j10),
                 one * (PR(f, j10, nu3, OM) + sgn * I * PI(f, j10, nu3, OM)))


def T_scale(f, P, pw, nu, j, w):
    d = FAMS[f][4]
    lst = LST[f][0 if P is PR else 1]
    return P(f, Fr(j), Fr(nu), Fr(w)) == Fr(j) ** pw * Fr(nu) ** d * ev(Fr(1, nu), Fr(nu, j), Fr(w), lst)


def T_prod(f, pw):
    return PF(0, 1, lam_of(f, 1), Fr(3)) == Fr(3) ** pw * evP(Fr(1), Fr(1, 3), 0, LST[f][2])


def T_norm(f, pw):
    d, c0 = FAMS[f][4], FAMS[f][5]
    nR, nI, Fs = LST[f]
    s, u = 1 / nu3, nu3 / j10
    return close(abs(Cf(f, 3, 10, one)) ** 2 * (c0 * j10 ** pw * evP(s, u, OM, Fs)),
                 nu3 ** (2 * d) * (ev(s, u, OM, nR) ** 2 + ev(s, u, OM, nI) ** 2))


def T_bound(f, Sv):
    nu, j = CTL[f]
    d = FAMS[f][4]
    return abs(Cf(f, nu, j, one)) <= mp.mpf(Sv.numerator) / Sv.denominator * mp.mpf(nu) ** d / mp.mpf(j) ** 2


TAILC = {"Minus": Fr(284492, 10000), "Zero": Fr(568735, 10000), "Plus": Fr(4766110)}
for g, c in TAILC.items():
    t = re.search(r"theorem tail_split_\w+_WC .*?\n    ‖dR .*?‖ ≤ (.*?) \* \|p\|", LEAN[g]).group(1)
    assert (rat(t) if "/" in t else Fr(int(t))) == c, (g, t)

W = []  # (break, the true statement's test, the mutated statement's test), at the docstring's point
U3 = (0, 1, 0, 0, 0, 0)
W += [
    ("cover_of_rows", lambda: not all(row(FM["z1"], 28, a) for a in range(29)) or cover(FM["z1"], 28),
     lambda: not all(row(FM["z1"], 28, a) for a in range(28)) or cover(FM["z1"], 28)),
    ("near_mul", lambda: close(near(0, 1, 0, 0, 0, 1, 1, 1, mp.mpf(3)) * Pr(0, 1, 0, mp.mpf(3)),
                               NP(mp.mpf(3), be(0, 1), al(0, 0), be(0, 0), 1, T1(0, 0) + T1(0, 0))),
     lambda: close(near(0, 1, 0, 0, 0, 1, 1, 1, mp.mpf(3)) * Pr(0, 1, 0, mp.mpf(3)),
                   NP(mp.mpf(3), be(0, 1), al(0, 0), be(0, 0), 2, T1(0, 0) + T1(0, 0)))),
    ("far_mul", lambda: close(far(0, 1, 1, 1, 1, mp.mpf(3)) * Pr(0, 1, 0, mp.mpf(3)),
                              -one / 8 * ((3 + (al(0, 0) - 1)) * (3 + (be(0, 0) - 1)) * (3 + (be(0, 0) - 2)))),
     lambda: close(far(0, 1, 1, 1, 1, mp.mpf(3)) * Pr(0, 1, 0, mp.mpf(3)),
                   -one / 4 * ((3 + (al(0, 0) - 1)) * (3 + (be(0, 0) - 1)) * (3 + (be(0, 0) - 2))))),
    ("single_mul", lambda: close(single(1, 1, 0, 1, 1, 1, 1, mp.mpf(3)) * Pr(1, 1, 0, mp.mpf(3)),
                                 one / 2 * ((6 + al(1, 1) + be(1, 0)) * ((3 + (al(1, 0) - 1)) * (3 + (be(1, 0) - 1))
                                                                         * (3 + (be(1, 0) - 2))))),
     lambda: close(single(1, 1, 0, 1, 1, 1, 1, mp.mpf(3)) * Pr(1, 1, 0, mp.mpf(3)),
                   one / 4 * ((6 + al(1, 1) + be(1, 0)) * ((3 + (al(1, 0) - 1)) * (3 + (be(1, 0) - 1))
                                                           * (3 + (be(1, 0) - 2)))))),
    ("sq_norm_Pr", lambda: close(abs(Pr(0, 0, 0, mp.mpf(3))) ** 2, PF(0, 0, 0, mp.mpf(3)) / 1024),
     lambda: close(abs(Pr(0, 0, 0, mp.mpf(3))) ** 2, PF(0, 0, 0, mp.mpf(3)) / 512)),
    ("PF_pos", lambda: not 2 < 1 or 0 < PF(0, 0, 0, 1), lambda: not 0 < 1 or 0 < PF(0, 0, 0, 1)),
    # K₀ = 2, C = Q = 1, p = 2, P_R = 1, P_I = 0: the hypothesis 2·1 = 2·1 holds
    ("norm_id", lambda: not 2 * 1 == 2 * (1 + 0) or 2 ** 2 * (1 * 1) == 2 ** 2 * (1 + 0),
     lambda: not 2 * 1 == 2 * (1 + 0) or 2 * (1 * 1) == 2 ** 2 * (1 + 0)),
    # C = 0, p = −1, ν = j = c₀ = S = E = 1, N = 0, d = 1: hid 0 = 0 and hN 0 ≤ 1 hold
    ("bound_of", lambda: 0 <= 1 * abs(-1) * 1 / 1, lambda: 0 <= 1 * (-1) * 1 / 1),
    ("cover_false_of_row", lambda: row(FM["p2"], 12, 12) or not cover(FM["p2"], 12),
     lambda: row(FM["p2"], 12, 12) or cover(FM["p2"], 12)),
]
for f in FAMS:
    W.append(("box_%s_bad" % f, (lambda f=f: f_bad(FMC[f], BOX[f])), (lambda f=f: not f_bad(FMC[f], BOX[f]))))
for f, (g, pk, k, dl, d, c0, K0, F, n, rw) in FAMS.items():
    for a in range(n + 1):
        W.append(("%s_row%d" % (F, a), (lambda f=f, n=n, a=a: row(FM[f], n, a)),
                  (lambda f=f, n=n, a=a: not row(FM[f], n, a))))
    src = REVIEW["zk" if g == "Minus" else "zl"]
    W += [
        ("%s_cover" % F, (lambda f=f, n=n: cover(FM[f], n)), (lambda f=f, n=n: cover(FM[f], n - 4))),
        ("F2_%s" % f, (lambda f=f: T_f2(f, 1)), (lambda f=f: T_f2(f, -1))),
        ("Cg_%s" % f, (lambda f=f, g=g: T_cg(f, cg_rhs(LEAN[g], "Cg_%s" % f))),
         (lambda f=f, src=src: T_cg(f, cg_rhs(src, "wrong_Cg_%s" % f)))),
        ("Cg_mul_%s" % f, (lambda f=f: T_cg_mul(f, 1)), (lambda f=f: T_cg_mul(f, -1))),
        ("PR%s_cast" % f, (lambda f=f: PR(f, Fr(3), Fr(1), Fr(0)) == PR(f, Fr(3), Fr(1), Fr(0))),
         (lambda f=f: PR(f, Fr(3), Fr(1), Fr(0)) == PI(f, Fr(3), Fr(1), Fr(0)))),
        ("PI%s_cast" % f, (lambda f=f: PI(f, Fr(3), Fr(1), Fr(0)) == PI(f, Fr(3), Fr(1), Fr(0))),
         (lambda f=f: PI(f, Fr(3), Fr(1), Fr(0)) == PR(f, Fr(3), Fr(1), Fr(0)))),
        ("PR%s_scale" % f, (lambda f=f: T_scale(f, PR, 3, 2, 3, 0)), (lambda f=f: T_scale(f, PR, 4, 2, 3, 0))),
        ("PI%s_scale" % f, (lambda f=f: T_scale(f, PI, 3, 2, 3, 1)), (lambda f=f: T_scale(f, PI, 4, 2, 3, 1))),
        ("prod_scale_%s" % f, (lambda f=f: T_prod(f, 10)), (lambda f=f: T_prod(f, 9))),
        ("evP_pos_%s" % f, (lambda f=f: not 2 < 1 or 0 < evP(Fr(1), Fr(1), 0, LST[f][2])),
         (lambda f=f: not 0 < 1 or 0 < evP(Fr(1), Fr(1), 0, LST[f][2]))),
        ("norm_C_sq_%s" % f, (lambda f=f: T_norm(f, 4)), (lambda f=f: T_norm(f, 3))),
        ("C_%s_le" % f, (lambda f=f: T_bound(f, S[f])), (lambda f=f: T_bound(f, SP[f]))),
    ]
for g, fi in (("minus", "m0"), ("zero", "z1"), ("plus", "p1")):
    W += [("hC_%s_all" % g, (lambda f=fi: T_bound(f, S[f])), (lambda f=fi: T_bound(f, SP[f]))),
          # ν = 3, j = 10, p = −1: the right side T|p|ν/j² is ≥ 0 and Tpν/j² < 0 ≤ ‖ΔR_j‖
          ("tail_split_%s_WC" % g, (lambda c=TAILC[g.capitalize()]: c * abs(-1) * 3 / 100 >= 0),
           (lambda c=TAILC[g.capitalize()]: c * (-1) * 3 / 100 >= 0))]

names = sorted(n for s in REVIEW.values() for n in re.findall(r"theorem wrong_(\S+)", s))
listed = sorted(n for n, *_ in W)
false_at = []
for name, t_true, t_mut in W:
    holds = bool(t_true())
    mut_false = not (t_true() if MUT == "wit" else t_mut())
    if holds and mut_false:
        false_at.append(name)
    else:
        print("  %s: true statement %s, mutated statement %s" % (name, holds, "false" if mut_false else "true"))
same = names == listed
verdict(4, len(false_at) == len(W) and same,
        "%d of %d mutated statements false at their points, each true statement holding; tested names = the files' "
        "%d breaks: %s" % (len(false_at), len(W), len(names), same))
print("ω = %s; S′ controls j²|C|/ν^d: %s" % (mp.nstr(OM, 12), ", ".join(
    "%s %s" % (f, mp.nstr(abs(Cf(f, *CTL[f], one)) * mp.mpf(CTL[f][1]) ** 2 / mp.mpf(CTL[f][0]) ** FAMS[f][4], 8))
    for f in FAMS)))
print("FAIL:" if FAIL else "all parts pass", " ".join(map(str, FAIL)))
sys.exit(1 if FAIL else 0)
