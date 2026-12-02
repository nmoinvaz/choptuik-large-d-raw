"""#1129 step 2: the planted end-to-end test at D 1e3 in od (raw README, "Step 2: planted end-to-end test at D 1e3 in
od", written 2026-12-01 22:25 UTC, and its amendment, 22:32 UTC, both before any step-2 run).
F_fact(z) = F_A0(z) + R_B(z). F_A0: hp's form S residual, horizon series at Moebius a 2 to order N - 1, octo-double.
R_B: bands 1 and 2 on the horizon rows, E^k A_k = ((1 + a) t_J)^(kN) s_k(t_J), s_1 and s_2 solved in s form
(band2s.OpsS, band2.solve) at 425 bits from the mpmath profile's A_0 at the iterate, summed at t_J at 1024 bits;
t_J = (1 - x_l^2)/(1 + a x_l^2) exactly. Rows: p = (U + x_l V)/2 through multishoot's odd projector (k <= 31),
m = (U - x_l V)/2, c; the sign is S0's. The plant: F_p = F_fact - F_fact(z0).
Usage (from this folder):
  planted_s2.py kmat START.npz OUT.npz [--h=1e-24]
  planted_s2.py z0eval START.npz OUT.json [--L=800] [--tmp=DIR] [--reuse=1]
  planted_s2.py chord START.npz K.npz Z0.json --ctl=main|c1|c2|c2f [--h0=1e-10] [--steps=n] [--L=800] [--tmp=DIR] [--sdir=DIR]
kmat: K = J_A0 + B at z0 (full1.py's construction): B by forward differences of hp's F(1517, a 8) - F(N - 1, a 2) in
  the m_h and Delta columns; the guard columns 1, M, 2M + 1 must give <= 1e-80 (else exit 2).
z0eval: S0, S1, H and the truncation check at z0; F_A0(z0), R_B1(z0), R_B2(z0) as strings for the plant. Exit 0 iff
  every check passes and its mutation fires.
chord: z <- z - K^-1 F(z) from z0 + h0 e_Delta (--h0, default 1e-10). main: F_p; c1: band 1 dropped; c2: F_A0 -
  F_A0(z0); c2f: F_A0 - F_fact(z0). Stops: both criteria (|Delta - Delta0| <= 1e-25, gain max|F| <= 1e-27), the
  floor rule (a cut below 10x), the cap (main 6 steps, controls 4), or the truncation check (INCONCLUSIVE, exit 2).
  Exit 0 iff the main run passes, or a control fails criterion 1 (fires)."""
import sys
import os
import json
import math
import time
from fractions import Fraction

import numpy as np
import mpmath as mp
import flint
from flint import arb, arb_mat, fmpq, fmpq_poly, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
import form_s  # noqa: E402
from factored_check import kernel_report  # noqa: E402
from octo_corrector import load_o, save_o, o8  # noqa: E402
from multidouble import od_axpy  # noqa: E402
sys.path.insert(0, HERE)
import a1_step as a1  # noqa: E402
import band2 as b2  # noqa: E402
import band2s as b2s  # noqa: E402
from band1_family import opt  # noqa: E402

A0M, KSF, AF, KSF2, KS60 = 2.0, 1517, 8.0, 1717, 60
KC, KFREEZE, TWO_PI, FREEZE_M = 240, 31, 1, 0
DPS, BD, BC, BK = 127, 425, 1024, 640
D_BAR, G_BAR, S0_BAR, S0_MIN, S1_BAR, H_BAR, TR_BAR, GUARD_BAR = 1e-25, 1e-27, -40.0, 1e-30, 1e-70, -100.0, 1e-70, 1e-80
TMP = opt("tmp", "/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/"
                 "scratchpad/s2tmp")
BANDF = ("U", "V", "c")


def utc():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())


def setup(path):
    z8, mt = load_o(path)
    z = [np.ascontiguousarray(p) for p in o8(z8)]
    M, L = int(mt["M"]), len(z[0])
    assert len(mt["nodes"]) == 1 and L == 6 * M + 1, (mt["nodes"], L)
    with mp.workdps(60):
        D = mp.mpf(mt["D_str"])
    n = float(mt["D_str"]) - 2
    N = int(round(n / 2))
    assert 2 * N == n
    return z, mt, M, L, D, N


def solver(mt, D, ks, a):
    s = form_s.make_solver_s(D, int(mt["M"]), mt["nodes"], kt=int(mt.get("kt", 36)), kc=KC, ks=ks, threads=2,
                             kfreeze=KFREEZE, segs=None, mob=a)
    s.set_two_pi(TWO_PI)
    s.set_freeze_m(FREEZE_M)
    return s


def psum(parts, i):
    r = arb(0)
    for p in parts:
        r += arb(float(p[i]))
    return r


def hp_rows(s, z):
    F = [np.asarray(p) for p in s.residual_s([np.ascontiguousarray(p) for p in z])]
    ctx.prec = BC
    return [psum(F, i) for i in range(len(z[0]))]


def amax(v):
    return max(abs(float(x.mid())) for x in v)


def lgx(v):
    """log10 max |mid| over a list (-inf if all are 0)"""
    return max((a1.lg(x) for x in v), default=-math.inf)


def sub(u, v):
    ctx.prec = BC
    return [x - y for x, y in zip(u, v)]


def add(*vs):
    ctx.prec = BC
    out = list(vs[0])
    for v in vs[1:]:
        out = [x + y for x, y in zip(out, v)]
    return out


def to_parts(v, L):
    P = np.zeros((8, L))
    ctx.prec = BC
    for i, x in enumerate(v):
        r = x.mid()
        for k in range(8):
            d = float(r)
            P[k, i] = d
            r = r - d
    return [np.ascontiguousarray(p) for p in P]


def axpy(z, dparts):
    return [np.ascontiguousarray(p) for p in o8(od_axpy(1.0, *dparts, *z))]


def strs(v):
    return [x.mid().str(330, radius=False) for x in v]


def from_strs(v):
    ctx.prec = BC
    return [arb(s) for s in v]


def tj(mt, a):
    """x_l and t_J = (1 - x_l^2)/(1 + a x_l^2), exact rationals from the double x_l"""
    p, q = Fraction(float(mt["nodes"][0])).as_integer_ratio()
    x = fmpq(p, q)
    zz = x * x
    return x, (1 - zz) / (1 + int(a) * zz)


class Rows:
    """band or profile values (U, V, c per node) to hp's horizon rows: p = Pi (U + x V)/2, m = (U - x V)/2, c"""

    def __init__(self, M, L, x, kmax):
        ctx.prec = BC
        self.M, self.L, self.x = M, L, arb(x)
        pi = arb.pi()
        self.low = [sum((2 * (arb(k * l) * pi / M).cos() for k in range(1, min(M - 1, kmax) + 1, 2)), arb(0)) / M
                    for l in range(M)]

    def __call__(self, v, sign, proj=True, swap=False):
        ctx.prec = BC
        M = self.M
        xs = -self.x if swap else self.x
        p = [(v["U"][i] + xs * v["V"][i]) / 2 for i in range(M)]
        m = [(v["U"][i] - xs * v["V"][i]) / 2 for i in range(M)]
        if proj:
            p = [sum((self.low[abs(i - j)] * p[j] for j in range(M)), arb(0)) for i in range(M)]
        r = [arb(0)] * self.L
        for i in range(M):
            r[3 * M + i], r[4 * M + i], r[5 * M + i] = sign * p[i], sign * m[i], sign * v["c"][i]
        return r


def horner(get, t, lo, hi, M):
    """sum_(j = lo..hi) get(j) t^j per node, by Horner's rule at ctx.prec"""
    acc = b2.zeros(M) + get(hi)
    for j in range(hi - 1, lo - 1, -1):
        acc = acc * t + get(j)
    return acc * t ** lo if lo else acc


def ssum(At, f, t, hi, M):
    """s(t) = s̃(t)/t from s̃ = t s (band2.solve's arrays), orders 0..hi + 1 of s̃: the order-0 term s̃_0/t is kept (s_2's
    is about 3e-63 at D 1e3, a simple pole that E^2 A_2 carries as t^(2N - 1))"""
    return horner(lambda m: At[f][m], t, 0, hi + 1, M) / t


_HPD = {}


def hp_dmats(M):
    """hp's discrete d/dtheta matrices (profile_s.dmat_hp: hi + lo + c, as hp's qd and od lanes apply them), and the
    scratch mobius_mp with X_0 formed as hp's horizon_mob forms it, (w D_e + kappa) X_0 = q_0 - w D_e 1 (HP_DE_ONE;
    amendment 2)"""
    if M not in _HPD:
        sys.path.insert(0, a1.SPATH)
        sys.path.insert(0, a1.MOBDEF)
        import mobius_mp
        from profile_s import dmat_hp
        assert os.path.dirname(os.path.abspath(mobius_mp.__file__)) == os.path.abspath(a1.MOBDEF), mobius_mp.__file__
        with mp.workdps(DPS):
            Do, De, _, _, rel = dmat_hp(M)
        assert 0 < rel < mp.mpf("1e-45"), rel
        mobius_mp.HP_DE_ONE = True
        _HPD[M] = (mobius_mp, Do, De)
    return _HPD[M]


def load_hp(ampl, state, M):
    """a1.load with hp's matrices in place of the exact ones (they enter the band operators through w D)"""
    mm, Do, De = hp_dmats(M)
    fo, fe = mm.dmat_odd_mp, mm.dmat_even_mp
    mm.dmat_odd_mp, mm.dmat_even_mp = (lambda m: Do), (lambda m: De)
    try:
        return a1.load(ampl, state, a1.MOBDEF)
    finally:
        mm.dmat_odd_mp, mm.dmat_even_mp = fo, fe


def profile_at(state, ampl, N, reuse):
    """the mpmath profile (orders 0..N + 2, dps 127, a 2) of a stored state on hp's discrete equations (hp's matrices
    and X_0's - w D_e 1 term; amendment 2), saved as ampl.py saves it"""
    M = int(json.loads(str(np.load(state, allow_pickle=True)["meta"]))["M"])
    hp_dmats(M)
    if not (reuse and os.path.exists(ampl)):
        from profile_s import profile
        from mpmath.libmp import dps_to_prec
        assert dps_to_prec(DPS) == BD, dps_to_prec(DPS)
        t0 = time.time()
        mt, a, _, sec, Dl, coef = profile(state, a1.MOBDEF, N + 2, DPS, A0M, "0", "exact", "hp")
        assert mp.mp.prec == BD, mp.mp.prec
        np.savez_compressed(ampl, **coef, prec=mp.mp.prec, dps=DPS, K=N + 2, a=a, D=mt["D"], Delta=str(Dl),
                            dmat="hp", de_one=1)
        print(f"profile of {os.path.basename(state)}: K {N + 2}, dps {DPS}, a {a}, hp's equations: series {sec:.0f} s, "
              f"all {time.time() - t0:.0f} s", flush=True)
    else:
        r = np.load(ampl)
        assert str(r.get("dmat", "exact")) == "hp" and int(r.get("de_one", 0)) == 1, f"{ampl} is not on hp's equations"
        print(f"profile reused: {ampl}", flush=True)
    pr = load_hp(ampl, state, M)
    Rq = a1.residuals(pr)
    return pr, Rq


def solve_bands(pr, Rq, L):
    """s_1 to order L + 2 and s_2 to order L - 1 (s̃ arrays: s_j at index j + 1), both at 425 bits"""
    ops1 = b2s.OpsS(pr, Rq, L + 6, BD)
    At1, i1 = b2.solve(ops1, ops1.F1, 1, L + 3, lab="s_1")
    del ops1
    S1 = {f: [fmpq_poly([b2.q_of(At1[f][j + 1][i]) for j in range(L + 3)]) for i in range(pr.M)] for f in b2s.FIELDS}
    ops = b2s.OpsS(pr, Rq, L + 3, BD)
    frc = ops.q2(S1)
    At2, i2 = b2.solve(ops, frc, 2, L, lab="s_2")
    del ops, frc
    return At1, At2, {"s1": i1, "s2": i2}


def band_vals(pr, At1, At2, t, L, tail=20):
    """E^k A_k at t per field (U, V, c) and node, k = 1, 2, at 1024 bits; and the same with the last `tail` orders of
    each s dropped"""
    ctx.prec = BC
    tc = arb(t)
    pre = {k: (arb(1 + pr.a) * tc) ** (k * pr.N) for k in (1, 2)}
    out = {}
    for k, At, hi in ((1, At1, L + 2), (2, At2, L - 1)):
        v, vt = {}, {}
        for f in BANDF:
            v[f] = ssum(At, f, tc, hi, pr.M) * pre[k]
            vt[f] = ssum(At, f, tc, hi - tail, pr.M) * pre[k]
        out[k], out[f"{k}t"] = v, vt
    return out


def bands_at(state, ampl, N, L, rows, sign, t, reuse=False):
    """R_B1 and R_B2 (rows) at a stored state, the truncation check, and sizes"""
    t0 = time.time()
    pr, Rq = profile_at(state, ampl, N, reuse)
    At1, At2, info = solve_bands(pr, Rq, L)
    bv = band_vals(pr, At1, At2, t, L)
    R1, R2 = rows(bv[1], sign), rows(bv[2], sign)
    R1t, R2t = rows(bv["1t"], sign), rows(bv["2t"], sign)
    tr = amax(sub(add(R1, R2), add(R1t, R2t)))
    info.update({"trunc": tr, "R1": amax(R1), "R2": amax(R2), "sec": time.time() - t0})
    print(f"bands at {os.path.basename(state)}: max|R_B1| {info['R1']:.3e}, max|R_B2| {info['R2']:.3e}; truncation "
          f"(last 20 orders of each s) {tr:.3e} (bar {TR_BAR:g}: {'OK' if tr <= TR_BAR else 'NOT CONVERGED'}); "
          f"{info['sec']:.0f} s", flush=True)
    return R1, R2, info, (pr, At1, At2)


def mode_kmat(path, out):
    z, mt, M, L, D, N = setup(path)
    h = float(opt("h", "1e-24"))
    Z7 = [np.zeros(L)] * 7
    MH = list(range(5 * M, 6 * M))
    COLS = MH + [L - 1]
    GUARD = [1, M, 2 * M + 1]
    t0 = time.time()
    sA, sF = solver(mt, D, N - 1, A0M), solver(mt, D, KSF, AF)
    FA, FF = hp_rows(sA, z), hp_rows(sF, z)
    band0 = sub(FF, FA)
    print(f"kmat: D {mt['D_str']} M {M} L {L}; A_0 ks {N - 1} a {A0M}, full ks {KSF} a {AF}; max|F_A0(z0)| "
          f"{amax(FA):.3e}, max|F_full(z0)| {amax(FF):.3e}; {time.time() - t0:.0f} s; h {h:g}", flush=True)
    Bc, guard = {}, {}
    for j in GUARD + COLS:
        t1 = time.time()
        e = np.zeros(L)
        e[j] = h
        zj = axpy(z, [e] + Z7)
        FAj, FFj = hp_rows(sA, zj), hp_rows(sF, zj)
        ctx.prec = BC
        Bc[j] = [((FFj[i] - FAj[i]) - band0[i]) / h for i in range(L)]
        nz = [i for i in range(L) if abs(float(Bc[j][i].mid())) > 0]
        if j in GUARD:
            guard[j] = amax(Bc[j])
        if j in GUARD or j in (COLS[0], COLS[-1]) or j % 12 == 0:
            print(f"  column {j}: max|B e_j| {amax(Bc[j]):.3e}, nonzero rows {min(nz) if nz else '-'}.."
                  f"{max(nz) if nz else '-'} ({len(nz)}); {time.time() - t1:.0f} s", flush=True)
        if j in GUARD and guard[j] > GUARD_BAR:
            print(f"GUARD FAILED: column {j} outside m_h and Delta moves the band rows: stop", flush=True)
            return 2
    t1 = time.time()
    JA = np.array([np.asarray(p) for p in sA.jacobian_s(z, 0, None)])
    print(f"jacobian_s (A_0): {time.time() - t1:.0f} s; {JA.shape[0]} parts", flush=True)
    Bp = np.zeros((8, L, len(COLS)))
    for c, j in enumerate(COLS):
        Bp[:, :, c] = np.array(to_parts(Bc[j], L))
    np.savez(out, JA=JA, B=Bp, cols=np.array(COLS), h=h, guard=json.dumps(guard), meta=json.dumps(mt))
    print(f"kmat: saved {out}; all {time.time() - t0:.0f} s", flush=True)
    return 0


def mode_z0eval(path, outp):
    z, mt, M, L, D, N = setup(path)
    Lb = int(opt("L", "800"))
    reuse = opt("reuse", "0") == "1"
    os.makedirs(TMP, exist_ok=True)
    x, t = tj(mt, A0M)
    rows = Rows(M, L, x, KFREEZE)
    out = {"state": path, "D": mt["D_str"], "N": N, "M": M, "L": L, "Lb": Lb, "t_J": str(t), "x_l": str(x)}
    t0 = time.time()
    F = {}
    for k, (ks, a) in {"A0": (N - 1, A0M), "k60": (KS60, A0M), "full": (KSF, AF), "full2": (KSF2, AF)}.items():
        try:
            F[k] = hp_rows(solver(mt, D, ks, a), z)
            print(f"hp F(ks {ks}, a {a}) at z0: max {amax(F[k]):.3e}; {time.time() - t0:.0f} s", flush=True)
        except BaseException as e:  # noqa: BLE001  (a Rust panic arrives as a BaseException)
            if k != "full2":
                raise
            print(f"hp F(ks {ks}, a {a}): not available ({type(e).__name__}: {e}); hp's own truncation not measured",
                  flush=True)
    pr, Rq = profile_at(path, os.path.join(TMP, "z0_ampl_hpeq.npz"), N, reuse)
    ok = True
    # S0: hp's orders 61..N-1 against the profile's, mapped
    ctx.prec = BC
    Y = np.load(os.path.join(TMP, "z0_ampl_hpeq.npz"))
    tc = arb(t)
    part = {f: horner(lambda k, f=f: np.array([arb(str(s)) for s in Y[f][k]], dtype=object), tc, KS60 + 1, N - 1, M)
            for f in BANDF}
    dF = sub(F["A0"], F["k60"])
    other = [i for i in list(range(3 * M)) + [L - 1] if dF[i] != 0]
    grp = {g: amax(dF[(3 + gi) * M:(4 + gi) * M]) for gi, g in enumerate(("p", "m", "c"))}
    s0 = {}
    for sg in (1, -1):
        s0[sg] = lgx(sub(dF, rows(part, sg))) - lgx(dF)
    good = [sg for sg in (1, -1) if s0[sg] <= S0_BAR]
    sign = good[0] if len(good) == 1 else 0
    s0ok = len(good) == 1 and not other and min(grp.values()) >= S0_MIN
    sgu = sign if sign else 1
    swap = lgx(sub(dF, rows(part, sgu, swap=True))) - lgx(dF)
    nopi = lgx(sub(dF, rows(part, sgu, proj=False))) - lgx(dF)
    print(f"S0: hp F(ks {N - 1}) - F(ks {KS60}) at z0 against the profile's orders {KS60 + 1}..{N - 1} at t_J, mapped: "
          f"relative 1e{s0[1]:.1f} (sign +1), 1e{s0[-1]:.1f} (sign -1); bar 1e{S0_BAR:.0f}; max|dF| p {grp['p']:.2e}, "
          f"m {grp['m']:.2e}, c {grp['c']:.2e} (each >= {S0_MIN:g}); rows 0..{3 * M - 1} and {L - 1} nonzero: "
          f"{len(other)}: {'PASS, sign %+d' % sign if s0ok else 'FAIL'}", flush=True)
    print(f"  mutation swap (p <-> m): 1e{swap:.1f} ({'fired' if swap > S0_BAR else 'DID NOT FIRE'}); noPi (reported): "
          f"1e{nopi:.1f}", flush=True)
    ok = ok and s0ok and swap > S0_BAR
    out["S0"] = {"rel": {"+1": s0[1], "-1": s0[-1]}, "sign": sign, "groups": grp, "other_nonzero": len(other),
                 "pass": s0ok, "swap": swap, "noPi": nopi}
    if not sign:
        print("S0 gives no sign: stop", flush=True)
        json.dump(out, open(outp, "w"), indent=1, default=str)
        return 1
    # the bands
    At1, At2, info = solve_bands(pr, Rq, Lb)
    bv = band_vals(pr, At1, At2, t, Lb)
    R1, R2 = rows(bv[1], sign), rows(bv[2], sign)
    tr = amax(sub(add(R1, R2), add(rows(bv["1t"], sign), rows(bv["2t"], sign))))
    print(f"bands at z0: max|R_B1| {amax(R1):.3e}, max|R_B2| {amax(R2):.3e}; truncation (last 20 orders of each s) "
          f"{tr:.3e} (bar {TR_BAR:g}): {'OK' if tr <= TR_BAR else 'NOT CONVERGED'}", flush=True)
    ok = ok and tr <= TR_BAR
    out["bands"] = {"R1": amax(R1), "R2": amax(R2), "trunc": tr, "solves": info}
    # H: the Horner sums against band2s.a2_from_s's order 0
    hres = {}
    for k, At, hi in ((1, At1, Lb + 2), (2, At2, Lb - 1)):
        ref, _, _ = b2s.a2_from_s(pr, At, t, BC, k=k)
        ctx.prec = BC
        om = (1 - arb(t)) ** (k * pr.N)
        r = []
        for tt in (t, fmpq(1, 2 + pr.a)):
            ctx.prec = BC
            d = []
            for f in BANDF:
                s = ssum(At, f, arb(tt), hi, M)
                d.append(b2.lgm(s * om - ref[f][0]) - b2.lgm(ref[f][0]))
            r.append(max(d))
        hres[k] = r
    hok = all(hres[k][0] <= H_BAR for k in (1, 2))
    hfire = all(hres[k][1] > H_BAR for k in (1, 2))
    print(f"H: Horner at t_J times (1 - t_J)^(kN) against a2_from_s order 0: k 1 1e{hres[1][0]:.1f}, k 2 "
          f"1e{hres[2][0]:.1f} (bar 1e{H_BAR:.0f}): {'PASS' if hok else 'FAIL'}; mutation t = 1/(2 + a): k 1 "
          f"1e{hres[1][1]:.1f}, k 2 1e{hres[2][1]:.1f} ({'fired' if hfire else 'DID NOT FIRE'})", flush=True)
    ok = ok and hok and hfire
    out["H"] = {"rel": {k: v[0] for k, v in hres.items()}, "mut": {k: v[1] for k, v in hres.items()}, "pass": hok,
                "fired": hfire}
    # S1: R_B against hp's F(1517, a 8) - F(N - 1, a 2)
    hpB = sub(F["full"], F["A0"])
    s1 = amax(sub(add(R1, R2), hpB))
    s1n1 = amax(sub(R2, hpB))
    s1n2 = amax(sub(R1, hpB))
    hpt = amax(sub(F["full2"], F["full"])) if "full2" in F else None
    s1ok = s1 <= S1_BAR
    print(f"S1: max|R_B - (F(ks {KSF}, a {AF}) - F(ks {N - 1}, a {A0M}))| {s1:.3e} (bar {S1_BAR:g}): "
          f"{'PASS' if s1ok else 'FAIL'}; hp's band rows max {amax(hpB):.3e}; hp's own truncation F({KSF2}) - "
          f"F({KSF}) {('%.3e' % hpt) if hpt is not None else 'not measured'}", flush=True)
    print(f"  mutation band 1 dropped: {s1n1:.3e} ({'fired' if s1n1 > S1_BAR else 'DID NOT FIRE'}); diagnostic band 2 "
          f"dropped: {s1n2:.3e}", flush=True)
    ok = ok and s1ok and s1n1 > S1_BAR
    out["S1"] = {"diff": s1, "band1_dropped": s1n1, "band2_dropped": s1n2, "hp_trunc": hpt, "hp_band": amax(hpB),
                 "pass": s1ok}
    ctx.prec = BC
    out["Delta0"] = psum(z, L - 1).mid().str(330, radius=False)
    out["FA0"], out["RB1"], out["RB2"] = strs(F["A0"]), strs(R1), strs(R2)
    Ff = add(F["A0"], R1, R2)
    print(f"F_fact(z0): max {amax(Ff):.3e} (F_A0 {amax(F['A0']):.3e}); hp's full system at z0 {amax(F['full']):.3e}",
          flush=True)
    out["pass"] = ok
    json.dump(out, open(outp, "w"), indent=1, default=str)
    print(f"z0eval: {'PASS' if ok else 'FAIL'}; {time.time() - t0:.0f} s", flush=True)
    return 0 if ok else 1


def kinv(Kf, L):
    t0 = time.time()
    ctx.prec = BK
    JA, Bp, cols = Kf["JA"], Kf["B"], [int(c) for c in Kf["cols"]]
    Jd = JA.sum(axis=0)
    ent = []
    for i in range(L):
        for j in range(L):
            v = arb(0)
            for p in range(JA.shape[0]):
                if JA[p, i, j]:
                    v += arb(float(JA[p, i, j]))
            ent.append(v)
    for c, j in enumerate(cols):
        for i in range(L):
            for p in range(8):
                if Bp[p, i, c]:
                    ent[i * L + j] += arb(float(Bp[p, i, c]))
    K = arb_mat(L, L, ent)
    eye = arb_mat(L, L, [1 if i == j else 0 for i in range(L) for j in range(L)])
    Ki = K.solve(eye, algorithm="approx")
    R = K * Ki - eye
    res = max(abs(float(R[i, j].mid())) for i in range(L) for j in range(L))
    gain = sum(abs(float(Ki[L - 1, i].mid())) for i in range(L))
    print(f"K: {L}x{L} at {BK} bits (J_A0 {JA.shape[0]} parts + B in {len(cols)} columns); max|K K^-1 - I| "
          f"{res:.2e}; Delta gain {gain:.4e}; cond(J_A0 leading part) {np.linalg.cond(Jd):.2e}; "
          f"{time.time() - t0:.0f} s", flush=True)
    return Ki, gain, res


def mode_chord(path, kpath, z0p, ctl):
    z0, mt, M, L, D, N = setup(path)
    Lb = int(opt("L", "800"))
    steps = int(opt("steps", "6" if ctl == "main" else "4"))
    sdir = opt("sdir", os.path.join(HERE, "s2"))
    os.makedirs(sdir, exist_ok=True)
    os.makedirs(TMP, exist_ok=True)
    rec = json.load(open(z0p))
    assert rec["pass"] and rec["Lb"] == Lb, "z0eval must have passed, at the same L"
    sign = int(rec["S0"]["sign"])
    FA0z, RB1z, RB2z = from_strs(rec["FA0"]), from_strs(rec["RB1"]), from_strs(rec["RB2"])
    plant = FA0z if ctl == "c2" else add(FA0z, RB1z, RB2z)
    ctx.prec = BC
    Delta0 = arb(rec["Delta0"])
    x, t = tj(mt, A0M)
    rows = Rows(M, L, x, KFREEZE)
    Ki, gain, kres = kinv(np.load(kpath), L)
    sA = solver(mt, D, N - 1, A0M)
    e = np.zeros(L)
    e[L - 1] = float(opt("h0", "1e-10"))  # start offset in Delta (amendment 4: 1e-21)
    z = axpy(z0, [e] + [np.zeros(L)] * 7)
    log = open(os.path.join(sdir, f"{ctl}.jsonl"), "w")
    print(f"chord {ctl}: D {mt['D_str']}, L_b {Lb}, cap {steps} steps; start Delta0 + {e[L - 1]:g}; sign {sign:+d}; "
          f"{utc()}", flush=True)
    prev, verdict, rc = None, None, 1
    for it in range(steps + 1):
        t1 = time.time()
        sp = os.path.join(sdir, f"{ctl}_it{it}.npz")
        save_o(sp, z, mt)
        FA = hp_rows(sA, z)
        info = {}
        if ctl in ("main", "c1"):
            R1, R2, info, _ = bands_at(sp, os.path.join(TMP, f"{ctl}_it{it}_ampl_hpeq.npz"), N, Lb, rows, sign, t)
            Fz = add(FA, R2, R1) if ctl == "main" else add(FA, R2)
        else:
            Fz = FA
        Fp = sub(Fz, plant)
        ctx.prec = BC
        dD = float((psum(z, L - 1) - Delta0).mid())
        fm = amax(Fp)
        ctx.prec = BK
        d = Ki * arb_mat(L, 1, [-v for v in Fp])
        dl = [d[i, 0] for i in range(L)]
        nxt = float(dl[L - 1].mid())
        c1ok, c2ok = abs(dD) <= D_BAR, gain * fm <= G_BAR
        r = {"it": it, "dDelta": dD, "maxF": fm, "bound": gain * fm, "next_dDelta": nxt, "sec": time.time() - t1,
             "utc": utc(), **info}
        log.write(json.dumps(r, default=str) + "\n")
        log.flush()
        print(f"  it {it}: Delta - Delta0 {dD:+.6e}; max|F| {fm:.3e}; gain max|F| {gain * fm:.3e}; next step's Delta "
              f"{nxt:+.3e}; {r['sec']:.0f} s; {utc()}", flush=True)
        if info and info["trunc"] > TR_BAR:
            verdict, rc = "INCONCLUSIVE (s not converged at t_J)", 2
            break
        if c1ok and c2ok:
            verdict = "both criteria met"
            break
        if prev is not None and fm > prev / 10:
            verdict = f"floor rule (cut {prev / fm:.2f}x)"
            break
        if it == steps:
            verdict = "cap"
            break
        prev = fm
        z = axpy(z, to_parts(dl, L))
    passed = c1ok and c2ok
    if rc != 2:
        rc = (0 if passed else 1) if ctl == "main" else (0 if not c1ok else 1)
    tag = ("PASS" if passed else "FAIL") if ctl == "main" else (
        "control fired (criterion 1 fails)" if not c1ok else "CONTROL DID NOT FIRE (criterion 1 holds)")
    print(f"chord {ctl}: stopped at it {it} ({verdict}); |Delta - Delta0| {abs(dD):.3e} (bar {D_BAR:g}: "
          f"{'met' if c1ok else 'not met'}), gain max|F| {gain * fm:.3e} (bar {G_BAR:g}: {'met' if c2ok else 'not met'})"
          f": {tag if rc != 2 else verdict}; rc {rc}; {utc()}", flush=True)
    log.close()
    return rc


def main():
    mode = sys.argv[1]
    print(f"planted_s2 {mode} start {utc()}; kernel {kernel_report()}; python-flint {flint.__version__}; "
          f"{' '.join(sys.argv[2:])}", flush=True)
    if mode == "kmat":
        return mode_kmat(sys.argv[2], sys.argv[3])
    if mode == "z0eval":
        return mode_z0eval(sys.argv[2], sys.argv[3])
    if mode == "chord":
        return mode_chord(sys.argv[2], sys.argv[3], sys.argv[4], opt("ctl", "main"))
    raise SystemExit(f"unknown mode {mode}")


if __name__ == "__main__":
    sys.exit(main())
