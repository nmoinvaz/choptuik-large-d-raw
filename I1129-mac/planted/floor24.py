"""#1129 configuration 4b's floor (raw README, "The n 24 floor", written before this run): a diagnostic of the residual
at chord_h1e-17_n24's last iterate. No bar on the method; the run's FAIL stands.
F_p(z) = F(z) - F(z0) (freeze.py's full system). At it 1, it 2, z3 = z2 + d2 (d2 the n 24 chord step from it 2) and
z0 + HN e_D it prints max|F_p| and its row, max|J_full (z - z0)|, the remainder max|F_p - J_full (z - z0)|,
max|(J_full - K)(z - z0)|, max|(I - UU^T) F_p|, gain_P times that and the next chord step's Delta part.
Check: max|F_p| at it 1 and it 2 and d2's Delta part equal the run's jsonl values to 10 digits.
Control (same run): it 1's max|F_p| against it 2's reference must fail.
Usage (from this folder): floor24.py START.npz K.npz KFULL.npz [--tag=chord_h1e-17_n24] [--rk=28] [--sbar=1.144e-25]
    [--hn=1e-100]
Exit 0 iff the check passes and the control fails."""
import json
import os
import sys
import time

import numpy as np
from flint import arb_mat, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basin as b  # noqa: E402
import freeze as fz  # noqa: E402

q, opt = b.q, b.opt
TOL = 1e-10


def mv(A, v, L):
    ctx.prec = q.BC
    r = A * arb_mat(L, 1, list(v))
    return [r[i, 0] for i in range(L)]


def dz(z, z0, L):
    ctx.prec = q.BC
    return [q.psum(z, i) - q.psum(z0, i) for i in range(L)]


def amx(v):
    a = [abs(float(x.mid())) for x in v]
    i = int(np.argmax(a))
    return a[i], i


def rel(a, r):
    return abs(a / r - 1)


def report(name, Fp, z, z0, Jf, K, Ki, Va, Ua, gP, L, M):
    ctx.prec = q.BC
    dl = dz(z, z0, L)
    Jd, Kd = mv(Jf, dl, L), mv(K, dl, L)
    ctx.prec = q.BC
    mF, iF = amx(Fp)
    mJ, _ = amx(Jd)
    mR, iR = amx([f - j for f, j in zip(Fp, Jd)])
    mJK, iJK = amx([j - k for j, k in zip(Jd, Kd)])
    mP = fz.presid(Ua, Fp, L)
    d = fz.pstep(Ki, Va, Fp, L)
    _, sD, nd = b.norms(d, M)
    dD = float(dl[L - 1].mid())
    print(f"{name}: Delta - Delta0 {dD:+.6e}; max|F_p| {mF:.16e} (row {iF}, block {iF // M}); "
          f"max|J_full dz| {mJ:.4e}; remainder max|F_p - J_full dz| {mR:.4e} (row {iR}, block {iR // M}); "
          f"max|(J_full - K) dz| {mJK:.4e} (row {iJK}); max|(I-UU^T)F_p| {mP:.4e}, gain_P x {gP * mP:.4e}; "
          f"next step Delta {sD:+.16e}, max {nd:.4e}; {q.utc()}", flush=True)
    return {"name": name, "dDelta": dD, "maxF": mF, "row": iF, "maxJdz": mJ, "rem": mR, "rem_row": iR, "JK": mJK,
            "maxF_P": mP, "bound": gP * mP, "step_Delta": sD, "step_max": nd, "d": d}


def main(a):
    t0 = time.time()
    path, kp, kfp = a[0], a[1], a[2]
    tag = opt("tag", "chord_h1e-17_n24")
    rk, sbar, hn = int(opt("rk", "28")), float(opt("sbar", "1.144e-25")), float(opt("hn", "1e-100"))
    fdir = os.path.join(q.HERE, "freeze")
    ref = [json.loads(ln) for ln in open(os.path.join(fdir, f"{tag}.jsonl"))]
    z0, mt, M, L, D, N, ksf = b.start(path)
    b.head("floor24", path, mt, ksf, N)
    fz.NMAX = 10 ** 6
    K, Ki, gain = fz.kmats(np.load(kp), L)
    sv = fz.ritz(Ki, L, k=rk)
    Va, Ua, w, info = fz.frozen(K, Ki, L, sv, sbar)
    gP = info["gainP"]
    print(f"V: n {info['n']}, sigma_n {info['sigma_n']:.4e}, sigma_n+1 {info['sigma_n1']:.4e}, gap {info['gap']:.3e}; "
          f"gain_P {gP:.4e}; {time.time() - t0:.0f} s", flush=True)
    Jf, _, gf = fz.kmats(np.load(kfp), L)
    sF = q.solver(mt, D, ksf, q.AF)
    t1 = time.time()
    F0 = q.hp_rows(sF, z0)
    out, zs = {}, {}
    for it in (1, 2):
        zs[it] = b.load_iter(os.path.join(fdir, f"{tag}_it{it}.npz"))
        Fp = q.sub(q.hp_rows(sF, zs[it]), F0)
        out[it] = report(f"it {it}", Fp, zs[it], z0, Jf, K, Ki, Va, Ua, gP, L, M)
    ctx.prec = q.BC
    d1 = dz(zs[2], zs[1], L)
    Jd1, Kd1 = mv(Jf, d1, L), mv(K, d1, L)
    ctx.prec = q.BC
    mJK1, iJK1 = amx([j - k for j, k in zip(Jd1, Kd1)])
    print(f"d1 = z2 - z1: max {amx(d1)[0]:.4e}; max|(J_full - K) d1| {mJK1:.4e} (row {iJK1}); max|J_full d1| "
          f"{amx(Jd1)[0]:.4e}", flush=True)
    z3 = q.axpy(zs[2], q.to_parts(out[2]["d"], L))
    Fp3 = q.sub(q.hp_rows(sF, z3), F0)
    out[3] = report("z3 (diagnostic)", Fp3, z3, z0, Jf, K, Ki, Va, Ua, gP, L, M)
    e = np.zeros(L)
    e[L - 1] = hn
    zn = q.axpy(z0, [e] + [np.zeros(L)] * 7)
    Fpn = q.sub(q.hp_rows(sF, zn), F0)
    lin = mv(Jf, dz(zn, z0, L), L)
    ctx.prec = q.BC
    mn, inn = amx([f - x for f, x in zip(Fpn, lin)])
    print(f"noise at z0 {hn:+.0e} e_D: max|F_p - J_full dz| {mn:.4e} (row {inn}, block {inn // M}); max|F_p| "
          f"{amx(Fpn)[0]:.4e}; F: 5 evaluations, {time.time() - t1:.0f} s", flush=True)
    c1 = rel(out[1]["maxF"], ref[1]["maxF"])
    c2 = rel(out[2]["maxF"], ref[2]["maxF"])
    c3 = rel(out[2]["step_Delta"], ref[2]["step_Delta"])
    ok = max(c1, c2, c3) <= TOL
    cc = rel(out[1]["maxF"], ref[2]["maxF"])
    fired = cc > TOL
    print(f"check: max|F_p| it 1 rel {c1:.2e}, it 2 rel {c2:.2e}, d2 Delta rel {c3:.2e} (tol {TOL:g}): "
          f"{'PASS' if ok else 'FAIL'}; control (it 1 against it 2's reference) rel {cc:.2e}: "
          f"{'fired' if fired else 'DID NOT FIRE'}", flush=True)
    rd = {k: {x: y for x, y in v.items() if x != "d"} for k, v in out.items()}
    rd["noise"] = {"hn": hn, "max": mn, "row": inn}
    rd["JK_d1"] = mJK1
    json.dump(rd, open(os.path.join(fdir, "floor24.json"), "w"), indent=1)
    print(f"floor24: {'check PASS, control fired' if ok and fired else 'check or control wrong'}; "
          f"{time.time() - t0:.0f} s; rc {0 if ok and fired else 1}; {q.utc()}", flush=True)
    return 0 if ok and fired else 1


if __name__ == "__main__":
    sys.exit(main([x for x in sys.argv[1:] if not x.startswith("--")]))
