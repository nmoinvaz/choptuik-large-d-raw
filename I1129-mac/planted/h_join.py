"""#1129, the decisive b_0 run (README, "b_0 through the horizon recurrence"). Compares `ampl.py run` series made by
mob1129h's hooked recurrence, where every field's order N is scaled by kappa after it is solved and every later order
follows from the recurrence, with the unhooked reference series (same state, K, precision and a). The move of the series
is d_k = y_k(kappa) - y_k(1), k >= N; its value at the join, dY_f(t_J), is the band split of d summed exactly at t_J
(band1_family's split and fixed point). While every stored order is below 2N - 1, d = (kappa - 1) H exactly up to
rounding, so kappa = 0 gives -H b_0 at the join.
Usage:
  h_join.py REF.npz P0.npz --k0=0 [--ctrl=PC.npz --kc=K] [--Jmax=] [--json=OUT] [--mutate=ref|kc]
Checks, per run:
  R0  orders < N string-identical to REF in every field; order N equal to kappa REF to 2^-(prec-10) relative (kappa 0:
      exactly 0);
  R1  the move's last 20 terms max_theta |db_j| t_J^j are <= 1e-70 of max_theta |Y_f(t_J)| in every field;
  m   max_f log10 max_theta |dY_f(t_J)| / max_theta |Y_f(t_J)|, Y = A_0 + A_1 from REF;
  floor  log10 of the rounding bound sum_j max_theta (A_REF + A_run)_j t_J^j (1+a)^-N 2^-prec over |Y_f|, worst field.
B1: b_0 is droppable iff m_0 < -64 (kappa 0), R1 holds, and m_0 is >= 4 decades above its floor; if it is not, m_0 is
taken from the control as m_c - log10|kc - 1| when the control passes.
C1 (control, must fire): |m_c - m_0 - log10|kc - 1|| <= 0.5, m_c >= floor_c + 4, and the linearity residual
  max_f max_theta |dY_c (k0 - 1) - dY_0 (kc - 1)| / max_theta |dY_c (k0 - 1)| <= 1e-20.
--mutate=ref uses REF as the control run (C1 must fail: no move); --mutate=kc claims 10 (kc - 1) + 1 for the control
(C1 must fail). Exit 0 iff R0 holds for every run and, with --ctrl, C1 fires (without a mutation)."""
import sys
import json
import math
import time
from decimal import Decimal
from fractions import Fraction

import numpy as np
import mpmath as mp
from flint import fmpz_poly, fmpq

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from band1_family import FIELDS, OUTF, L2, LAST, opt, lg_int, lg_q, frac_a, fix_all, pfix_for, split  # noqa: E402

S = "/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad"


def lg_sum(xs):
    xs = [x for x in xs if x > -math.inf]
    if not xs:
        return -math.inf
    m = max(xs)
    return m + math.log10(sum(10 ** (x - m) for x in xs))


def load(path):
    r = np.load(path)
    return {k: r[k] for k in r.keys()}


def q_of(s):
    """an exact rational from a decimal string"""
    n, d = Decimal(str(s)).as_integer_ratio()
    return Fraction(n, d)


def check_r0(ref, run, N, kappa, prec):
    bad_lo = sum(int(np.sum(ref[f][:N] != run[f][:N])) for f in FIELDS)
    worst = -math.inf
    zero_ok = True
    tol = Fraction(1, 2 ** (prec - 10))
    ok_n = True
    for f in FIELDS:
        sc = max(abs(q_of(s)) for s in ref[f][N]) or Fraction(1)
        for s_ref, s_run in zip(ref[f][N], run[f][N]):
            e = abs(q_of(s_run) - kappa * q_of(s_ref))
            if kappa == 0 and q_of(s_run) != 0:
                zero_ok = False
            rel = e / (abs(kappa) * sc) if kappa != 0 else e / sc
            if rel > tol:
                ok_n = False
            if rel:
                worst = max(worst, math.log10(rel.numerator) - math.log10(rel.denominator))
    ok = bad_lo == 0 and ok_n and zero_ok
    return ok, {"orders_below_N_differing_entries": bad_lo, "order_N_worst_rel": worst, "order_N_zero": zero_ok,
                "R0": ok}


def at_join(Bf, tJ):
    return [fmpz_poly(col)(tJ) for col in Bf]


def main():
    t0 = time.time()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    ref_p, p0_p = args[0], args[1]
    mut = opt("mutate", "")
    k0 = Fraction(Decimal(opt("k0", "0")))
    ref = load(ref_p)
    a = float(ref["a"])
    D = float(ref["D"])
    N = int(round((D - 2) / 2))
    prec, dps = int(ref["prec"]), int(ref["dps"])
    runs = [("0", p0_p, k0)]
    if opt("ctrl"):
        kc = Fraction(Decimal(opt("kc")))
        kc_claim = 10 * (kc - 1) + 1 if mut == "kc" else kc
        runs.append(("c", ref_p if mut == "ref" else opt("ctrl"), kc_claim))
    data = {}
    K = int(ref["K"])
    for tag, p, kap in runs:
        d = load(p)
        for key in ("a", "D", "prec", "dps"):
            assert float(d[key]) == float(ref[key]), (key, p)
        assert str(d["Delta"]) == str(ref["Delta"]), p
        K = min(K, int(d["K"]))
        data[tag] = d
    J = K - N
    if opt("Jmax"):
        J = min(J, int(opt("Jmax")))
    rows = list(range(N, N + J + 1))
    Pfix = pfix_for({f: ref[f] for f in FIELDS}, rows, dps)
    fa = frac_a(a)
    tJ = fmpq((1 / (2 + fa)).numerator, (1 / (2 + fa)).denominator)
    ltJ = lg_q(tJ)
    lscale = -Pfix * L2 - N * math.log10(1 + a)
    print(f"h_join: D {D} N {N} a {a} prec {prec} K {K} J {J} Pfix {Pfix} mutate '{mut}'", flush=True)

    # Y_f(t_J) = A_0 + A_1 from REF
    lo = fix_all({f: ref[f] for f in FIELDS}, list(range(N)), Pfix)
    Yr_rows = fix_all({f: ref[f] for f in FIELDS}, rows, Pfix)
    Yr = {f: {N + i: Yr_rows[f][i] for i in range(J + 1)} for f in OUTF}
    Br, Ar = split(Yr, N, J)
    s1 = fmpq((1 + fa).denominator ** N, (1 + fa).numerator ** N)
    lY, Yval = {}, {}
    for f in OUTF:
        th = len(lo[f][0])
        A0 = [fmpz_poly([lo[f][k][t] for k in range(N)])(tJ) for t in range(th)]
        A1 = at_join(Br[f], tJ)
        Yval[f] = [A0[t] + A1[t] * s1 for t in range(th)]
        lY[f] = max(lg_q(v) for v in Yval[f]) - Pfix * L2
    rep = {"meta": {"ref": ref_p, "D": D, "N": N, "a": a, "prec": prec, "dps": dps, "K": K, "J": J, "Pfix": Pfix,
                    "mutate": mut, "Delta": str(ref["Delta"])}, "lY": lY, "runs": {}}
    # b_0's size and the bare monomial estimate, per field, from REF's order N
    yN = {f: max(lg_int(x) for x in Yr[f][N]) - Pfix * L2 for f in OUTF}
    rep["bare"] = {f: yN[f] + N * ltJ - lY[f] for f in OUTF}
    rep["b0_term"] = {f: yN[f] - N * math.log10(1 + a) - lY[f] for f in OUTF}

    moves = {}
    ok_all = True
    for tag, p, kap in runs:
        d = data[tag]
        ok0, r0 = check_r0(ref, d, N, kap if not (tag == "c" and mut == "kc") else kc, prec)
        ok_all = ok_all and ok0
        Yp_rows = fix_all({f: d[f] for f in FIELDS}, rows, Pfix)
        Dd = {f: {N + i: [u - v for u, v in zip(Yp_rows[f][i], Yr_rows[f][i])] for i in range(J + 1)} for f in OUTF}
        Yp = {f: {N + i: Yp_rows[f][i] for i in range(J + 1)} for f in OUTF}
        Bd, _ = split(Dd, N, J)
        _, Ap = split(Yp, N, J)
        out = {"R0": r0, "kappa": str(kap), "path": p}
        per = {}
        mv = {}
        for f in OUTF:
            th = len(Bd[f])
            vals = at_join(Bd[f], tJ)
            mv[f] = vals
            lv = max(lg_q(v) for v in vals) if any(v != 0 for v in vals) else -math.inf
            m_f = lv + lscale - lY[f]
            lT = [max(lg_int(Bd[f][t][j]) for t in range(th)) + lscale + j * ltJ - lY[f] for j in range(J + 1)]
            last20 = max(lT[max(0, J - 19):])
            hump = max(range(J + 1), key=lambda j: lT[j])
            rate = (lT[J] - lT[max(0, J - 100)]) / min(100, J) if J > 0 else 0.0
            absj = [max(lg_int(Ar[f][t][j] + Ap[f][t][j]) for t in range(th)) + lscale + j * ltJ for j in range(J + 1)]
            floor = lg_sum(absj) - prec * L2 - lY[f]
            # the y-tail of the move, sum_(k >= N) d_k t_J^k, and its last term
            yt = [fmpz_poly([Dd[f][k][t] for k in rows])(tJ) * tJ ** N for t in range(th)]
            lyt = (max(lg_q(v) for v in yt) if any(v != 0 for v in yt) else -math.inf) - Pfix * L2 - lY[f]
            ylast = max(lg_int(x) for x in Dd[f][N + J]) + (N + J) * ltJ - Pfix * L2 - lY[f]
            per[f] = {"m": m_f, "hump_j": hump, "hump_rel": lT[hump], "last20_max": last20, "rate_last100": rate,
                      "R1": last20 <= LAST, "floor": floor, "ytail_m": lyt, "ytail_last_rel": ylast,
                      "g": m_f - rep["bare"][f]}
        moves[tag] = mv
        fw = max(OUTF, key=lambda f: per[f]["m"])
        out.update({"fields": per, "m": per[fw]["m"], "m_field": fw, "floor": max(per[f]["floor"] for f in OUTF),
                    "R1": all(per[f]["R1"] for f in OUTF)})
        rep["runs"][tag] = out
        print(f"run {tag} (kappa {float(kap):.6g}, {p.rsplit('/', 1)[-1]}): R0 {'PASS' if ok0 else 'FAIL'} "
              f"(orders < N differing {r0['orders_below_N_differing_entries']}, order N worst rel "
              f"1e{r0['order_N_worst_rel']:.1f}, zero {r0['order_N_zero']})", flush=True)
        for f in OUTF:
            q = per[f]
            print(f"  {f}: m {q['m']:9.3f}  floor {q['floor']:9.2f}  hump j {q['hump_j']:4d} at {q['hump_rel']:8.2f}  "
                  f"last20 {q['last20_max']:8.2f} R1 {'ok' if q['R1'] else 'NO'}  rate {q['rate_last100']:7.4f}  "
                  f"y-tail {q['ytail_m']:9.3f} (last {q['ytail_last_rel']:8.2f})  bare {rep['bare'][f]:8.2f}  "
                  f"g {q['g']:7.2f}  b0 term {rep['b0_term'][f]:8.2f}", flush=True)
        print(f"  run {tag}: m {out['m']:.3f} ({fw}), floor {out['floor']:.2f}, R1 {'PASS' if out['R1'] else 'FAIL'}",
              flush=True)

    # L_N's conditioning: L_N = w D_o + diag(N (1 + a + 2 c_1)/(1 + a) - G_0 - (n/2 - 1)), from REF's c_1, G_0
    sys.path.insert(0, S + "/mob1129")
    import mobius_mp
    with mp.workdps(60):
        M = len(ref["c"][1])
        o = mobius_mp.make(D, M, a, backend="mp", ks=2)
        om = 2 * mp.pi / mp.mpf(str(ref["Delta"]))
        c1 = [mp.mpf(str(s)) for s in ref["c"][1]]
        G0 = [mp.mpf(str(s)) for s in ref["G"][0]]
        n = mp.mpf(D) - 2
        Lm = mp.matrix(M, M)
        for i in range(M):
            for j in range(M):
                Lm[i, j] = om * o.Do[i, j]
            Lm[i, i] += N * (1 + a + 2 * c1[i]) / (1 + a) - G0[i] - (n / 2 - 1)
        sv = mp.svd_r(Lm, compute_uv=False)
        smin, smax = min(sv), max(sv)
        rep["L_N"] = {"sigma_min": float(smin), "sigma_max": float(smax), "cond": float(smax / smin)}
        print(f"L_N: sigma_min {mp.nstr(smin, 6)} sigma_max {mp.nstr(smax, 6)} cond {mp.nstr(smax / smin, 6)}",
              flush=True)

    r0 = rep["runs"]["0"]
    m0, m0_src = r0["m"], "kappa 0 run"
    rc = 0 if ok_all else 1
    if "c" in rep["runs"]:
        rc_ = rep["runs"]["c"]
        kc_claim = runs[1][2]
        pred = m0 + math.log10(abs(kc_claim - 1)) - math.log10(abs(k0 - 1))
        num, den = 0.0, -math.inf
        worst = -math.inf
        for f in OUTF:
            res = [vc * fmpq((k0 - 1).numerator, (k0 - 1).denominator) - v0 * fmpq((kc_claim - 1).numerator,
                                                                                  (kc_claim - 1).denominator)
                   for vc, v0 in zip(moves["c"][f], moves["0"][f])]
            den = max(lg_q(vc * fmpq((k0 - 1).numerator, (k0 - 1).denominator)) if vc != 0 else -math.inf
                      for vc in moves["c"][f])
            num = max(lg_q(x) if x != 0 else -math.inf for x in res)
            worst = max(worst, num - den if den > -math.inf else math.inf)
        seen = rc_["m"] >= rc_["floor"] + 4
        match = abs(rc_["m"] - pred) <= 0.5
        lin = worst <= -20
        c1 = seen and match and lin
        rep["C1"] = {"m_c": rc_["m"], "predicted": pred, "seen": seen, "match": match, "linearity_log10": worst,
                     "fired": c1}
        print(f"C1 control: m_c {rc_['m']:.3f} predicted {pred:.3f} (|diff| {abs(rc_['m'] - pred):.3f} <= 0.5: "
              f"{match}); above its floor {rc_['floor']:.2f} + 4: {seen}; linearity 1e{worst:.1f} <= 1e-20: {lin}: "
              f"{'fired' if c1 else 'NOT fired'}", flush=True)
        if not c1:
            rc = 1
        if c1 and r0["m"] < r0["floor"] + 4:
            m0, m0_src = rc_["m"] - math.log10(abs(kc_claim - 1)) + math.log10(abs(k0 - 1)), "control, rescaled"
    above = r0["m"] >= r0["floor"] + 4 or m0_src != "kappa 0 run"
    if "C1" in rep and not rep["C1"]["fired"]:
        verdict = "invalid (C1 did not fire)"
    elif not (r0["R1"] and above):
        verdict = "undecided (" + ("R1 fails" if not r0["R1"] else "m_0 below its floor and no control") + ")"
    else:
        verdict = "b_0 droppable" if m0 < -64 else "b_0 not droppable"
    rep["B1"] = {"m0": m0, "source": m0_src, "verdict": verdict}
    rep["meta"]["sec"] = time.time() - t0
    print(f"B1: m_0 {m0:.3f} (from the {m0_src}) against -64: {verdict}", flush=True)
    print(f"h_join: rc {rc}, {rep['meta']['sec']:.0f} s", flush=True)
    if opt("json"):
        json.dump(rep, open(opt("json"), "w"), indent=1, default=str)
    sys.exit(rc)


if __name__ == "__main__":
    main()
