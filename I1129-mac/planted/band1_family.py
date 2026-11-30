"""#1129 measurement 3: band 1 at the z 1/2 join across the Moebius family (README, "Route (b), measurement 3").
For a series y_k of Y in t = (1 - z)/(1 + a z) (an `ampl.py run` npz, or a planted one), the band split
  b_j = (1 + a)^-N sum_(l <= min(N, j)) (-1)^l C(N, l) y_(N+j-l),   A_1(t_J) = sum_j b_j t_J^j,  t_J = 1/(2 + a),
is formed exactly: y fixed at 2^-Pfix as integers, the convolution in fmpz_poly, the sum at t_J as an exact fmpq.
For a = infinity (w), b_j = beta_(N+j) and t_J = w_J = 1. Per field f (U, V, Q = U - V, X, c, G):
  T_f(j) = max_theta |b_j| t_J^j,  V_f = max_theta |A_1(t_J)|,  C_f = log10(max_j T_f(j) / V_f),
  K_0 = first order from which T_f(j) <= 1e-64 V_f through the stored J (extrapolated by the root-test rate over the last
  100 orders when not reached, or when the last 20 orders are not all <= 1e-70 V_f),
  F_f = max_j log10(max_theta sum_l C(N, l) |y_(N+j-l)| / max_theta |(1 + a)^N b_j|) (the split's formation loss), F_m the
  same over the orders with T_f(j) >= 1e-80 V_f, and G_f = log10(sum_j max_theta sum_l C(N,l)|y| t_J^j (1+a)^-N / V_f),
  the bound on how much y's relative rounding is amplified in V_f.
  K2: the y-tail sum sum_(k >= N) y_k t_J^k, compared with V when its last term is <= 1e-70 of it.
Usage:
  band1_family.py run AMPL.npz [--round=B] [--mutate=sign] [--json=OUT] [--D=] [--Jmax=]
  band1_family.py bands BAND1RUN.npz [--json=OUT]       (measurement 2's recurrence output, a = 1: b_j given directly)
  band1_family.py plant N A OUT.npz [--J=] [--M=8] [--seed=1] [--dps=1500]
  band1_family.py check PLANT.npz [--mutate=sign] [--json=OUT]   (exit 0 iff C to 0.01 and K_0 exactly, every field)
--round=B rounds every y to B significant bits (the K1 rounding control). --mutate=sign drops (-1)^l from the split (the
K3 control: `check` must FAIL with it)."""
import sys
import json
import math
import time
from decimal import Decimal
from fractions import Fraction

import numpy as np
import mpmath as mp
from flint import fmpz_poly, fmpq, fmpz

FIELDS = ("U", "V", "X", "c", "G")
OUTF = ("U", "V", "Q", "X", "c", "G")
L2 = math.log10(2)
CUT, LAST, EXTRA = -64.0, -70.0, -80.0


def opt(name, default=None):
    v = [x.split("=", 1)[1] for x in sys.argv if x.startswith("--" + name + "=")]
    return v[0] if v else default


def lg_int(x):
    """log10 |x| for a Python int, -inf for 0"""
    x = abs(int(x))
    if x == 0:
        return -math.inf
    b = x.bit_length()
    if b <= 900:
        return math.log10(x)
    return math.log10(x >> (b - 900)) + (b - 900) * L2


def lg_q(q):
    return lg_int(q.p) - lg_int(q.q)


def frac_a(a):
    return Fraction(a).limit_denominator(10 ** 6)


def fix_all(Y, rows, Pfix, rb=0):
    """decimal strings Y[f][k][th] -> integers round(y 2^Pfix); rb > 0 rounds to rb significant bits first"""
    out = {}
    for f in FIELDS:
        out[f] = []
        for k in rows:
            r = []
            for s in Y[f][k]:
                num, den = Decimal(str(s)).as_integer_ratio()
                v = (2 * num * (1 << Pfix) + den) // (2 * den)
                r.append(round_sig(v, rb) if rb else v)
            out[f].append(r)
    out["Q"] = [[u - v for u, v in zip(ru, rv)] for ru, rv in zip(out["U"], out["V"])]
    return out


def round_sig(v, rb):
    """v rounded to rb significant bits (half up in magnitude)"""
    sh = abs(v).bit_length() - rb
    if sh <= 0:
        return v
    m = ((abs(v) >> (sh - 1)) + 1) >> 1
    return (m << sh) if v > 0 else -(m << sh)


def pfix_for(Y, rows, dps):
    """Pfix so that the smallest nonzero |y| keeps dps digits plus 64 bits"""
    lo = 0.0
    for f in FIELDS:
        for k in rows:
            for s in Y[f][k]:
                d = Decimal(str(s))
                if d != 0:
                    lo = min(lo, float(d.copy_abs().log10()))
    return int(math.ceil(-lo / L2 + dps / L2 + 64))


def coeffs(p, L):
    c = [int(x) for x in p.coeffs()]
    return (c + [0] * L)[:L]


def analyse(B, absB, N, a, J, tJ, lscale, ytail=None):
    """B[f][th][j] integers with b_j = B 2^-Pfix scale; returns per-field record"""
    res = {}
    for f in OUTF:
        th = len(B[f])
        lT = [max(lg_int(B[f][t][j]) for t in range(th)) for j in range(J + 1)]
        ltj = lg_q(tJ)
        lT = [x + lscale + j * ltj for j, x in enumerate(lT)]
        vals = [fmpz_poly(B[f][t][: J + 1])(tJ) for t in range(th)]
        lV = max(lg_q(v) for v in vals) + lscale
        jm = max(range(J + 1), key=lambda j: lT[j])
        C = lT[jm] - lV
        rel = [x - lV for x in lT]
        k0 = 0
        for j in range(J, -1, -1):
            if rel[j] > CUT:
                k0 = j + 1
                break
        last_ok = all(r <= LAST for r in rel[max(0, J - 19):])
        rate = (rel[J] - rel[max(0, J - 100)]) / min(100, J) if J > 0 else 0.0
        ext = False
        if k0 > J or not last_ok:
            ext = True
            k0 = J + (rel[J] - CUT) / -rate if rate < 0 else math.inf
        r = {"C": C, "hump": jm, "lV": lV, "K0": k0, "K0_extrapolated": ext, "last20_le_1e-70": last_ok,
             "rate_last100": rate, "rel_at_J": rel[J], "J": J}
        if absB is not None:
            lA = [max(lg_int(absB[f][t][j]) for t in range(th)) for j in range(J + 1)]
            Fj = [lA[j] - (lT[j] - lscale - j * ltj) for j in range(J + 1)]
            r["F"] = max(Fj)
            keep = [j for j in range(J + 1) if rel[j] >= EXTRA]
            r["F_m"] = max(Fj[j] for j in keep)
            r["F_at"] = max(range(J + 1), key=lambda j: Fj[j])
            terms = [lA[j] + lscale + j * ltj for j in range(J + 1)]
            mx = max(terms)
            r["G"] = mx + math.log10(sum(10 ** (x - mx) for x in terms)) - lV
        if ytail is not None:
            yt = ytail[f]
            r["ytail_lV"] = yt["lV"] + lscale
            r["ytail_last_rel"] = yt["last_rel"]
            r["ytail_converged"] = yt["last_rel"] <= LAST
            if r["ytail_converged"]:
                r["K2_rel_diff"] = max(lg_q(u - v) for u, v in zip(yt["vals"], vals)) + lscale - lV
        res[f] = r
    return res


def ytail_sums(Yi, N, K, a, tJ):
    """q = (1 + a)^N sum_(k = N..K) Y_k t_J^k per theta (Y = y 2^Pfix), so that the y-tail value is q 2^-Pfix (1 + a)^-N,
    the b sums' scale; finite a only"""
    fa = frac_a(a)
    sN = fmpq((1 + fa).numerator ** N, (1 + fa).denominator ** N) * tJ ** N
    out = {}
    for f in OUTF:
        th = len(Yi[f][N])
        vals = [fmpz_poly([Yi[f][k][t] for k in range(N, K + 1)])(tJ) * sN for t in range(th)]
        lV = max(lg_q(v) for v in vals)
        last = max(lg_int(Yi[f][K][t]) for t in range(th)) + K * lg_q(tJ) + N * math.log10(1 + a)
        out[f] = {"vals": vals, "lV": lV, "last_rel": last - lV}
    return out


def split(Yi, N, J, mutate=""):
    sg = (lambda l: 1) if mutate == "sign" else (lambda l: (-1) ** l)
    sgnC = fmpz_poly([sg(l) * math.comb(N, l) for l in range(min(N, J) + 1)])
    absC = fmpz_poly([math.comb(N, l) for l in range(min(N, J) + 1)])
    B, A = {}, {}
    for f in OUTF:
        th = len(Yi[f][N])
        B[f], A[f] = [], []
        for t in range(th):
            col = [Yi[f][N + m][t] for m in range(J + 1)]
            B[f].append(coeffs(sgnC * fmpz_poly(col), J + 1))
            A[f].append(coeffs(absC * fmpz_poly([abs(x) for x in col]), J + 1))
    return B, A


def report(meta, res, out):
    worst = max(OUTF, key=lambda f: res[f]["C"])
    k0 = max(res[f]["K0"] for f in OUTF)
    ext = any(res[f]["K0_extrapolated"] for f in OUTF)
    print(f"{meta['src']}: D {meta['D']}, N {meta['N']}, a {meta['a']}, P {meta['prec']} bits ({meta['dps']} digits), "
          f"J {meta['J']}, Pfix {meta.get('Pfix')}, round {meta.get('round') or 'none'}, mutate {meta.get('mutate') or 'none'}")
    for f in OUTF:
        r = res[f]
        s = (f"  {f}: C {r['C']:.2f} (largest term at j {r['hump']}), log10 V {r['lV']:.2f}, K_0 "
             f"{r['K0']:.0f}{' (extrapolated)' if r['K0_extrapolated'] else ''}, rel at J {r['rel_at_J']:.1f}, "
             f"rate {r['rate_last100']:.4f}/order")
        if "F" in r:
            s += f", F {r['F']:.1f} (j {r['F_at']}), F_m {r['F_m']:.1f}, G {r['G']:.1f}"
        if "ytail_converged" in r:
            s += (f", y-tail log10 {r['ytail_lV']:.2f} last rel {r['ytail_last_rel']:.1f}"
                  + (f" diff rel 1e{r['K2_rel_diff']:.1f}" if r["ytail_converged"] else " (not converged)"))
        print(s)
    C = res[worst]["C"]
    summ = {"C": C, "C_field": worst, "K0": k0, "K0_extrapolated": ext}
    if "F" in res[worst]:
        F = max(res[f]["F"] for f in OUTF)
        Fm = max(res[f]["F_m"] for f in OUTF)
        G = max(res[f]["G"] for f in OUTF)
        margin = meta["dps"] - (C + Fm + 8)
        summ.update({"F": F, "F_m": Fm, "G": G, "margin": margin, "margin_G": meta["dps"] - (G + 8)})
        print(f"  K1 margin digits(P) - (C + F_m + 8) = {meta['dps']} - ({C:.1f} + {Fm:.1f} + 8) = {margin:.1f} "
              f"({'PASS' if margin >= 20 else 'FAIL'}, bar 20); F over all stored j {F:.1f}; with G: "
              f"{meta['dps'] - (G + 8):.1f}")
    k2 = [res[f].get("K2_rel_diff") for f in OUTF if res[f].get("ytail_converged")]
    if k2:
        summ["K2_worst"] = max(k2)
        print(f"  K2 y-tail against the split: worst rel diff 1e{max(k2):.1f} over {len(k2)} converged fields "
              f"({'PASS' if max(k2) <= -40 else 'FAIL'}, bar 1e-40)")
    else:
        print("  K2: y-tail not converged in any field")
    j1 = C <= 32 and not ext
    print(f"  overall: C {C:.2f} ({worst}), K_0 {k0:.0f}{' extrapolated' if ext else ''}; J1 (C <= 32, K_0 reached): "
          f"{'PASS' if j1 else 'FAIL'}")
    summ["J1"] = j1
    if out:
        with open(out, "w") as fh:
            json.dump({"meta": meta, "fields": {f: {k: v for k, v in res[f].items()} for f in OUTF}, "summary": summ},
                      fh, indent=1, default=str)
    return summ


def mode_run(path):
    t0 = time.time()
    r = np.load(path)
    a = float(r["a"])
    D = float(opt("D", r["D"]))
    N = int(round((D - 2) / 2))
    K = int(r["K"]) if "K" in r else r["U"].shape[0] - 1
    K = min(K, r["U"].shape[0] - 1)
    J = K - N
    if opt("Jmax"):
        J = min(J, int(opt("Jmax")))
    prec, dps = int(r["prec"]), int(r["dps"])
    Y = {f: r[f] for f in FIELDS}
    rows = list(range(N, N + J + 1))
    Pfix = int(opt("Pfix", 0)) or pfix_for(Y, rows, dps)
    rb = int(opt("round", 0))
    Yi_rows = fix_all(Y, rows, Pfix, rb)
    Yi = {f: {N + i: Yi_rows[f][i] for i in range(J + 1)} for f in OUTF}
    mut = opt("mutate", "")
    if math.isinf(a):
        tJ, lscale, yt = fmpq(1), -Pfix * L2, None
        B = {f: [[Yi[f][N + j][t] for j in range(J + 1)] for t in range(len(Yi[f][N]))] for f in OUTF}
        A = {f: [[abs(x) for x in col] for col in B[f]] for f in OUTF}
    else:
        fa = frac_a(a)
        tJ = fmpq((1 / (2 + fa)).numerator, (1 / (2 + fa)).denominator)
        lscale = -Pfix * L2 - N * math.log10(1 + a)
        B, A = split(Yi, N, J, mut)
        yt = ytail_sums(Yi, N, N + J, a, tJ)
    res = analyse(B, A, N, a, J, tJ, lscale, yt)
    meta = {"src": path, "D": D, "N": N, "a": a, "prec": prec, "dps": dps, "K": K, "J": J, "Pfix": Pfix, "round": rb,
            "mutate": mut, "Delta": str(r["Delta"]), "sec": None}
    meta["sec"] = time.time() - t0
    return meta, res


def mode_bands(path):
    sys.path.insert(0, ".")
    from band1_rec import load_run
    meta0, b, _, _ = load_run(path)
    N, J = int(meta0["N"]), len(b["U"]) - 1
    tJ = fmpq(1, 3)
    E = 0
    for f in OUTF:
        for row in b[f]:
            for s in row:
                m, e = s.split()
                if int(m):
                    E = min(E, int(e))
    Pfix = -E
    B = {f: [[int(b[f][j][t].split()[0]) << (int(b[f][j][t].split()[1]) + Pfix) for j in range(J + 1)]
             for t in range(len(b[f][0]))] for f in OUTF}
    res = analyse(B, None, N, 1.0, J, tJ, -Pfix * L2)
    meta = {"src": path, "D": meta0["D"], "N": N, "a": 1.0, "prec": meta0["prec"], "dps": int(meta0["prec"] * L2),
            "K": meta0["K"], "J": J, "Pfix": Pfix, "round": 0, "mutate": "", "state": meta0.get("statep")}
    return meta, res


# ---------------------------------------------------------------- planted truth (K3)
def mode_plant(N, a_s, out):
    a0 = Fraction(a_s)
    sm = float(opt("small", 0))
    need = 80 + (-math.log10(sm) if sm else 0)
    Jd = 2 * N if a0 == 0 else max(2 * N, math.ceil(need / math.log10(float((2 + a0) / a0))) + 40)
    J = int(opt("J", Jd))
    M = int(opt("M", 8))
    dps = int(opt("dps", 1500))
    rng = np.random.default_rng(int(opt("seed", 1)))
    a = Fraction(a_s)
    K = N + J
    mp.mp.dps = dps + 20
    s = [Fraction(0)] * (J + 1)
    prev = Fraction(0)
    for m in range(J + 1):
        rm = Fraction(math.comb(N - 1 + m, m))
        s[m] = rm - a * prev
        prev = s[m]
    sc = (1 + a) ** N
    small = float(opt("small", 0))
    tJ = 1 / (2 + a)
    cd = {}
    for f in FIELDS:
        cd[f] = []
        for _ in range(M):
            c, d = float(rng.standard_normal()), float(rng.standard_normal())
            if small:
                v = Fraction(small * float(rng.standard_normal()))
                e = -Fraction(c) * (1 - tJ) ** N - Fraction(d) / (1 + a * tJ) + v
                cd[f].append((c, d, str(e.numerator), str(e.denominator)))
            else:
                cd[f].append((c, d, "0", "1"))
    Y = {}
    for f in FIELDS:
        rows = []
        for k in range(K + 1):
            row = []
            for t in range(M):
                c, d = Fraction(cd[f][t][0]), Fraction(cd[f][t][1])
                e = Fraction(int(cd[f][t][2]), int(cd[f][t][3]))
                if k < N:
                    v = Fraction(float(rng.standard_normal()))
                else:
                    m = k - N
                    v = sc * ((c if m == 0 else 0) + d * s[m] + e * math.comb(N - 1 + m, m))
                row.append(mp.nstr(mp.mpf(v.numerator) / v.denominator, dps, strip_zeros=False) if v else "0")
            rows.append(row)
        Y[f] = np.array(rows)
    np.savez(out, **Y, prec=np.int64(int(dps / L2)), dps=np.int64(dps), K=np.int64(K), a=float(a), D=float(2 * N + 2),
             Delta="planted", plant_cd=json.dumps({f: cd[f] for f in FIELDS}))
    print(f"planted N {N}, a {a}, J {J}, M {M}, dps {dps}, small {small or 'none'} -> {out}")


def truth(path):
    r = np.load(path)
    cd = json.loads(str(r["plant_cd"]))
    a = frac_a(float(r["a"]))
    D = float(r["D"])
    N = int(round((D - 2) / 2))
    J = r["U"].shape[0] - 1 - N
    mp.mp.dps = 200
    ev = lambda x: mp.mpf(int(x[2])) / int(x[3])
    cd = {f: [(mp.mpf(x[0]), mp.mpf(x[1]), ev(x)) for x in cd[f]] for f in FIELDS}
    cd["Q"] = [(u[0] - v[0], u[1] - v[1], u[2] - v[2]) for u, v in zip(cd["U"], cd["V"])]
    am = mp.mpf(a.numerator) / a.denominator
    tJ = 1 / (2 + am)
    res = {}
    for f in OUTF:
        lT = []
        for j in range(J + 1):
            best = mp.mpf(0)
            for c, d, e in cd[f]:
                bj = (c * (-1) ** j * mp.binomial(N, j) if j <= N else 0) + d * (-am) ** j + (e if j == 0 else 0)
                best = max(best, abs(bj))
            lT.append(float(mp.log10(best * tJ ** j)) if best else -math.inf)
        # the J-truncated sum, closed form of the two geometric-type parts
        Vb = mp.mpf(0)
        for c, d, e in cd[f]:
            p1 = c * (1 - tJ) ** N
            q = -am * tJ
            p2 = d * (1 - q ** (J + 1)) / (1 - q)
            Vb = max(Vb, abs(p1 + p2 + e))
        lV = float(mp.log10(Vb))
        jm = max(range(J + 1), key=lambda j: lT[j])
        rel = [x - lV for x in lT]
        k0 = 0
        for j in range(J, -1, -1):
            if rel[j] > CUT:
                k0 = j + 1
                break
        res[f] = {"C": lT[jm] - lV, "hump": jm, "K0": k0, "lV": lV}
    return res


def mode_check(path):
    tr = truth(path)
    meta, res = mode_run(path)
    summ = report(meta, res, opt("json"))
    ok = True
    for f in OUTF:
        dC = abs(res[f]["C"] - tr[f]["C"])
        good = dC <= 0.01 and res[f]["K0"] == tr[f]["K0"] and not res[f]["K0_extrapolated"]
        ok &= good
        print(f"  K3 {f}: C {res[f]['C']:.4f} against truth {tr[f]['C']:.4f} (|diff| {dC:.1e}), K_0 {res[f]['K0']} against "
              f"{tr[f]['K0']}, log10 V {res[f]['lV']:.4f} against {tr[f]['lV']:.4f}: {'ok' if good else 'MISMATCH'}")
    print(f"K3 planted check: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    mode = sys.argv[1]
    args = [x for x in sys.argv[2:] if not x.startswith("--")]
    if mode == "run":
        meta, res = mode_run(args[0])
        report(meta, res, opt("json"))
        print(f"  time {meta['sec']:.1f} s")
    elif mode == "bands":
        meta, res = mode_bands(args[0])
        report(meta, res, opt("json"))
    elif mode == "plant":
        mode_plant(int(args[0]), args[1], args[2])
    elif mode == "check":
        sys.exit(mode_check(args[0]))
    else:
        sys.exit(__doc__)
