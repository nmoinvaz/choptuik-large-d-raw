"""#1129 basin item (raw README, "Basin item", criteria written before any run of it): the chord and damped Newton on
hp's full form-S system F(ks_f, a 8), planted at the start z0: F_p(z) = F(z) - F(z0). F summed at 1024 bits, K^-1 at
640 (planted_s2's BC and BK). ks_f defaults to ceil(1517 N/499); kfreeze to the start's meta.
Usage (from this folder):
  basin.py b0 START.npz K.npz ITER.npz JSONL [--it=0] [--bmut=kcol]
      Check B0: the chord step's Delta at ITER against next_dDelta of record --it of JSONL, bar 1e-6 relative.
      --bmut=kcol scales K's Delta column by 1 + 1e-3 and must fail. It scales each double part in float64, which
      also moves the column by about 6e-17 of its size off the scaling (kcolcheck.py). --bmut=kcolx scales the
      column exactly (at 640 bits, then split into eight parts): the step's Delta must come out as the record's
      divided by 1.001, relative 9.99e-4. Exit 0 iff the check (or the control) does what it must.
  basin.py kfull START.npz OUT.npz
      J_full(z0) from jacobian_s on the full solver, saved in kmat's format (eight parts, no B columns).
  basin.py b1 START.npz KFULL.npz K.npz ITER.npz
      Check B1: the chord steps of the two K at ITER agree to 1e-6 relative (max norm over z, and Delta's part).
  basin.py trunc START.npz
      max|F(ks_f + ceil(200 N/499)) - F(ks_f)| at z0, bar 1e-70.
  basin.py chord START.npz K.npz --h0=H [--steps=8] [--tag=T] [--bdir=DIR]
      z <- z - K^-1 F_p(z) from z0 + H e_Delta. Stops: both bars (|Delta - Delta0| <= 1e-25, gain max|F_p| <= 1e-27),
      out (a step whose Delta part exceeds 1e-6, or a non-finite residual), the floor rule (a cut below 10x) or the
      cap. Prints c = -(d_0[Delta] + H)/H^2 and theta_1 = |d_1|/|d_0| (max norm over z). Exit 0 if the bars are met,
      1 if not.
  basin.py newton START.npz --h0=H [--steps=30] [--hours=12] [--tag=T] [--bdir=DIR]
      Damped Newton, a fresh J_full at every iterate; lambda halved from 1 while the natural monotonicity test fails
      (|J^-1 F_p(z + lambda d)| > (1 - lambda/2)|d|, the current J). Fails below lambda 2^-30. Exit 0 iff both bars.
  basin.py rcheck START.npz K.npz ITER.npz [--bmut=colonly]
      Check R: the chord step with Delta's column of K and Delta itself scaled by 2^40 equals the unscaled step to
      1e-30 relative; colonly scales the column only and must differ by more than 1e-6."""
import sys
import os
import json
import math
import time

import numpy as np
from flint import arb, arb_mat, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import planted_s2 as q  # noqa: E402
from octo_corrector import load_o, save_o, o8  # noqa: E402
from band1_family import opt  # noqa: E402

OUT_STEP, B_BAR, R_BAR, R_CTL, LAM_MIN = 1e-6, 1e-6, 1e-30, 1e-6, 2.0 ** -30


def start(path):
    z0, mt, M, L, D, N = q.setup(path)
    q.KFREEZE = int(opt("kfreeze", str(mt["kfreeze"])))
    ksf = int(opt("ksf", str(math.ceil(q.KSF * N / 499))))
    return z0, mt, M, L, D, N, ksf


def head(mode, path, mt, ksf, N):
    print(f"basin {mode} start {q.utc()}; kernel {q.kernel_report()}; python-flint {q.flint.__version__}; "
          f"{os.path.basename(path)}: D {mt['D_str']} N {N} M {mt['M']} "
          f"kfreeze {q.KFREEZE} kc {q.KC}; full system ks {ksf} a {q.AF}; args {' '.join(sys.argv[2:])}", flush=True)


def load_iter(p):
    z8, _ = load_o(p)
    return [np.ascontiguousarray(v) for v in o8(z8)]


def step(Ki, Fp, L):
    ctx.prec = q.BK
    d = Ki * arb_mat(L, 1, [-v for v in Fp])
    return [d[i, 0] for i in range(L)]


def norms(dl, M):
    v = [abs(float(x.mid())) for x in dl]
    return [max(v[k * M:(k + 1) * M]) for k in range(6)], float(dl[-1].mid()), max(v)


def kfile(JA, mt):
    L = JA.shape[1]
    return {"JA": JA, "B": np.zeros((8, L, 0)), "cols": np.array([], dtype=int)}


def jac(s, z):
    return np.array([np.asarray(p) for p in s.jacobian_s([np.ascontiguousarray(p) for p in z], 0, None)])


def mode_b0(path, kpath, ip, jp):
    z0, mt, M, L, D, N, ksf = start(path)
    head("b0", path, mt, ksf, N)
    mut = opt("bmut", "")
    Kf = dict(np.load(kpath))
    if mut == "kcol":
        Kf["JA"] = Kf["JA"].copy()
        Kf["JA"][:, :, L - 1] *= 1 + 1e-3
        Kf["B"] = Kf["B"].copy()
        cols = [int(c) for c in Kf["cols"]]
        if L - 1 in cols:
            Kf["B"][:, :, cols.index(L - 1)] *= 1 + 1e-3
    if mut == "kcolx":
        ctx.prec = q.BK
        cols = [int(c) for c in Kf["cols"]]
        JA, Bm = Kf["JA"].copy(), Kf["B"].copy()
        v = []
        for i in range(L):
            x = sum((arb(float(JA[p, i, L - 1])) for p in range(JA.shape[0])), arb(0))
            if L - 1 in cols:
                x += sum((arb(float(Bm[p, i, cols.index(L - 1)])) for p in range(Bm.shape[0])), arb(0))
            v.append(x * arb(1001) / 1000)
        assert JA.shape[0] == 8
        JA[:, :, L - 1] = np.array(q.to_parts(v, L))
        if L - 1 in cols:
            Bm[:, :, cols.index(L - 1)] = 0
        Kf["JA"], Kf["B"] = JA, Bm
    Ki, gain, _ = q.kinv(Kf, L)
    sF = q.solver(mt, D, ksf, q.AF)
    t0 = time.time()
    Fp = q.sub(q.hp_rows(sF, load_iter(ip)), q.hp_rows(sF, z0))
    dl = step(Ki, Fp, L)
    it = int(opt("it", "0"))
    ref = [json.loads(x) for x in open(jp)][it]["next_dDelta"]
    got = float(dl[L - 1].mid())
    rel = abs(got - ref) / abs(ref)
    ok = rel <= B_BAR
    print(f"B0 at {os.path.basename(ip)}: step's Delta {got:+.12e}; record {ref:+.12e}; relative {rel:.2e} (bar "
          f"{B_BAR:g}): {'PASS' if ok else 'FAIL'}; {time.time() - t0:.0f} s", flush=True)
    if mut == "kcolx":
        print(f"mutation kcolx: {'fired' if not ok else 'did not fire'}; the step's Delta over the record's "
              f"{got / ref:.12f} (exact scaling predicts 1/1.001 = {1 / 1.001:.12f})", flush=True)
        return 0 if not ok else 1
    if mut:
        print(f"mutation {mut}: {'did not fire' if ok else 'fired'}", flush=True)
        return 1 if ok else 0
    return 0 if ok else 1


def mode_kfull(path, outp):
    z0, mt, M, L, D, N, ksf = start(path)
    head("kfull", path, mt, ksf, N)
    sF = q.solver(mt, D, ksf, q.AF)
    t0 = time.time()
    JA = jac(sF, z0)
    tj = time.time() - t0
    Kf = kfile(JA, mt)
    np.savez(outp, **Kf, h=0.0, guard="{}", meta=json.dumps(mt), ksf=ksf, kfreeze=q.KFREEZE, sec=tj)
    print(f"jacobian_s (full, ks {ksf} a {q.AF}): {tj:.0f} s; {JA.shape[0]} parts; saved {outp}", flush=True)
    q.kinv(Kf, L)
    return 0


def mode_b1(path, kfp, kp, ip):
    z0, mt, M, L, D, N, ksf = start(path)
    head("b1", path, mt, ksf, N)
    Kf, Kk = q.kinv(np.load(kfp), L), q.kinv(np.load(kp), L)
    sF = q.solver(mt, D, ksf, q.AF)
    Fp = q.sub(q.hp_rows(sF, load_iter(ip)), q.hp_rows(sF, z0))
    df, dk = step(Kf[0], Fp, L), step(Kk[0], Fp, L)
    ctx.prec = q.BK
    diff = max(abs(float((a - b).mid())) for a, b in zip(df, dk))
    big = max(abs(float(b.mid())) for b in dk)
    rD = abs(float((df[L - 1] - dk[L - 1]).mid())) / abs(float(dk[L - 1].mid()))
    ok = diff / big <= B_BAR and rD <= B_BAR
    print(f"B1 at {os.path.basename(ip)}: max|d_full - d_K| / max|d_K| {diff / big:.2e}; Delta's part {rD:.2e} "
          f"(d_K's {float(dk[L - 1].mid()):+.10e}); bar {B_BAR:g}: {'PASS' if ok else 'FAIL'}; gains {Kf[1]:.4e} "
          f"(full), {Kk[1]:.4e} (K)", flush=True)
    return 0 if ok else 1


def mode_trunc(path):
    z0, mt, M, L, D, N, ksf = start(path)
    head("trunc", path, mt, ksf, N)
    k2 = ksf + math.ceil(200 * N / 499)
    t0 = time.time()
    d = q.amax(q.sub(q.hp_rows(q.solver(mt, D, k2, q.AF), z0), q.hp_rows(q.solver(mt, D, ksf, q.AF), z0)))
    ok = d <= q.TR_BAR
    print(f"trunc: max|F(ks {k2}) - F(ks {ksf})| at z0 {d:.3e} (bar {q.TR_BAR:g}): {'PASS' if ok else 'FAIL'}; "
          f"{time.time() - t0:.0f} s", flush=True)
    return 0 if ok else 1


def run_dir():
    bdir = opt("bdir", os.path.join(q.HERE, "basin"))
    os.makedirs(bdir, exist_ok=True)
    return bdir


def bars(dD, fm, gain):
    return abs(dD) <= q.D_BAR and gain * fm <= q.G_BAR


def mode_chord(path, kpath):
    z0, mt, M, L, D, N, ksf = start(path)
    head("chord", path, mt, ksf, N)
    h = float(opt("h0", "1e-21"))
    steps = int(opt("steps", "8"))
    tag = opt("tag", f"chord_D{mt['D_str']}_h{h:+.0e}")
    bdir = run_dir()
    Ki, gain, _ = q.kinv(np.load(kpath), L)
    sF = q.solver(mt, D, ksf, q.AF)
    F0 = q.hp_rows(sF, z0)
    print(f"F(z0): max {q.amax(F0):.3e}", flush=True)
    ctx.prec = q.BC
    D0 = q.psum(z0, L - 1)
    e = np.zeros(L)
    e[L - 1] = h
    z = q.axpy(z0, [e] + [np.zeros(L)] * 7)
    log = open(os.path.join(bdir, f"{tag}.jsonl"), "w")
    prevF, prevd, verdict, ok, c, th1 = None, None, None, False, None, None
    for it in range(steps + 1):
        t1 = time.time()
        save_o(os.path.join(bdir, f"{tag}_it{it}.npz"), z, mt)
        try:
            Fz = q.hp_rows(sF, z)
        except ValueError as ex:
            verdict = f"out (residual: {ex})"
            break
        Fp = q.sub(Fz, F0)
        ctx.prec = q.BC
        dD = float((q.psum(z, L - 1) - D0).mid())
        fm = q.amax(Fp)
        ok = bars(dD, fm, gain)
        dl = step(Ki, Fp, L)
        bm, sD, dmax = norms(dl, M)
        th = dmax / prevd if prevd else None
        if it == 0:
            c = -(sD + h) / h ** 2
        if it == 1:
            th1 = th
        r = {"it": it, "dDelta": dD, "maxF": fm, "bound": gain * fm, "next_dDelta": sD, "step_max": dmax,
             "step_blocks": bm, "theta": th, "sec": time.time() - t1, "utc": q.utc()}
        log.write(json.dumps(r) + "\n")
        log.flush()
        print(f"  it {it}: Delta - Delta0 {dD:+.6e}; max|F_p| {fm:.3e}; gain max|F_p| {gain * fm:.3e}; next step: "
              f"Delta {sD:+.6e}, max {dmax:.3e} (p1 {bm[0]:.3e}){'' if th is None else f', theta {th:.3e}'}; "
              f"{r['sec']:.0f} s; {r['utc']}", flush=True)
        if ok:
            verdict = "both bars met"
            break
        if prevF is not None and fm > prevF / 10:
            verdict = f"floor rule (cut {prevF / fm:.2f}x)"
            break
        if abs(sD) > OUT_STEP or not math.isfinite(sD):
            verdict = f"out (next Delta step {sD:+.3e})"
            break
        if it == steps:
            verdict = "cap"
            break
        prevF, prevd = fm, dmax
        z = q.axpy(z, q.to_parts(dl, L))
    log.close()
    print(f"chord {tag}: h0 {h:+.0e}; c {c if c is None else f'{c:.4e}'}; theta_1 {th1 if th1 is None else f'{th1:.4e}'}; stopped at it {it} "
          f"({verdict}): {'IN (both bars)' if ok else 'not converged'}; rc {0 if ok else 1}; {q.utc()}", flush=True)
    return 0 if ok else 1


def mode_newton(path):
    z0, mt, M, L, D, N, ksf = start(path)
    head("newton", path, mt, ksf, N)
    h = float(opt("h0", "1e-17"))
    steps, hours = int(opt("steps", "30")), float(opt("hours", "12"))
    tag = opt("tag", f"newton_D{mt['D_str']}_h{h:+.0e}")
    bdir = run_dir()
    t0 = time.time()
    sF = q.solver(mt, D, ksf, q.AF)
    F0 = q.hp_rows(sF, z0)
    ctx.prec = q.BC
    D0 = q.psum(z0, L - 1)
    e = np.zeros(L)
    e[L - 1] = h
    z = q.axpy(z0, [e] + [np.zeros(L)] * 7)
    Fp = q.sub(q.hp_rows(sF, z), F0)
    log = open(os.path.join(bdir, f"{tag}.jsonl"), "w")
    ok, verdict, nF = False, None, 1
    for it in range(steps + 1):
        t1 = time.time()
        save_o(os.path.join(bdir, f"{tag}_it{it}.npz"), z, mt)
        JA = jac(sF, z)
        tJ = time.time() - t1
        Ki, gain, _ = q.kinv(kfile(JA, mt), L)
        ctx.prec = q.BC
        dD = float((q.psum(z, L - 1) - D0).mid())
        fm = q.amax(Fp)
        ok = bars(dD, fm, gain)
        r = {"it": it, "dDelta": dD, "maxF": fm, "gain": gain, "bound": gain * fm, "J_sec": tJ}
        if ok:
            verdict = "both bars met"
        elif it == steps:
            verdict = "cap (steps)"
        elif time.time() - t0 > hours * 3600:
            verdict = "cap (time)"
        if verdict:
            log.write(json.dumps({**r, "utc": q.utc()}) + "\n")
            print(f"  it {it}: Delta - Delta0 {dD:+.6e}; max|F_p| {fm:.3e}; gain max|F_p| {gain * fm:.3e}; J {tJ:.0f} s;"
                  f" {q.utc()}", flush=True)
            break
        d = step(Ki, Fp, L)
        _, sD, nd = norms(d, M)
        lam, lams, tF = 1.0, [], 0.0
        while True:
            t2 = time.time()
            zt = q.axpy(z, q.to_parts([lam * v for v in d], L))
            try:
                Ft = q.sub(q.hp_rows(sF, zt), F0)
                nb = norms(step(Ki, Ft, L), M)[2]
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
        r.update({"step_Delta": sD, "step_max": nd, "lambdas": lams, "F_sec": tF, "sec": time.time() - t1,
                  "utc": q.utc()})
        log.write(json.dumps(r) + "\n")
        log.flush()
        print(f"  it {it}: Delta - Delta0 {dD:+.6e}; max|F_p| {fm:.3e}; gain max|F_p| {gain * fm:.3e}; step Delta "
              f"{sD:+.3e}, max {nd:.3e}; lambda {lam:g} after {len(lams)} trial(s); J {tJ:.0f} s, F {tF:.0f} s; "
              f"{q.utc()}", flush=True)
        if lam < LAM_MIN:
            verdict = "failed (lambda below 2^-30)"
            break
        z, Fp = zt, Ft
    log.close()
    print(f"newton {tag}: h0 {h:+.0e}; stopped at it {it} ({verdict}): {'PASS' if ok else 'FAIL'}; {nF} F evaluations; "
          f"{time.time() - t0:.0f} s; rc {0 if ok else 1}; {q.utc()}", flush=True)
    return 0 if ok else 1


def mode_rcheck(path, kpath, ip):
    z0, mt, M, L, D, N, ksf = start(path)
    head("rcheck", path, mt, ksf, N)
    mut = opt("bmut", "")
    s = 2.0 ** 40
    Kf = np.load(kpath)
    Ki, _, _ = q.kinv(Kf, L)
    K2 = dict(Kf)
    K2["JA"] = Kf["JA"].copy()
    K2["JA"][:, :, L - 1] *= s
    K2["B"] = Kf["B"].copy()
    cols = [int(c) for c in Kf["cols"]]
    if L - 1 in cols:
        K2["B"][:, :, cols.index(L - 1)] *= s
    Ki2, _, _ = q.kinv(K2, L)
    sF = q.solver(mt, D, ksf, q.AF)
    Fp = q.sub(q.hp_rows(sF, load_iter(ip)), q.hp_rows(sF, z0))
    d, w = step(Ki, Fp, L), step(Ki2, Fp, L)
    ctx.prec = q.BK
    if mut != "colonly":
        w[L - 1] = w[L - 1] * s
    rmax = max(abs(float((a - b).mid())) for a, b in zip(d, w)) / max(abs(float(a.mid())) for a in d)
    rD = abs(float((d[L - 1] - w[L - 1]).mid())) / abs(float(d[L - 1].mid()))
    rel = max(rmax, rD)
    bar = R_CTL if mut == "colonly" else R_BAR
    ok = rel > bar if mut == "colonly" else rel <= bar
    print(f"R at {os.path.basename(ip)}{' (mutation colonly)' if mut else ''}: z steps' max relative difference "
          f"{rmax:.2e}, Delta's part {rD:.2e} ({'must exceed' if mut else 'bar'} {bar:g}): {'PASS' if ok else 'FAIL'}",
          flush=True)
    return 0 if ok else 1


def main():
    m, a = sys.argv[1], [x for x in sys.argv[2:] if not x.startswith("--")]
    if m == "b0":
        return mode_b0(*a[:4])
    if m == "kfull":
        return mode_kfull(*a[:2])
    if m == "b1":
        return mode_b1(*a[:4])
    if m == "trunc":
        return mode_trunc(a[0])
    if m == "chord":
        return mode_chord(*a[:2])
    if m == "newton":
        return mode_newton(a[0])
    if m == "rcheck":
        return mode_rcheck(*a[:3])
    raise SystemExit(f"unknown mode {m}")


if __name__ == "__main__":
    sys.exit(main())
