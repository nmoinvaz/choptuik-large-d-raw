#!/usr/bin/env python3
"""#1230, t5's test: with the 24 near-null coordinates frozen at their true values, does the solve still need R_B?
Criteria, written before this script: criteria_rb.md (same folder).

  ~/venv-i1157/bin/python -I rb_test.py --planted=DIR --nmax=24 --ritz_k=28 [--cache=rb_F.json --reuse=1] [--out=rb_test.json] --site=~/Source/site_i1129_n1
      [--mutate=kernel|rb|bar|wrongU|ctlV] [--bar=1.144e-25] [--ctl_seed=7] [--wt=DIR]

DIR is a checkout of the raw repository's I1129-mac/planted (the scripts planted_s2.py, freeze.py, basin.py, held.py, ... and start/D1000_zJ0.5.npz,
s2/K_D1000.npz, s2/z0_hpeq_D1000.json). planted_s2.py puts /Users/nathan/Source/choptuik-1129/hp (a worktree of wip/i1129-factored) on sys.path.
At z0: R_B = F_full(ks 1517, a 8) - F_noB(ks 498, a 2) from hp (two F evaluations); K, V, U, P from freeze.py (n 24); r_proj = max|(I - U U^T) R_B|;
shift = e_D^T P K^-1 (I - U U^T) R_B. Exit 0 iff every gate check (K1, K2, V1, I1, B1, C1) passes; the pass rule's verdict is printed apart.
Mutations (each must fail the check it names, rc 1): kernel (K1), rb (K2), bar (V1), wrongU (I1), ctlV (C1)."""
import json
import os
import subprocess
import sys
import time

import numpy as np


def arg(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


# #1129's a1_step.py reads --mutate= at import and accepts only its own values, so this script takes its mutation first
# and removes the flag from argv before those modules load
MUT = arg("mutate", "")
sys.argv = [a for a in sys.argv if not a.startswith("--mutate=")]
PLANTED = arg("planted", None)
if PLANTED is None:
    raise SystemExit("--planted=DIR is required")
PLANTED = os.path.abspath(PLANTED)
sys.path.insert(0, PLANTED)
SITE = arg("site", None)
if SITE:
    # the one-node-capable hpkernel built from the #1129 branch; -I ignores PYTHONPATH
    sys.path.insert(0, os.path.abspath(os.path.expanduser(SITE)))
import flint  # noqa: E402
from flint import arb, arb_mat, ctx  # noqa: E402
import planted_s2 as q  # noqa: E402
import basin as b  # noqa: E402
import freeze as fz  # noqa: E402

SHIFT_BAR, RATIO_BAR, CTL_BAR = 1e-26, 1e-27, 1e-20
K1_BAR, K2_BAR, I1_BAR, B1_TOL = 1e-100, 1e-70, 1e-30, 1e-12
FAILS = []


def check(name, ok, detail):
    print(("ok   " if ok else "FAIL ") + f"{name}: {detail}", flush=True)
    if not ok:
        FAILS.append(name)


def proj(Ua, R):
    """(I - U U^T) R at 640 bits"""
    ctx.prec = q.BK
    f = arb_mat(len(R), 1, list(R))
    if Ua is not None:
        f = f - Ua * (Ua.transpose() * f)
    return [f[i, 0] for i in range(len(R))]


def fl(x):
    return float(x.mid())


def quantities(label, Ki, Va, Ua, info, RB, L):
    """the reported quantities of one V"""
    Rmax = q.amax(RB)
    iR = max(range(L), key=lambda i: abs(fl(RB[i])))
    pR = proj(Ua, RB)
    rproj = max(abs(fl(x)) for x in pR)
    d_p = fz.pstep(Ki, Va, pR, L)
    d_r = fz.pstep(Ki, Va, RB, L)
    shift, shift_raw = -fl(d_p[L - 1]), -fl(d_r[L - 1])
    ctx.prec = q.BK
    idrel = abs(fl(d_p[L - 1] - d_r[L - 1])) / max(abs(fl(d_r[L - 1])), 1e-300)
    gP = info["gainP"]
    print(f"{label}: n {info['n']}; max|R_B| {Rmax:.4e} (row {iR}); r_proj = max|(I-UU^T)R_B| {rproj:.4e}, ratio {rproj / Rmax:.4e}; "
          f"shift e_D^T P K^-1 (I-UU^T) R_B {shift:+.4e}; same from R_B {shift_raw:+.4e} (relative difference {idrel:.2e}); "
          f"gain_P {gP:.4e}, gain_P x r_proj {gP * rproj:.4e}, gain_P x max|R_B| {gP * Rmax:.4e}", flush=True)
    return dict(n=info["n"], Rmax=Rmax, row=iR, rproj=rproj, ratio=rproj / Rmax, shift=shift, shift_raw=shift_raw, idrel=idrel,
                gainP=gP, bound=gP * rproj, bound_raw=gP * Rmax, sigma_n=info["sigma_n"], sigma_n1=info["sigma_n1"],
                vDelta2=info["vDelta2"])


def main():
    t0 = time.time()
    start = os.path.join(PLANTED, "start", "D1000_zJ0.5.npz")
    kpath = os.path.join(PLANTED, "s2", "K_D1000.npz")
    refp = os.path.join(PLANTED, "s2", "z0_hpeq_D1000.json")
    wt = os.path.expanduser(arg("wt", "~/Source/choptuik-1129"))  # the worktree planted_s2.py puts on sys.path
    try:
        commit = subprocess.run(["git", "-C", wt, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError:
        commit = "?"
    print(f"rb_test start {q.utc()} UTC; mutate '{MUT or '-'}'; kernel {q.kernel_report()}; "
          f"python-flint {flint.__version__}; worktree {wt} at {commit}; args {' '.join(sys.argv[1:])}", flush=True)
    import hpkernel
    print(f"hpkernel.__file__ {hpkernel.__file__}", flush=True)
    z0, mt, M, L, D, N, ksf = b.start(start)
    print(f"state {start}: D {mt['D_str']} N {N} M {M} L {L} kfreeze {mt['kfreeze']} kc {mt.get('kc')}; F_full ks {ksf} a {q.AF}, F_noB ks {N - 1} a {q.A0M}", flush=True)
    assert (M, L, N, ksf) == (48, 289, 499, 1517), (M, L, N, ksf)

    cache = arg("cache", None)
    ref = json.load(open(refp))
    if cache and os.path.exists(cache) and arg("reuse", "0") == "1":
        c = json.load(open(cache))
        FA, FF = q.from_strs(c["FA"]), q.from_strs(c["FF"])
        print(f"F rows read from {cache} (written {c['utc']} UTC by the same code; hpkernel {c['hpkernel']})", flush=True)
    else:
        sA, sF = q.solver(mt, D, N - 1, q.A0M), q.solver(mt, D, ksf, q.AF)
        t1 = time.time()
        FA = q.hp_rows(sA, z0)
        print(f"F_noB(z0) (ks {N - 1}, a {q.A0M}): max|F| {q.amax(FA):.4e}; {time.time() - t1:.0f} s", flush=True)
        t1 = time.time()
        FF = q.hp_rows(sF, z0)
        print(f"F_full(z0) (ks {ksf}, a {q.AF}): max|F| {q.amax(FF):.4e}; {time.time() - t1:.0f} s", flush=True)
        if cache:
            json.dump({"FA": q.strs(FA), "FF": q.strs(FF), "utc": q.utc(), "hpkernel": hpkernel.__file__}, open(cache, "w"))
    RB = q.sub(FF, FA)
    nz = [i for i in range(L) if abs(fl(RB[i])) > 0]
    print(f"R_B(z0) = F_full - F_noB: max|R_B| {q.amax(RB):.6e}; nonzero rows {min(nz)}..{max(nz)} ({len(nz)} of {L})", flush=True)

    # K1: the kernel's F_noB equals #1129's stored FA0 (its kernel: multidouble git 09f1118, multishoot 4.1.0)
    FAm = list(FA)
    if MUT == "kernel":
        ctx.prec = q.BC
        FAm[150] = FAm[150] + arb("1e-90")
    FA0 = q.from_strs(ref["FA0"])
    ctx.prec = q.BC
    k1 = max(abs(fl(x - y)) for x, y in zip(FAm, FA0))
    check("K1 kernel reproduces #1129's F_noB(z0)", k1 <= K1_BAR, f"max|F_noB mine - FA0 stored| {k1:.3e} (bar {K1_BAR:g})")
    # K2: R_B equals #1129's independent profile value RB1 + RB2
    RBm = list(RB)
    if MUT == "rb":
        ctx.prec = q.BC
        RBm = [x * arb("1.000001") for x in RBm]
    R1, R2 = q.from_strs(ref["RB1"]), q.from_strs(ref["RB2"])
    ctx.prec = q.BC
    k2 = max(abs(fl(x - (y + z))) for x, y, z in zip(RBm, R1, R2))
    check("K2 R_B(z0) equals #1129's RB1 + RB2", k2 <= K2_BAR, f"max|R_B mine - (RB1 + RB2)| {k2:.3e} (bar {K2_BAR:g}; #1129's own hp difference: 4.803e-127)")

    # K, V, U, P as the n 24 chord run formed them
    t1 = time.time()
    K, Ki, gain = fz.kmats(np.load(kpath), L)
    sv = fz.ritz(Ki, L, k=fz.RITZ_K)
    print("ritz: sigma " + ", ".join(f"{float(s):.4e}" for s, _ in sv) + f"; {time.time() - t1:.0f} s", flush=True)
    bar = 1e-30 if MUT == "bar" else float(arg("bar", "1.144e-25"))
    Va, Ua, w, info = fz.frozen(K, Ki, L, sv, bar)
    if Va is None:
        check("V1 V reproduces the n 24 chord run", False, f"frozen() returned no V: {info}")
        return finish(t0, None)
    n = info["n"]
    want = {"sigma_n": "5.223e-28", "sigma_n1": "2.505e-23", "vDelta2": "1.445e-09", "gainP": "2.334e+20"}
    got = {k: f"{info[k]:.3e}" for k in want}
    check("V1 V reproduces the n 24 chord run", n == 24 and got == want, f"n {n} (24), " + ", ".join(f"{k} {got[k]} ({want[k]})" for k in want))
    if MUT == "wrongU":
        Vl = [v for _, v in sv[: n - 1]] + [sv[n][1]]
        KV = K * fz.amat(Vl, L)
        U = fz.orth([[fz.mpm(KV[i, c]) for i in range(L)] for c in range(n)])
        Ua = fz.amat(U, L)

    res = {"main": quantities("V from K", Ki, Va, Ua, info, RB, L)}
    m = res["main"]
    check("I1 shift from (I-UU^T)R_B equals shift from R_B", m["idrel"] <= I1_BAR, f"relative difference {m['idrel']:.2e} (bar {I1_BAR:g})")
    check("B1 freeze.py's bound |shift| <= gain_P r_proj", abs(m["shift"]) <= m["bound"] * (1 + B1_TOL), f"|shift| {abs(m['shift']):.4e} <= {m['bound']:.4e}")

    # control: V random orthonormal, same n (freeze.py's --vctl=random, seed 7)
    # freeze.frozen fixes the seed at 7; --ctl_seed=N swaps it for the duration of this call only
    cseed = int(arg("ctl_seed", "7"))
    rng0 = fz.np.random.default_rng
    fz.np.random.default_rng = lambda _s: rng0(cseed)
    try:
        Vc, Uc, _, infoc = fz.frozen(K, Ki, L, sv, bar, vctl="random")
    finally:
        fz.np.random.default_rng = rng0
    if MUT == "ctlV":
        Vc, Uc = Va, Ua
    res["control"] = quantities(f"control, V random (seed {cseed})", Ki, Vc, Uc, infoc, RB, L)
    c = res["control"]
    check("C1 control: random V gives |shift| > 1e-20", abs(c["shift"]) > CTL_BAR, f"|shift| {abs(c['shift']):.4e} (must exceed {CTL_BAR:g})")

    # the pass rule
    okshift, okratio = abs(m["shift"]) <= SHIFT_BAR, m["ratio"] <= RATIO_BAR
    okabs = m["rproj"] <= RATIO_BAR
    okgp = m["bound"] <= RATIO_BAR
    print(f"pass rule (t5): |shift| {abs(m['shift']):.4e} <= {SHIFT_BAR:g}: {okshift}; r_proj/max|R_B| {m['ratio']:.4e} <= {RATIO_BAR:g}: {okratio}", flush=True)
    print(f"  other reading: absolute r_proj {m['rproj']:.4e} <= {RATIO_BAR:g}: {okabs}; freeze.py's criterion ii, gain_P x r_proj {m['bound']:.4e} <= {RATIO_BAR:g}: {okgp}", flush=True)
    res["rule"] = dict(shift_ok=okshift, ratio_ok=okratio, abs_ok=okabs, gainp_ok=okgp, verdict="PASS" if okshift and okratio else "FAIL")
    res["checks_failed"] = list(FAILS)
    return finish(t0, res)


def finish(t0, res):
    if res is not None and arg("out", None):  # written with its failed checks listed (checks_failed), a failed control is a result
        json.dump(res, open(arg("out", None), "w"), indent=1)
    if res is not None:
        print(f"verdict of the pass rule: {res['rule']['verdict']} (band 1 {'can' if res['rule']['verdict'] == 'PASS' else 'cannot'} be dropped with the 24 coordinates frozen at true values)", flush=True)
    print(f"rb_test{(' --mutate=' + MUT) if MUT else ''}: {'FAIL ' + ', '.join(FAILS) if FAILS else 'all gate checks pass'}; {time.time() - t0:.0f} s; rc {1 if FAILS else 0}; {q.utc()} UTC", flush=True)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
