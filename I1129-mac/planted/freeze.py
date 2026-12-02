"""#1129 held item, option (b) (raw README, "Held item, option (b): the freeze projector", criteria written before any
run of it): the planted D 1e3 solve with K's near-null right singular vectors frozen. The system is hp's full form-S
system at the start's kfreeze (ks_f, a 8), the planted residual F_p(z) = F(z) - F(z0) (held.py's). At an iterate, V
holds K's right singular vectors with sigma below the bar (subspace iteration on K^-1 K^-T, then Rayleigh-Ritz),
P = I - V V^T, U = orth(K V), and the step d = -P K^-1 F_p is the frozen system's Newton step: d is orthogonal to V and
(I - U U^T)(F_p + K d) = 0, for any V. gain_P = |e_D^T P K^-1|_1 bounds |d_D| <= gain_P max|(I - U U^T) F_p|.
Usage (from this folder):
  freeze.py ident START.npz K.npz --h0=H [--bar=1e-34] [--ictl=drop] [--ref=held/nearnull_K_D1000_k26.log]
      Check F1: one projected step at z0 + H e_D with K from the file. Identity max|(I-UU^T)(F_p+Kd)| <= 1e-90 relative
      to max|F_p|, the gain_P bound, n = 20 and sigma_1, sigma_20, sigma_21 equal to REF's to its 5 digits. --ictl=drop takes U
      from K V without V's last column: the identity must then fail by more than 1e-90. Exit 0 iff the check (or the
      control) does what it must.
  freeze.py chord START.npz K.npz --h0=H [--bar=1e-34] [--vctl=random] [--steps=12] [--hours=12] [--tag=T]
      F2: K and V fixed (from the file), one F per iteration.
  freeze.py newton START.npz --h0=H [--bar=1e-34] [--parts=4] [--steps=8] [--hours=12] [--tag=T]
      A fresh J (in --parts parts) and V at every iterate.
  A run passes when (i) |Delta - Delta0| <= 1e-25, (ii) gain_P max|(I-UU^T)F_p| <= 1e-27 and (iii) the pending step's
  Delta part <= 1e-25 hold at one iterate. It fails by the floor rule (--floor_k consecutive accepted steps that each
  cut max|(I-UU^T)F_p| by less than 10x, the bars unmet at the new iterate; k 2 for chord, 1 for newton), the out
  rule (pending Delta step above 1e-6), lambda below 2^-30,
  the step cap or the time cap, or when V has no gap (sigma_{n+1}/sigma_n < 1e2, or sigma_{n+1} not among the
  --ritz_k (24) vectors) or n > --nmax (22). --bar=0 freezes nothing;
  --vctl=random replaces V by a random orthonormal basis of the same size (seed 7). Exit 0 iff the run passes."""
import json
import math
import os
import sys
import time

import numpy as np
from flint import arb, arb_mat, ctx
from mpmath import mp, mpf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basin as b  # noqa: E402
import held as hd  # noqa: E402

q, opt = b.q, b.opt
OUT_STEP, LAM_MIN, ID_BAR, GAP = 1e-6, 2.0 ** -30, 1e-90, 1e2
NMAX = int(opt("nmax", "22"))  # the stopping rule's configuration 4 raises it to its n
RITZ_K = int(opt("ritz_k", "24"))  # vectors in the chord and Newton runs' subspace iteration; > n for the gap
FLOOR_K = int(opt("floor_k", "0"))  # 0: 2 for chord (a chord step carries the last step's remainder), 1 for newton
mp.dps = 150


def floor_stop(cuts, k):
    """True iff the last k accepted steps each cut the projected residual by less than 10x."""
    return len(cuts) >= k and all(c < 10 for c in cuts[-k:])


def mpm(a):
    return mpf(a.mid().str(140, radius=False))


def arbs(x):
    return arb(mp.nstr(x, 145))


def kmats(Kf, L):
    """K and K^-1 at 640 bits from kmat's parts (planted_s2.kinv's assembly, K returned too)"""
    t0 = time.time()
    ctx.prec = q.BK
    JA, Bp, cols = Kf["JA"], Kf["B"], [int(c) for c in Kf["cols"]]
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
            for p in range(Bp.shape[0]):
                if Bp[p, i, c]:
                    ent[i * L + j] += arb(float(Bp[p, i, c]))
    K = arb_mat(L, L, ent)
    eye = arb_mat(L, L, [1 if i == j else 0 for i in range(L) for j in range(L)])
    Ki = K.solve(eye, algorithm="approx")
    R = K * Ki - eye
    res = max(abs(float(R[i, j].mid())) for i in range(L) for j in range(L))
    gain = sum(abs(float(Ki[L - 1, i].mid())) for i in range(L))
    print(f"K: {L}x{L} at {q.BK} bits (J {JA.shape[0]} parts + B in {len(cols)} columns); max|K K^-1 - I| {res:.2e}; "
          f"Delta gain {gain:.4e}; {time.time() - t0:.0f} s", flush=True)
    return K, Ki, gain


def orth(cols):
    """modified Gram-Schmidt, twice, in mpmath"""
    out = []
    for c in cols:
        v = list(c)
        for _ in range(2):
            for u in out:
                d = mp.fsum(x * y for x, y in zip(u, v))
                v = [x - d * y for x, y in zip(v, u)]
        n = mp.sqrt(mp.fsum(x * x for x in v))
        out.append([x / n for x in v])
    return out


def amat(cols, L):
    return arb_mat(L, len(cols), [arbs(cols[c][i]) for i in range(L) for c in range(len(cols))])


def ritz(Ki, L, k=24, its=12, seed=1):
    """K's smallest singular values and right singular vectors, ascending: subspace iteration on G = K^-1 K^-T (its
    top eigenvectors), then Rayleigh-Ritz with H = Y^T Y, Y = K^-T X, whose eigenvalues are 1/sigma^2"""
    ctx.prec = q.BK
    KiT = Ki.transpose()
    rng = np.random.default_rng(seed)
    X = orth([[mpf(float(x)) for x in rng.standard_normal(L)] for _ in range(k)])
    for _ in range(its):
        Y = Ki * (KiT * amat(X, L))
        X = orth([[mpm(Y[i, c]) for i in range(L)] for c in range(k)])
    Y = KiT * amat(X, L)
    Ym = [[mpm(Y[i, c]) for i in range(L)] for c in range(k)]
    H = mp.matrix(k, k)
    for a in range(k):
        for c in range(a, k):
            H[a, c] = H[c, a] = mp.fsum(x * y for x, y in zip(Ym[a], Ym[c]))
    E, Q = mp.eigsy(H)
    order = sorted(range(k), key=lambda i: -E[i])
    out = []
    for i in order:
        v = [mp.fsum(X[c][r] * Q[c, i] for c in range(k)) for r in range(L)]
        out.append((1 / mp.sqrt(E[i]), v))
    return out


def frozen(K, Ki, L, sv, bar, vctl="", drop=False):
    """V, U and the projector's data for the vectors with sigma below bar"""
    ctx.prec = q.BK
    n = sum(1 for s, _ in sv if s < bar)
    s1 = float(sv[n][0]) if n < len(sv) else None
    info = {"n": n, "sigma_n": float(sv[n - 1][0]) if n else None, "sigma_n1": s1,
            "gap": float(sv[n][0] / sv[n - 1][0]) if n and s1 else None}
    if n > NMAX:
        info.update({"vDelta2": None, "gainP": None})
        return None, None, None, info
    if n == 0:
        info.update({"vDelta2": 0.0, "gainP": None})
        return None, None, None, info
    V = [v for _, v in sv[:n]]
    if vctl == "random":
        rng = np.random.default_rng(7)
        V = orth([[mpf(float(x)) for x in rng.standard_normal(L)] for _ in range(n)])
    Va = amat(V, L)
    KV = K * Va
    U = orth([[mpm(KV[i, c]) for i in range(L)] for c in range(n - 1 if drop else n)])
    Ua = amat(U, L)
    w = [V[c][L - 1] for c in range(n)]
    VtKi = Va.transpose() * Ki
    rowP = [Ki[L - 1, j] - sum((arbs(w[c]) * VtKi[c, j] for c in range(n)), arb(0)) for j in range(L)]
    info.update({"vDelta2": float(mp.fsum(x * x for x in w)), "gainP": sum(abs(float(x.mid())) for x in rowP)})
    return Va, Ua, w, info


def pstep(Ki, Va, Fp, L):
    ctx.prec = q.BK
    a = arb_mat(L, 1, b.step(Ki, Fp, L))
    if Va is not None:
        a = a - Va * (Va.transpose() * a)
    return [a[i, 0] for i in range(L)]


def presid(Ua, Fp, L):
    ctx.prec = q.BK
    f = arb_mat(L, 1, list(Fp))
    if Ua is not None:
        f = f - Ua * (Ua.transpose() * f)
    return max(abs(float(f[i, 0].mid())) for i in range(L))


def zdiff(z, z0, L):
    ctx.prec = q.BC
    return [mpm(q.psum(z, i) - q.psum(z0, i)) for i in range(L)]


def fterm(w, Va, z, z0, L):
    """the frozen Delta term e_D^T V V^T (z - z0) and |V^T (z - z0)|"""
    if Va is None:
        return 0.0, 0.0
    dz = zdiff(z, z0, L)
    n = len(w)
    c = [mp.fsum(mpm(Va[i, k]) * dz[i] for i in range(L)) for k in range(n)]
    return float(mp.fsum(w[k] * c[k] for k in range(n))), float(mp.sqrt(mp.fsum(x * x for x in c)))


def start_point(path):
    z0, mt, M, L, D, N, ksf = b.start(path)
    h = float(opt("h0", "1e-17"))
    e = np.zeros(L)
    e[L - 1] = h
    z = q.axpy(z0, [e] + [np.zeros(L)] * 7)
    return z0, z, h, mt, M, L, D, N, ksf


def mode_ident(path, kpath):
    z0, z, h, mt, M, L, D, N, ksf = start_point(path)
    bar, drop = float(opt("bar", "1e-34")), opt("ictl", "") == "drop"
    ref = opt("ref", os.path.join(q.HERE, "held", "nearnull_K_D1000_k26.log"))
    b.head("freeze ident", path, mt, ksf, N)
    t0 = time.time()
    K, Ki, gain = kmats(np.load(kpath), L)
    sv = ritz(Ki, L)
    print(f"ritz: sigma " + ", ".join(f"{float(s):.4e}" for s, _ in sv) + f"; {time.time() - t0:.0f} s", flush=True)
    Va, Ua, w, info = frozen(K, Ki, L, sv, bar, drop=drop)
    sF = q.solver(mt, D, ksf, q.AF)
    Fp = q.sub(q.hp_rows(sF, z), q.hp_rows(sF, z0))
    d = pstep(Ki, Va, Fp, L)
    ctx.prec = q.BK
    Kd = K * arb_mat(L, 1, d)
    r = presid(Ua, [Fp[i] + Kd[i, 0] for i in range(L)], L)
    fm, fmP = q.amax(Fp), presid(Ua, Fp, L)
    dD = abs(float(d[L - 1].mid()))
    idok = r / fm <= ID_BAR
    bok = dD <= info["gainP"] * fmP * (1 + 1e-12)
    refs = {}
    for ln in open(ref):
        if ln.startswith("v") and "sigma" in ln:
            refs[int(ln[1:ln.index(":")])] = ln.split("sigma ")[1].split(";")[0]
    sig = [float(s) for s, _ in sv]
    rok = info["n"] == 20 and all(f"{sig[i - 1]:.4e}" == refs[i] for i in (1, 20, 21))
    print(f"F1 at z0 {h:+.0e} e_Delta: n {info['n']}, sigma_n {info['sigma_n']:.4e}, sigma_n+1 {info['sigma_n1']:.4e} "
          f"(gap {info['gap']:.1f}); |V^T e_Delta|^2 {info['vDelta2']:.4e}; Delta gain {gain:.4e}, gain_P "
          f"{info['gainP']:.4e}; max|F_p| {fm:.3e}, max|(I-UU^T)F_p| {fmP:.3e}; d_Delta {float(d[L - 1].mid()):+.6e}",
          flush=True)
    print(f"  identity max|(I-UU^T)(F_p+Kd)| {r:.3e}, relative {r / fm:.3e} (bar {ID_BAR:g}): "
          f"{'PASS' if idok else 'FAIL'}" + (" [control drop: must FAIL]" if drop else ""), flush=True)
    print(f"  bound |d_Delta| {dD:.3e} <= gain_P max|(I-UU^T)F_p| {info['gainP'] * fmP:.3e}: "
          f"{'PASS' if bok else 'FAIL'}", flush=True)
    print(f"  reference {os.path.basename(ref)} (equal to its 5 digits): sigma_1 {sig[0]:.4e} ({refs[1]}), sigma_20 "
          f"{sig[19]:.4e} ({refs[20]}), sigma_21 {sig[20]:.4e} ({refs[21]}), n {info['n']} (20): {'PASS' if rok else 'FAIL'}",
          flush=True)
    ok = (not idok) if drop else (idok and bok and rok)
    print(f"freeze ident{' control drop' if drop else ''}: {'does what it must' if ok else 'FAILS'}; "
          f"{time.time() - t0:.0f} s; rc {0 if ok else 1}; {q.utc()}", flush=True)
    return 0 if ok else 1


def mode_run(path, kpath, kind):
    z0, z, h, mt, M, L, D, N, ksf = start_point(path)
    bar, vctl = float(opt("bar", "1e-34")), opt("vctl", "")
    parts = int(opt("parts", "4"))
    steps = int(opt("steps", "12" if kind == "chord" else "8"))
    hours = float(opt("hours", "12"))
    tag = opt("tag", f"{kind}_D{mt['D_str']}_h{h:+.0e}" + (f"_{vctl}" if vctl else "") + ("_bar0" if bar == 0 else ""))
    fdir = os.path.join(q.HERE, "freeze")
    os.makedirs(fdir, exist_ok=True)
    b.head(f"freeze {kind}", path, mt, ksf, N)
    print(f"bar {bar:g}; vctl {vctl or '-'}; " + (f"K {kpath}" if kind == "chord" else f"J in {parts} parts")
          + f"; h0 {h:+.0e}; cap {steps} steps, {hours} h", flush=True)
    fk = FLOOR_K or (2 if kind == "chord" else 1)
    print(f"floor: {fk} consecutive cuts under 10x", flush=True)
    t0 = time.time()
    ctx.prec = q.BC
    D0 = q.psum(z0, L - 1)
    sF = q.solver(mt, D, ksf, q.AF)
    F0 = q.hp_rows(sF, z0)
    Fp = q.sub(q.hp_rows(sF, z), F0)
    nJ, nF = 0, 2
    print(f"F(z0) and F(z) {time.time() - t0:.0f} s", flush=True)
    log = open(os.path.join(fdir, f"{tag}.jsonl"), "w")
    n, cut, cuts, verdict, Kst = 0, None, [], None, None
    while True:
        t1 = time.time()
        b.save_o(os.path.join(fdir, f"{tag}_it{n}.npz"), z, mt)
        tJ, tV = 0.0, 0.0
        if kind == "newton" or Kst is None:
            if kind == "newton":
                JA = hd.jacp(sF, z, parts)
                nJ += 1
                tJ = time.time() - t1
                Kf = b.kfile(JA, mt)
            else:
                Kf = np.load(kpath)
            K, Ki, gain = kmats(Kf, L)
            t2 = time.time()
            sv = ritz(Ki, L, k=RITZ_K)
            Va, Ua, w, info = frozen(K, Ki, L, sv, bar, vctl)
            tV = time.time() - t2
            Kst = (K, Ki, gain, Va, Ua, w, info)
        K, Ki, gain, Va, Ua, w, info = Kst
        ctx.prec = q.BC
        dD = float((q.psum(z, L - 1) - D0).mid())
        fm, fmP = q.amax(Fp), presid(Ua, Fp, L)
        d = pstep(Ki, Va, Fp, L)
        _, sD, nd = b.norms(d, M)
        gP = info["gainP"] if info["gainP"] is not None else gain
        ft, vn = fterm(w, Va, z, z0, L)
        r = {"it": n, "dDelta": dD, "maxF": fm, "maxF_P": fmP, "gain": gain, "gainP": gP, "bound": gP * fmP,
             "step_Delta": sD, "step_max": nd, "frozen_Delta": ft, "VTdz": vn, "cut": cut, "J_sec": tJ,
             "V_sec": tV, **info}
        met = abs(dD) <= q.D_BAR and gP * fmP <= q.G_BAR and abs(sD) <= q.D_BAR
        stop = None
        if met:
            stop = "met"
        elif bar > 0 and vctl == "" and (info["n"] > NMAX or (info["n"] and (info["gap"] or 0) < GAP)):
            stop = f"V: n {info['n']}, gap {info['gap']}"
        elif floor_stop(cuts, fk):
            stop = f"floor (cuts {', '.join(f'{c:.2f}x' for c in cuts[-fk:])})"
        elif abs(sD) > OUT_STEP or not math.isfinite(sD):
            stop = f"out (pending Delta step {sD:+.3e})"
        elif n >= steps:
            stop = "cap (steps)"
        elif time.time() - t0 > hours * 3600:
            stop = "cap (time)"
        line = (f"  it {n}: Delta - Delta0 {dD:+.6e}; max|F_p| {fm:.3e}, max|(I-UU^T)F_p| {fmP:.3e}; gain {gain:.3e}, "
                f"gain_P {gP:.3e}; n {info['n']} (sigma_n {info['sigma_n'] or 0:.3e}, sigma_n+1 {info['sigma_n1'] or 0:.3e});"
                f" |V^T e_D|^2 {info['vDelta2'] or 0:.3e}; frozen Delta term {ft:+.3e}, |V^T(z-z0)| {vn:.3e}; ")
        if stop is not None:
            r.update({"stop": stop, "utc": q.utc()})
            log.write(json.dumps(r) + "\n")
            log.flush()
            print(line + f"pending Delta {sD:+.3e}; J {tJ:.0f} s, V {tV:.0f} s; {stop}; {q.utc()}", flush=True)
            if stop != "met":
                verdict = stop
            break
        lam, lams, tF = 1.0, [], 0.0
        while True:
            t2 = time.time()
            zt = q.axpy(z, q.to_parts([lam * v for v in d], L))
            try:
                Ft = q.sub(q.hp_rows(sF, zt), F0)
                nb = b.norms(pstep(Ki, Va, Ft, L), M)[2]
            except ValueError:
                Ft, nb = None, math.inf
            nF += 1
            tF += time.time() - t2
            lams.append((lam, nb / nd))
            if nb <= (1 - lam / 2) * nd:
                break
            lam /= 2
            if lam < LAM_MIN:
                break
        r.update({"lambdas": lams, "F_sec": tF, "sec": time.time() - t1, "utc": q.utc()})
        log.write(json.dumps(r) + "\n")
        log.flush()
        print(line + f"step Delta {sD:+.3e}, max {nd:.3e}; lambda {lam:g} after {len(lams)} trial(s); J {tJ:.0f} s, "
              f"V {tV:.0f} s, F {tF:.0f} s; {q.utc()}", flush=True)
        if lam < LAM_MIN:
            verdict = "lambda below 2^-30"
            break
        fPt = presid(Ua, Ft, L)
        cut = fmP / fPt if fPt > 0 else math.inf
        cuts.append(cut)
        z, Fp, n = zt, Ft, n + 1
    log.close()
    ok = verdict is None
    print(f"freeze {kind} {tag}: {'met (i)-(iii)' if ok else verdict}; {n} steps, {nJ} J, {nF} F; "
          f"{time.time() - t0:.0f} s; rc {0 if ok else 1}; {q.utc()}", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    m = sys.argv[1]
    a = [x for x in sys.argv[2:] if not x.startswith("--")]
    sys.exit({"ident": lambda: mode_ident(*a), "chord": lambda: mode_run(a[0], a[1], "chord"),
              "newton": lambda: mode_run(a[0], None, "newton")}[m]())
