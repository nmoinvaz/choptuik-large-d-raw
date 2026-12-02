"""#1129 held item (raw README, "Held item", criteria written before any run of it): the planted D 1e3 solve with
p1's top harmonics held at their planted values by hp's kfreeze c, released one harmonic per stage. The stage's
planted residual is F_p(c)(z) = F(c)(z) - F(c)(z0), F(c) hp's full form-S system (ks_f, a 8) with kfreeze c; F summed
at 1024 bits, J^-1 at 640 (planted_s2's BC and BK).
Usage (from this folder):
  held.py h0 START.npz ITER.npz [--c=13] [--cctl=31]
      Check H0: F_p(c)'s horizon p rows at ITER against Pi_high(c)(p1(ITER) - p1(z0)) in the odd harmonics
      c+2..M-1, bar 1e-30 relative to the largest of those harmonics (hstep.py's transform, at 120 digits). Control:
      F_p(cctl)'s rows must differ from it in c+2..cctl by more than 1e-6 relative. Exit 0 iff both do what they must.
  held.py h1 START.npz KFULL.npz [--c=31] [--cctl=13] [--parts=2]
      Check H1: J(c) in --parts parts at z0 against KFULL's J (eight parts) per entry, bar 1e-30 relative to the
      entry's column. Control: J(cctl) must differ from KFULL in the horizon p rows by more than 1e-6. Prints each
      J's Delta gain. Exit 0 iff both do what they must.
  held.py run START.npz --h0=H [--stages=13:31] [--parts=2] [--steps=8] [--hours=12] [--tag=T]
      Damped Newton from z0 + H e_Delta, a fresh J(c) at every iterate, stage by stage (c = 13, 15, ..., 31 for
      13:31; one value for a single stage). A stage ends when (i) |Delta - Delta0| <= 1e-25, (ii) gain max|F_p| <= 1e-27
      and (iii) the pending step's Delta part <= 1e-25. It fails by the floor rule (an accepted step that cut max|F_p|
      by less than 10x, (i)-(iii) unmet at the new iterate; once per run the stage goes on from there with J in four
      parts and a fresh step cap), the out rule (a pending step's Delta part above 1e-6), lambda below 2^-30, the step
      cap or the time cap. Exit 0 iff every stage meets (i)-(iii)."""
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

q, opt = b.q, b.opt
H0_BAR, CTL_BAR, H1_BAR, OUT_STEP, LAM_MIN = 1e-30, 1e-6, 1e-30, 1e-6, 2.0 ** -30


def solver_c(mt, D, ksf, c):
    q.KFREEZE = c
    return q.solver(mt, D, ksf, q.AF)


def jacp(s, z, parts):
    return np.array([np.asarray(p) for p in s.jacobian_s([np.ascontiguousarray(p) for p in z[:parts]], 0, None)])


def rows0(mt, M):
    """the horizon block's p rows: after p1, c0 and each node's p, m, c (model.rs, project_rows on block K)"""
    r0 = 3 * M * len(mt["nodes"])
    return r0, r0 + M


def harm_mp(f, M):
    """odd-harmonic coefficients c_k = (2/M) sum_j f_j e^{-i k theta_j}, theta_j = pi j / M (hstep.py's transform)"""
    th = [mp.pi * j / M for j in range(M)]
    return {k: mp.fsum(f[j] * mp.expj(-k * th[j]) for j in range(M)) * 2 / M for k in range(1, M, 2)}


def harm_np(f, M):
    j = np.arange(M)
    return {k: abs(np.sum(f * np.exp(-1j * k * np.pi * j / M))) * 2 / M for k in range(1, M, 2)}


def mpv(x):
    return mp.mpf(x.mid().str(110, radius=False))


def mode_h0(path, ip):
    mp.mp.dps = 120
    z0, mt, M, L, D, N, ksf = b.start(path)
    c, cc = int(opt("c", "13")), int(opt("cctl", "31"))
    b.head("h0", path, mt, ksf, N)
    z1 = b.load_iter(ip)
    r0, r1 = rows0(mt, M)
    p1d = [mp.fsum(mp.mpf(float(p[i])) for p in z1) - mp.fsum(mp.mpf(float(p[i])) for p in z0) for i in range(M)]
    cP = harm_mp(p1d, M)
    out, Fc = {}, {}
    for cut in (c, cc):
        t0 = time.time()
        s = solver_c(mt, D, ksf, cut)
        Fz, F0 = q.hp_rows(s, z1), q.hp_rows(s, z0)
        Fc[cut] = Fz
        Fp = q.sub(Fz, F0)
        out[cut] = harm_mp([mpv(x) for x in Fp[r0:r1]], M)
        print(f"kfreeze {cut}: F_p rows {r0}..{r1 - 1}; {time.time() - t0:.0f} s", flush=True)
    ctx.prec = q.BC
    dif = [i for i in range(L) if abs(float((Fc[c][i] - Fc[cc][i]).mid())) > 0]
    print(f"rows where F({c}) and F({cc}) differ at {os.path.basename(ip)}: {len(dif)}, "
          f"{min(dif) if dif else '-'}..{max(dif) if dif else '-'} (the horizon p rows are {r0}..{r1 - 1})", flush=True)
    ks = [k for k in cP if k > c]
    ref = max(abs(cP[k]) for k in ks)
    err = max(abs(out[c][k] - cP[k]) for k in ks)
    ok = err / ref <= H0_BAR
    kc = [k for k in ks if k <= cc]
    refc = max(abs(cP[k]) for k in kc)
    errc = max(abs(out[cc][k] - cP[k]) for k in kc)
    fired = errc / refc > CTL_BAR
    print("p1(ITER) - p1(z0) by harmonic: " + ", ".join(f"k {k} {float(abs(cP[k])):.3e}" for k in ks), flush=True)
    print(f"H0: kfreeze {c}, harmonics {ks[0]}..{ks[-1]}: max|c_k(F_p rows) - c_k(p1 change)| {float(err):.3e}, "
          f"relative {float(err / ref):.3e} (bar {H0_BAR:g}): {'PASS' if ok else 'FAIL'}", flush=True)
    print(f"H0 control: kfreeze {cc}, harmonics {kc[0]}..{kc[-1]}: relative {float(errc / refc):.3e} (must exceed "
          f"{CTL_BAR:g}): {'fired' if fired else 'did not fire'}; {q.utc()}", flush=True)
    return 0 if ok and fired else 1


def jac_diff(JA, Kf, L, rows=None):
    """max over entries of |J - J_full| / max|column of J_full|, at 640 bits"""
    ctx.prec = q.BK
    rr = range(L) if rows is None else rows
    worst, at = 0.0, None
    for j in range(L):
        full = [sum((arb(float(Kf[p, i, j])) for p in range(Kf.shape[0])), arb(0)) for i in range(L)]
        nrm = max(abs(float(x.mid())) for x in full)
        if nrm == 0:
            continue
        for i in rr:
            v = sum((arb(float(JA[p, i, j])) for p in range(JA.shape[0])), arb(0))
            r = abs(float((v - full[i]).mid())) / nrm
            if r > worst:
                worst, at = r, (i, j)
    return worst, at


def mode_h1(path, kpath):
    z0, mt, M, L, D, N, ksf = b.start(path)
    c, cc, parts = int(opt("c", "31")), int(opt("cctl", "13")), int(opt("parts", "2"))
    b.head("h1", path, mt, ksf, N)
    Kf = np.load(kpath)["JA"]
    r0, r1 = rows0(mt, M)
    res = {}
    for cut in (c, cc):
        t0 = time.time()
        J = jacp(solver_c(mt, D, ksf, cut), z0, parts)
        tJ = time.time() - t0
        _, gain, _ = q.kinv(b.kfile(J, mt), L)
        allw, at = jac_diff(J, Kf, L)
        hw, hat = jac_diff(J, Kf, L, range(r0, r1))
        ow, oat = jac_diff(J, Kf, L, [i for i in range(L) if not r0 <= i < r1])
        res[cut] = (allw, hw, ow)
        print(f"J(kfreeze {cut}) in {parts} parts: {tJ:.0f} s; Delta gain {gain:.4e}; against J_full (kfreeze "
              f"{mt['kfreeze']}): all rows {allw:.3e} at {at}, horizon p rows {hw:.3e} at {hat}, other rows {ow:.3e} "
              f"at {oat}", flush=True)
    ok = res[c][0] <= H1_BAR
    fired = res[cc][1] > CTL_BAR
    print(f"H1: J(kfreeze {c}) in {parts} parts against J_full, per entry relative to its column: {res[c][0]:.3e} "
          f"(bar {H1_BAR:g}): {'PASS' if ok else 'FAIL'}", flush=True)
    print(f"H1 control: J(kfreeze {cc}) in the horizon p rows {res[cc][1]:.3e} (must exceed {CTL_BAR:g}): "
          f"{'fired' if fired else 'did not fire'}; {q.utc()}", flush=True)
    return 0 if ok and fired else 1


def p1_moves(d, M, c):
    h = harm_np(np.array([float(x.mid()) for x in d[:M]]), M)
    return max((v for k, v in h.items() if k > c), default=0.0), max((v for k, v in h.items() if k <= c), default=0.0)


def mode_run(path):
    z0, mt, M, L, D, N, ksf = b.start(path)
    h = float(opt("h0", "1e-17"))
    st = opt("stages", "13:31")
    stages = list(range(int(st.split(":")[0]), int(st.split(":")[1]) + 1, 2)) if ":" in st else [int(st)]
    parts, steps, hours = int(opt("parts", "2")), int(opt("steps", "8")), float(opt("hours", "12"))
    tag = opt("tag", f"held_D{mt['D_str']}_h{h:+.0e}_c{stages[0]}")
    hdir = opt("hdir", os.path.join(b.q.HERE, "held"))
    os.makedirs(hdir, exist_ok=True)
    b.head("run", path, mt, ksf, N)
    print(f"stages {stages}; J in {parts} parts; h0 {h:+.0e}; cap {steps} steps per stage, {hours} h", flush=True)
    t0 = time.time()
    ctx.prec = q.BC
    D0 = q.psum(z0, L - 1)
    e = np.zeros(L)
    e[L - 1] = h
    z = q.axpy(z0, [e] + [np.zeros(L)] * 7)
    log = open(os.path.join(hdir, f"{tag}.jsonl"), "w")
    verdict, retried, nJ, nF = None, False, 0, 0
    for c in stages:
        t1 = time.time()
        sF = solver_c(mt, D, ksf, c)
        F0 = q.hp_rows(sF, z0)
        Fp = q.sub(q.hp_rows(sF, z), F0)
        nF += 2
        print(f"stage kfreeze {c}: F(z0) and F(z) {time.time() - t1:.0f} s", flush=True)
        n, cut, pp, cap = 0, None, parts, steps
        while True:
            t1 = time.time()
            b.save_o(os.path.join(hdir, f"{tag}_c{c}_it{n}.npz"), z, mt)
            JA = jacp(sF, z, pp)
            nJ += 1
            tJ = time.time() - t1
            Ki, gain, _ = q.kinv(b.kfile(JA, mt), L)
            ctx.prec = q.BC
            dD = float((q.psum(z, L - 1) - D0).mid())
            fm = q.amax(Fp)
            d = b.step(Ki, Fp, L)
            _, sD, nd = b.norms(d, M)
            met = abs(dD) <= q.D_BAR and gain * fm <= q.G_BAR and abs(sD) <= q.D_BAR
            hi, lo = p1_moves(d, M, c)
            r = {"stage": c, "it": n, "parts": pp, "dDelta": dD, "maxF": fm, "gain": gain, "bound": gain * fm,
                 "step_Delta": sD, "step_max": nd, "p1_above_c": hi, "p1_upto_c": lo, "cut": cut, "J_sec": tJ}
            stop = None
            if met:
                stop = "met"
            elif cut is not None and cut < 10:
                if pp == 2 and not retried:
                    r.update({"note": "floor in 2 parts; J in 4 parts from here", "utc": q.utc()})
                    log.write(json.dumps(r) + "\n")
                    log.flush()
                    print(f"  stage {c} it {n}: floor (cut {cut:.2f}x) with J in 2 parts; going on with J in 4 parts "
                          f"from this iterate, {steps} more steps at most", flush=True)
                    retried, pp, cap, cut = True, 4, n + steps, None
                    continue
                else:
                    stop = f"floor (cut {cut:.2f}x)"
            if stop is None and not met:
                if abs(sD) > OUT_STEP or not math.isfinite(sD):
                    stop = f"out (pending Delta step {sD:+.3e})"
                elif n >= cap:
                    stop = "cap (steps)"
                elif time.time() - t0 > hours * 3600:
                    stop = "cap (time)"
            if stop is not None:
                r["utc"] = q.utc()
                log.write(json.dumps(r) + "\n")
                log.flush()
                print(f"  stage {c} it {n}: Delta - Delta0 {dD:+.6e}; max|F_p| {fm:.3e}; gain {gain:.3e}; pending "
                      f"Delta {sD:+.3e}; p1 step above c {hi:.2e}, up to c {lo:.2e}; J ({pp} parts) {tJ:.0f} s; "
                      f"{stop}; {q.utc()}", flush=True)
                if stop != "met":
                    verdict = f"stage {c}: {stop}"
                break
            lam, lams, tF = 1.0, [], 0.0
            while True:
                t2 = time.time()
                zt = q.axpy(z, q.to_parts([lam * v for v in d], L))
                try:
                    Ft = q.sub(q.hp_rows(sF, zt), F0)
                    nb = b.norms(b.step(Ki, Ft, L), M)[2]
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
            print(f"  stage {c} it {n}: Delta - Delta0 {dD:+.6e}; max|F_p| {fm:.3e}; gain {gain:.3e}; step Delta "
                  f"{sD:+.3e}, max {nd:.3e}; p1 step above c {hi:.2e}, up to c {lo:.2e}; lambda {lam:g} after "
                  f"{len(lams)} trial(s); J ({pp} parts) {tJ:.0f} s, F {tF:.0f} s; {q.utc()}", flush=True)
            if lam < LAM_MIN:
                verdict = f"stage {c}: lambda below 2^-30"
                break
            cut = fm / q.amax(Ft) if q.amax(Ft) > 0 else math.inf
            z, Fp, n = zt, Ft, n + 1
        if verdict:
            break
    log.close()
    ok = verdict is None
    print(f"held {tag}: {'all stages met (i)-(iii)' if ok else verdict}; {nJ} J, {nF} F; {time.time() - t0:.0f} s; "
          f"rc {0 if ok else 1}; {q.utc()}", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    m = sys.argv[1]
    a = [x for x in sys.argv[2:] if not x.startswith("--")]
    sys.exit({"h0": lambda: mode_h0(*a), "h1": lambda: mode_h1(*a), "run": lambda: mode_run(*a)}[m]())
