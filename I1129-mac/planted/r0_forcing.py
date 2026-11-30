"""#1129, t5's item 3: the C(N, l) cancellation in A_1's forcing and in the split inverse, at D 1e3 (criteria in
../README.md, written 14:59 UTC and amended 15:26 UTC, before any run).
    r0_forcing.py REF.npz STATE.npz MOBDIR CMP.json [--imax=199] [--out=OUT.json] [--mutate=u]
REF.npz is ampl.py's 641-bit series to K >= N + imax (Moebius a = 1); STATE.npz gives Delta (omega = 2 pi/Delta at
REF's digits, as ampl.py formed it); MOBDIR holds mobius_mp.py (the d/dtheta matrices); CMP.json is ampl.py cmp of the
213-bit run against REF (the reference's error for the trust cut).
Every quantity is exact: the series' decimal strings are read as dyadic integers y 2^P (P = 1100 bits; |y| >= 2^-459
keeps all 641 bits), omega and the matrices as their 641-bit binary values, and the residuals R^e[k] of mobius_mp's
five order-k equations at A_0 (every order >= N set to 0, c's included) are formed by exact integer polynomial products
(python-flint fmpz_poly), per theta node:
  X:   om De X_k - (n-1) X_k - [q X]_k - q_k,   q = ([UU] + [z VV])/2 - [c UV]
  G:   G_k + [G X]_k + (n-1) [c X]_k
  C:   sum_{i<=2} h_i (k-i+1) c_{k+1-i} + G_k/2
  A+B: 2[h(c-1) U_t]_k + 2[(hc - e) V_t]_k + om Do (U + zV)_k - [G(U+V)]_k + [zV]_k - (n-1)[cU]_k
  A:   -2[h (U_t - c V_t)]_k + om Do U_k - [G V]_k
F^e_i = 2^-N sum_{l<=i+1} (-1)^l C(N,l) R^e[N+i-l]; b_j = 2^-N sum_{l<=j} (-1)^l C(N,l) y_{N+j-l} (y the 641-bit series
past N). Digits lost = log10(max_theta sum_l |C R| / max_theta |sum_l (-1)^l C R|). Digits kept at B bits: the inputs (R
or y, and C(N,l)) rounded to B significant bits, -log10(max_theta |F_B - F| / max_theta |F|).
Check (must PASS): max_theta |R^e[k]| <= 1e-100 (k+2) max_{fields, theta} |y_{k+1}| at k = N-3, N-2, every e.
--mutate=u (U_{N-3} times 1 + 1e-30) must FAIL it; under --mutate the script stops after the check, exit 0 iff the
check FAILED. Otherwise exit 0 iff the check PASSED."""
import sys
import json
import math
import time
from decimal import Decimal
from fractions import Fraction

import numpy as np
import mpmath as mp
from flint import fmpz_poly

P = 1100
FIELDS = ("U", "V", "X", "c", "G")
EQS = ("X", "G", "C", "A+B", "A")
L10_2 = math.log10(2)


def opt(name, default=None):
    v = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--" + name + "=")]
    return v[0] if v else default


def fix(s, mul=None):
    """round(y 2^P) of the decimal string s (times the Fraction mul), exactly"""
    num, den = Decimal(s).as_integer_ratio()
    if mul is not None:
        num, den = num * mul.numerator, den * mul.denominator
    return (2 * num * (1 << P) + den) // (2 * den)


def dyadic(x):
    """(m, e) with x = m 2^e exactly, x an mpf"""
    s, m, e, _ = x._mpf_ if x != 0 else (0, 0, 0, 0)
    return (-m if s else m), e


def log10_abs(v, T):
    """log10 |v / 2^T| for an integer v"""
    return math.log10(abs(int(v))) - T * L10_2 if v else -math.inf


def coeffs(p, L):
    c = [int(x) for x in p.coeffs()]
    return (c + [0] * L)[:L]


def round_bits(v, b):
    """v rounded to b significant bits (integers)"""
    v = int(v)
    s = abs(v).bit_length() - b
    if s <= 0:
        return v
    return ((v >> (s - 1)) + 1) >> 1 << s if v > 0 else -((((-v) >> (s - 1)) + 1) >> 1 << s)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    refp, statep, mobdir, cmpp = args
    imax = int(opt("imax", "199"))
    mut = opt("mutate")
    assert mut in (None, "u"), "--mutate=u"
    t0 = time.time()
    ref = np.load(refp)
    dps, K, a, D = int(ref["dps"]), int(ref["K"]), float(ref["a"]), float(ref["D"])
    n = D - 2
    N = int(round(n / 2))
    assert a == 1.0 and n == int(n) and 2 * N == n, (a, n)
    assert K >= N + imax, (K, N, imax)
    M = ref["U"].shape[1]
    L = N + imax + 1
    # omega and the d/dtheta matrices as ampl.py / profile_s formed them (641-bit binary values, taken as exact)
    mp.mp.dps = dps
    sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/solver/factored_s")
    sys.path.insert(0, mobdir)
    from profile_s import load_state, two_pi_of
    import mobius_mp
    _, _, Dl = load_state(statep)
    om = two_pi_of("exact") / (mp.mpf(Dl) + mp.mpf("0"))
    assert mp.mp.prec == int(ref["prec"]), (mp.mp.prec, int(ref["prec"]))
    Do, De = mobius_mp.dmat_odd_mp(M), mobius_mp.dmat_even_mp(M)

    def odmat(Dm):
        ent = [[dyadic(om * Dm[i, j]) for j in range(M)] for i in range(M)]
        E = min(e for row in ent for m, e in row if m)
        return [[m << (e - E) if m else 0 for m, e in row] for row in ent], E

    ODo, Eo = odmat(Do)
    ODe, Ee = odmat(De)
    # the series as dyadic integers y 2^P, orders 0..N+imax
    mulU = Fraction(10 ** 30 + 1, 10 ** 30) if mut == "u" else None
    Y = {}
    for nm in FIELDS:
        Y[nm] = [[fix(s, mulU if (nm == "U" and k == N - 3) else None) for s in ref[nm][k]] for k in range(L)]
    print(f"REF {refp}: D {D:g} N {N} M {M} a {a:g} prec {int(ref['prec'])} K {K}; read in {time.time() - t0:.0f} s"
          + (" (--mutate=u: U_{N-3} times 1 + 1e-30)" if mut else ""), flush=True)
    # scale(k) for the check, from the unmutated 641-bit series
    sc = {k: math.log10(k + 2) + max(float(abs(Decimal(s)).log10()) for nm in FIELDS for s in ref[nm][k + 1])
          for k in (N - 3, N - 2)}  # log10 scale(k)

    z = [1] + [2 * (-1) ** j for j in range(1, L)]
    zp = fmpz_poly(z)
    h2, e2 = fmpz_poly([1, 0, -1]), fmpz_poly([1, -2, 1])  # 2h, 2e at a = 1
    ks = list(range(N - 3, N + imax + 1))
    TX = max(4 * P + 1, P - Ee)
    TAB = max(2 * P + 1, P - Eo)
    T = {"X": TX, "G": 2 * P, "C": P + 1, "A+B": TAB, "A": TAB}
    R = {e: {k: [0] * M for k in ks} for e in EQS}
    zV_all, U_all, X_all = {}, {}, {}
    for i in range(M):
        A0 = {nm: [Y[nm][k][i] for k in range(N)] for nm in FIELDS}
        Up, Vp, Xp, cp, Gp = (fmpz_poly(A0[nm]) for nm in FIELDS)  # FIELDS order: U, V, X, c, G
        dUp = fmpz_poly([(k + 1) * A0["U"][k + 1] for k in range(N - 1)])
        dVp = fmpz_poly([(k + 1) * A0["V"][k + 1] for k in range(N - 1)])
        cm1 = fmpz_poly([A0["c"][0] - (1 << P)] + A0["c"][1:])
        UU, VV, UV = Up * Up, Vp * Vp, Up * Vp
        zVV = zp * VV
        cUV = cp * UV
        q = (UU + zVV) * (1 << P) - 2 * cUV  # scale 2^(3P+1)
        qX = q * Xp  # 2^(4P+1)
        GX, cX = Gp * Xp, cp * Xp  # 2^(2P)
        hc1 = h2 * cm1  # h (c - 1) at 2^(P+1)
        hce = h2 * cp - e2 * (1 << P)  # (h c - e) at 2^(P+1)
        t1 = 2 * (hc1 * dUp + hce * dVp)  # 2^(2P+1)
        zV = zp * Vp  # 2^P
        GU, GV, cU = Gp * Up, Gp * Vp, cp * Up  # 2^(2P)
        hw = h2 * (dUp * (1 << P) - cp * dVp)  # h (U_t - c V_t) at 2^(2P+1)
        c_q, c_qX = coeffs(q, L), coeffs(qX, L)
        c_GX, c_cX = coeffs(GX, L), coeffs(cX, L)
        c_t1, c_zV = coeffs(t1, L), coeffs(zV, L)
        c_GU, c_GV, c_cU, c_hw = coeffs(GU, L), coeffs(GV, L), coeffs(cU, L), coeffs(hw, L)
        cc = A0["c"] + [0] * (L + 2)
        GG = A0["G"] + [0] * L
        for k in ks:
            R["X"][k][i] = (-(c_qX[k] + (c_q[k] << P))) << (TX - 4 * P - 1)
            R["G"][k][i] = (GG[k] << P) + c_GX[k] + (N * 2 - 1) * c_cX[k]
            R["C"][k][i] = sum(hh * (k - j + 1) * cc[k + 1 - j] for j, hh in ((0, 1), (2, -1))) + GG[k]
            R["A+B"][k][i] = (c_t1[k] - 2 * (c_GU[k] + c_GV[k]) + (c_zV[k] << (P + 1))
                              - 2 * (N * 2 - 1) * c_cU[k]) << (TAB - 2 * P - 1)
            R["A"][k][i] = (-2 * c_hw[k] - 2 * c_GV[k]) << (TAB - 2 * P - 1)
        for k in ks:
            zV_all.setdefault(k, [0] * M)[i] = c_zV[k]
            U_all.setdefault(k, [0] * M)[i] = A0["U"][k] if k < N else 0
            X_all.setdefault(k, [0] * M)[i] = A0["X"][k] if k < N else 0
    # linear terms: om Do (U + zV)_k, om Do U_k, om De X_k - (n-1) X_k (exact, scale 2^(P - E))
    for k in ks:
        w = [U_all[k][j] + zV_all[k][j] for j in range(M)]
        for i in range(M):
            lo = sum(ODo[i][j] * w[j] for j in range(M))
            R["A+B"][k][i] += lo << (TAB - (P - Eo))
            if k < N:
                lu = sum(ODo[i][j] * U_all[k][j] for j in range(M))
                R["A"][k][i] += lu << (TAB - (P - Eo))
                lx = sum(ODe[i][j] * X_all[k][j] for j in range(M))
                R["X"][k][i] += (lx << (TX - (P - Ee))) - ((N * 2 - 1) * X_all[k][i] << (TX - P))
    print(f"residuals formed in {time.time() - t0:.0f} s (scales 2^-{TX} X, 2^-{2 * P} G, 2^-{P + 1} C, "
          f"2^-{TAB} A+B and A)", flush=True)
    # the check at N-3, N-2
    ok, worst = True, -math.inf
    for k in (N - 3, N - 2):
        row = []
        for e in EQS:
            r = max(log10_abs(v, T[e]) for v in R[e][k]) - sc[k]
            worst = max(worst, r)
            ok &= r <= -100
            row.append(f"{e} 1e{r:.1f}")
        print(f"check k {k}: max|R|/scale: " + ", ".join(row), flush=True)
    print(f"check (R <= 1e-100 scale at N-3, N-2): {'PASS' if ok else 'FAIL'} (worst 1e{worst:.1f})", flush=True)
    if mut:
        print("control --mutate=u:", "fired (the check FAILED, as required)" if not ok else "DID NOT FIRE", flush=True)
        sys.exit(0 if not ok else 1)
    for k in (N - 1, N, N + 1, N + 2, N + 10, N + 50, N + 100, N + imax):
        print(f"R at order {k}: " + ", ".join(f"{e} 1e{max(log10_abs(v, T[e]) for v in R[e][k]):.1f}" for e in EQS),
              flush=True)
    # the trust cut: the 641-bit reference's own error
    cj = json.load(open(cmpp))
    assert cj["ref_prec"] == int(ref["prec"]) and cj["lo_prec"] == 213, (cj["ref_prec"], cj["lo_prec"])
    rel_lt = max(max(cj["rel"][nm][:N]) for nm in FIELDS)
    rel_ge = max(max(cj["rel"][nm][N:]) for nm in FIELDS)
    eps_ref = math.log10(rel_lt) - (int(ref["prec"]) - 213) * L10_2
    eps_ref_ge = math.log10(rel_ge) - (int(ref["prec"]) - 213) * L10_2
    print(f"reference error: rel 213 vs 641 largest over orders < N {rel_lt:.3e}, over N..{cj['K']} {rel_ge:.3e}; "
          f"641-bit error 1e{eps_ref:.1f} (orders < N), 1e{eps_ref_ge:.1f} (orders >= N); trusted if lost + "
          f"{eps_ref:.1f} <= -6, i.e. lost <= {-6 - eps_ref:.1f}", flush=True)
    C = [math.comb(N, l) for l in range(imax + 2)]
    sgnC = fmpz_poly([(-1) ** l * c for l, c in enumerate(C)])
    absC = fmpz_poly(C)
    Cb = {b: fmpz_poly([(-1) ** l * round_bits(c, b) for l, c in enumerate(C)]) for b in (213, 106)}

    def cancel(rows, off, n_out, eps_in):
        """rows[m][theta], m = 0..; out[i] = sum_l (-1)^l C(N,l) rows[off + i - l]: digits lost, kept at 213, 106"""
        res = []
        tot = {b: [] for b in (213, 106)}
        F = [None] * M
        A = [None] * M
        Fb = {b: [None] * M for b in (213, 106)}
        for th in range(M):
            r = fmpz_poly([rows[m][th] for m in range(len(rows))])
            ra = fmpz_poly([abs(rows[m][th]) for m in range(len(rows))])
            F[th] = coeffs(sgnC * r, off + n_out)
            A[th] = coeffs(absC * ra, off + n_out)
            for b in (213, 106):
                rb = fmpz_poly([round_bits(rows[m][th], b) for m in range(len(rows))])
                Fb[b][th] = coeffs(Cb[b] * rb, off + n_out)
        for i in range(n_out):
            ii = off + i
            fm = max(abs(F[th][ii]) for th in range(M))
            am = max(A[th][ii] for th in range(M))
            lost = math.log10(am) - math.log10(fm) if fm else math.inf
            kept = {}
            for b in (213, 106):
                dm = max(abs(Fb[b][th][ii] - F[th][ii]) for th in range(M))
                kept[b] = (math.log10(fm) - math.log10(dm)) if dm else math.inf
            res.append(dict(i=i, lost=lost, kept213=kept[213], kept106=kept[106], log10_max=math.log10(fm) if fm else
                            -math.inf, log10_terms=math.log10(am) if am else -math.inf,
                            trusted=lost + eps_ref <= -6, trusted_in=lost + eps_in <= -6))
        return res

    out = dict(refp=refp, D=D, N=N, M=M, a=a, P=P, imax=imax, eps_ref_log10=eps_ref, eps_ref_ge_log10=eps_ref_ge,
               check="PASS" if ok else "FAIL", check_worst_log10=worst, forcing={}, split={})
    sel = [i for i in (0, 1, 2, 5, 10, 20, 50, 75, 100, 125, 150, 175, 199) if i <= imax]
    for e in EQS:
        rows = [R[e][N - 1 + m] for m in range(imax + 2)]  # orders N-1..N+imax
        res = cancel(rows, 1, imax + 1, eps_ref)  # F_i is coefficient i + 1
        out["forcing"][e] = res
        tr = [r for r in res if r["trusted"]]
        print(f"forcing {e}: " + "; ".join(f"i {r['i']}: lost {r['lost']:.1f}, kept 213 {r['kept213']:.1f} 106 "
                                           f"{r['kept106']:.1f}{'' if r['trusted'] else ' (untrusted)'}"
                                           for r in res if r["i"] in sel), flush=True)
        print(f"  {e}: trusted orders {len(tr)} of {len(res)}, first untrusted i "
              f"{next((r['i'] for r in res if not r['trusted']), None)}", flush=True)
    for nm in FIELDS:
        rows = [Y[nm][N + m] for m in range(imax + 1)]
        res = cancel(rows, 0, imax + 1, eps_ref_ge)  # trusted_in: the cut with the error of orders >= N
        out["split"][nm] = res
        print(f"split b_j {nm}: " + "; ".join(f"j {r['i']}: lost {r['lost']:.1f}, kept 213 {r['kept213']:.1f} 106 "
                                             f"{r['kept106']:.1f}{'' if r['trusted'] else ' (untrusted)'}"
                                             for r in res if r["i"] in sel), flush=True)
        print(f"  {nm}: trusted (README cut) {sum(r['trusted'] for r in res)}, with the error past N "
              f"{sum(r['trusted_in'] for r in res)} of {len(res)}", flush=True)
    o = opt("out")
    if o:
        with open(o, "w") as f:
            json.dump(out, f)
    print(f"done in {time.time() - t0:.0f} s; utc {time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime())}", flush=True)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
