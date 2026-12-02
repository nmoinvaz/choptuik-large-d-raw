"""#1129: the frozen coordinates of a real far point's start at D 1e3 (raw README, "The real start's frozen
coordinates", criteria written before any run).

    realstart.py fit OUT.npz --like=STATE --src=A.npz,B.npz[,C.npz] [--f64=1]
    realstart.py measure START.npz [START.npz ...] [--z0=start/D1000_zJ0.5.npz] [--kp=s2/K_D1000.npz] [--rk=28]
        [--sbar=1.144e-25] [--ref=freeze/chord_h1e-17_n24_f2.jsonl]

fit: form_s.py jump's guess at the D of --like (whose meta it keeps) from the source states, an interpolating
polynomial in t = 1/(D - 2) through scale_s's values (p1, p, m, m_h times sqrt(n); c0, c as (v - 1) n; Delta as is),
at 1024 bits from all eight parts; --f64=1 does it as jump does, in float64 from two parts with np.polyfit.
measure: a = V^T (z - z0) over configuration 4b's frozen vectors (fz.ritz on K^-1 with k rk, sigma below sbar), the
predicted Delta error w.a (w = V^T e_D), each group's share, max |z - z0| per group, the same with Delta replaced by
Delta0 + 1e-17, and the controls C1 (z0 + 1e-17 e_D: w.a equals the run's last Delta - Delta0 to 1e-3) and C2
(z0 + 1e-18 v_j, j the largest |w_j|: must fail the bar). Bar: max |a_k| <= 3e-20 and |w.a| <= 1e-25.
Exit 0 iff V is configuration 4b's (n 24, vDelta2 to 1e-10), every start named *_rerun* has a = 0 exactly, C1 passes
and C2 fails; the bar's verdicts are printed, not the exit code.
"""
import json
import math
import os
import sys
import time

import mpmath as mp
import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basin as b  # noqa: E402
import freeze as fz  # noqa: E402

q, opt = b.q, b.opt
import form_s  # noqa: E402  (planted_s2 puts the branch's hp first on the path)

FBAR, DBAR, HC1, HC2 = 3e-20, 1e-25, 1e-17, 1e-18


def args():
    return [x for x in sys.argv[2:] if not x.startswith("--")]


def fit(outp):
    like = opt("like", "")
    srcs = [p for p in opt("src", "").split(",") if p]
    f64 = opt("f64", "0") == "1"
    zl, ml = b.load_o(like)
    M, nodes = int(ml["M"]), list(ml["nodes"])
    K = len(nodes)
    Dt = float(ml["D"])
    L = len(zl[0])
    rows = []
    for p in srcs:
        z, m = b.load_o(p)
        if int(m["M"]) != M or list(m["nodes"]) != nodes or len(z[0]) != L:
            raise SystemExit(f"{p}: layout differs from {like}")
        if abs(float(m["D"]) - Dt) < 1e-9:
            raise SystemExit(f"{p} is at the target D")
        rows.append((float(m["D"]), z, os.path.basename(p)))
    rows.sort(key=lambda r: r[0])
    deg = len(rows) - 1
    g = form_s.groups_s(M, K)
    sq = {nm for nm in g if nm in ("p1", "mh") or nm[-1] in "pm"}
    print(f"fit at D {Dt:g} ({os.path.basename(like)}'s meta) from {', '.join(f'D {r[0]:g}' for r in rows)}, degree "
          f"{deg} in 1/n, {'float64 (form_s.py jump)' if f64 else '1024 bits'}; {q.utc()}", flush=True)
    if f64:
        t = np.array([1.0 / (r[0] - 2.0) for r in rows])
        Y = np.array([form_s.scale_s(sum(np.asarray(p) for p in r[1][:2]), r[0], M, K) for r in rows])
        c = np.polyfit(t, Y, deg)
        y = np.array([np.polyval(c[:, j], 1.0 / (Dt - 2.0)) for j in range(L)])
        zS = form_s.unscale_s(y, Dt, M, K)
        parts = [np.ascontiguousarray(zS)] + [np.zeros(L) for _ in range(7)]
    else:
        ctx.prec = q.BC
        kind = ["d"] * L
        for nm, sl in g.items():
            for i in range(sl.start, sl.stop):
                kind[i] = "s" if nm in sq else "c"
        tt = arb(1) / (arb(Dt) - 2)
        ts = [arb(1) / (arb(r[0]) - 2) for r in rows]
        lag = []
        for i in range(len(rows)):
            w = arb(1)
            for j in range(len(rows)):
                if j != i:
                    w = w * (tt - ts[j]) / (ts[i] - ts[j])
            lag.append(w)
        nt = arb(Dt) - 2
        out = []
        for i in range(L):
            acc = arb(0)
            for k, r in enumerate(rows):
                v = q.psum(r[1], i)
                n = arb(r[0]) - 2
                y = v * n.sqrt() if kind[i] == "s" else ((v - 1) * n if kind[i] == "c" else v)
                acc += lag[k] * y
            out.append(acc / nt.sqrt() if kind[i] == "s" else (1 + acc / nt if kind[i] == "c" else acc))
        parts = q.to_parts(out, L)
    mt = dict(ml, source="realstart.py fit", fit=dict(src=[r[2] for r in rows], deg=deg, f64=f64))
    b.save_o(outp, parts, mt)
    ctx.prec = q.BC
    dl = [abs(float((q.psum(parts, i) - q.psum(zl, i)).mid())) for i in range(L)]
    print("  against the D 1000 record (not used in the fit), max |guess - record| per group: "
          + ", ".join(f"{nm} {max(dl[sl]):.2e}" for nm, sl in g.items()) + f", Delta {dl[-1]:.2e}", flush=True)
    print(f"saved {outp}; {q.utc()}", flush=True)
    return 0


def groups1(M):
    return [("p1", slice(0, M)), ("c0", slice(M, 2 * M)), ("p", slice(2 * M, 3 * M)), ("m", slice(3 * M, 4 * M)),
            ("c", slice(4 * M, 5 * M)), ("mh", slice(5 * M, 6 * M)), ("Delta", slice(6 * M, 6 * M + 1))]


def frozen_coords(Va, w, dz, M, L):
    n = len(w)
    a = [mp.fsum(fz.mpm(Va[i, k]) * dz[i] for i in range(L)) for k in range(n)]
    pred = mp.fsum(w[k] * a[k] for k in range(n))
    share = {}
    for nm, sl in groups1(M):
        ag = [mp.fsum(fz.mpm(Va[i, k]) * dz[i] for i in range(sl.start, sl.stop)) for k in range(n)]
        share[nm] = (float(max(abs(x) for x in ag)), float(mp.fsum(w[k] * ag[k] for k in range(n))),
                     float(max(abs(x) for x in dz[sl])))
    am = [abs(x) for x in a]
    k = int(np.argmax([float(x) for x in am]))
    return {"norm": float(mp.sqrt(mp.fsum(x * x for x in a))), "max": float(am[k]), "kmax": k, "pred": float(pred),
            "share": share, "zero": all(x == 0 for x in dz)}


def verdict(r):
    return r["max"] <= FBAR and abs(r["pred"]) <= DBAR


def show(name, r):
    ok = verdict(r)
    print(f"{name}: |a| {r['norm']:.4e}, max_k |a_k| {r['max']:.4e} (k {r['kmax']}), w.a {r['pred']:+.6e}; bar "
          f"max|a_k| <= {FBAR:g} and |w.a| <= {DBAR:g}: {'MET' if ok else 'NOT MET'}", flush=True)
    for nm, (amx, pr, dmx) in r["share"].items():
        print(f"    {nm:5s}: max|z - z0| {dmx:.3e}; its max_k |a_k| {amx:.3e}; its w.a {pr:+.3e}", flush=True)
    return ok


def measure(paths):
    t0 = time.time()
    z0p = opt("z0", "start/D1000_zJ0.5.npz")
    rk, sbar = int(opt("rk", "28")), float(opt("sbar", "1.144e-25"))
    ref = [json.loads(ln) for ln in open(opt("ref", "freeze/chord_h1e-17_n24_f2.jsonl"))]
    z0, mt, M, L, D, N, ksf = b.start(z0p)
    b.head("realstart measure", z0p, mt, ksf, N)
    fz.NMAX = 10 ** 6
    K, Ki, gain = fz.kmats(np.load(opt("kp", "s2/K_D1000.npz")), L)
    sv = fz.ritz(Ki, L, k=rk)
    Va, Ua, w, info = fz.frozen(K, Ki, L, sv, sbar)
    vr = abs(info["vDelta2"] / ref[-1]["vDelta2"] - 1)
    okV = info["n"] == 24 and vr <= 1e-10
    print(f"V: n {info['n']}, sigma_n {info['sigma_n']:.4e}, sigma_n+1 {info['sigma_n1']:.4e}; |w|^2 "
          f"{info['vDelta2']:.13e} against the run's {ref[-1]['vDelta2']:.13e} (rel {vr:.1e}): "
          f"{'same V' if okV else 'NOT configuration 4b'}; |w| {math.sqrt(info['vDelta2']):.4e}; "
          f"{time.time() - t0:.0f} s", flush=True)
    ok = okV
    out = {"V": {k: v for k, v in info.items()}, "starts": {}}
    for p in paths:
        z, _ = b.load_o(p)
        z = [np.ascontiguousarray(x) for x in z]
        dz = fz.zdiff(z, z0, L)
        nm = os.path.basename(p).removesuffix(".npz")
        r = frozen_coords(Va, w, dz, M, L)
        if "_rerun" in nm:
            print(f"{nm}: z - z0 zero in every entry: {'PASS' if r['zero'] else 'FAIL'}", flush=True)
            ok = ok and r["zero"]
            continue
        r["met"] = show(nm, r)
        dz2 = list(dz)
        dz2[L - 1] = mp.mpf(HC1)
        r2 = frozen_coords(Va, w, dz2, M, L)
        r2["met"] = show(f"{nm}, Delta := Delta0 + 1e-17", r2)
        out["starts"][nm] = {"as_built": r, "delta_1e-17": r2}
    e = np.zeros(L)
    e[L - 1] = HC1
    zc1 = q.axpy(z0, [e] + [np.zeros(L)] * 7)
    c1 = frozen_coords(Va, w, fz.zdiff(zc1, z0, L), M, L)
    c1r = abs(c1["pred"] / ref[-1]["dDelta"] - 1)
    okC1 = c1r <= 1e-3
    show("C1, z0 + 1e-17 e_D", c1)
    print(f"C1: w.a {c1['pred']:.12e} against the run's last Delta - Delta0 {ref[-1]['dDelta']:.12e}, rel {c1r:.2e} "
          f"(<= 1e-3): {'PASS' if okC1 else 'FAIL'}", flush=True)
    j = int(np.argmax([abs(float(x)) for x in w]))
    ctx.prec = q.BC
    vj = [arb(HC2) * Va[i, j] for i in range(L)]
    zc2 = q.axpy(z0, q.to_parts(vj, L))
    c2 = frozen_coords(Va, w, fz.zdiff(zc2, z0, L), M, L)
    met2 = show(f"C2, z0 + 1e-18 v_{j} (|w_{j}| {abs(float(w[j])):.3e})", c2)
    fired = (c2["max"] > FBAR) and (abs(c2["pred"]) > DBAR)
    print(f"C2: must fail the bar in both parts: {'fired' if fired else 'DID NOT FIRE'} (bar {'met' if met2 else 'not met'})",
          flush=True)
    ok = ok and okC1 and fired
    out["C1"], out["C2"] = c1, c2
    json.dump(out, open(opt("json", "realstart/measure.json"), "w"), indent=1)
    print(f"realstart measure: {'checks and controls OK' if ok else 'a check or control is wrong'}; "
          f"{time.time() - t0:.0f} s; rc {0 if ok else 1}; {q.utc()}", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "fit":
        sys.exit(fit(args()[0]))
    if mode == "measure":
        sys.exit(measure(args()))
    raise SystemExit("modes: fit, measure")
