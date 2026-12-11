#!/usr/bin/env python3
"""#1153: one f64 Newton step of a frozen state, saved, with the exact directional derivative and the line search written out (no exact retry).

    python3 kf_step.py STATE.npz OUT_PREFIX [--threads 8] [--halvings 10] [--dz_from OUT_dz.npz] [--hp DIR]    (HP_DENSE_M_MAX >= M in the environment: the dense f64 Jacobian)
    python3 kf_step.py --selftest [--mutate=band|cut|dir|blocks]

Stages, each logged and its arrays saved as it ends (OUT_dz.npz, OUT_jvp.npz, OUT_line.npz):
 1. the step of the pilot's call 1 (driver.newton_step, "f64"); dz saved before anything else is done with it. max|dz|, |dz|, pivots.
 2. dz's p1 energy (sum of squared harmonic amplitudes, near_null.harmonics) as shares in k >= 0.9 M, 0.8 M <= k < 0.9 M, 0.9 kf <= k <= kf and k > kf; every field's shares in
    k/M bands [0, 0.5), [0.5, 0.8), [0.8, 0.9), [0.9, 1]; the five nodes holding most of dz's energy.
 3. the exact J dz in double-double (Solver.jvp, cut=True as jac_diag's linear model, and cut=False): per block (0..K, and the phase row) |F + J dz| / |F| (2-norms), the directional
    derivative F.(J dz) against -|F|^2 (ratio 1 for a Newton direction; dphi/dlam of |F|^2 / 2 at lam = 0), and |F + J dz| / |F| over all rows.
 4. the same jvp from a solver with kfreeze None: rows that differ between the frozen and the unfrozen J dz (must lie in the horizon block's p rows, the first M entries of block K),
    the p1 harmonics of dz above kf, and the largest difference in those rows.
 5. the residual of z + lam dz for lam = 1, 1/2, ... 2^-halvings: |F|_2 and max|F| and the pilot's Armijo test (|F|_2 <= (1 - 1e-4 lam) |F0|_2), per block at each lam; and the unfrozen
    residual at the lam with the smallest |F|_2.
--selftest plants a dz with known band shares and a J dz = -F + e with known per-block errors, and checks them to 1e-9; --mutate=band moves the 0.8 M edge to 0.7 M, cut puts the
cutoff 20 lower, dir flips the sign of F in the directional derivative, blocks shifts the block slicing by one block: each fails.
"""
import json
import os
import sys
import time

import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HP = os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp"))
sys.path.insert(0, os.path.join(HP, "i1153"))
sys.path.insert(0, HP)
from near_null import harmonics  # noqa: E402


def band_shares(dz, M, kf, mutate=""):
    """shares of the p1 energy of dz: (k >= 0.9 M, 0.8-0.9 M, 0.9 kf..kf, above kf), and the total"""
    h = harmonics(np.asarray(dz[:M], float), 1)
    lo = (0.7 if mutate == "band" else 0.8) * M
    kfc = kf - 20 if mutate == "cut" else kf
    tot = sum(a * a for a in h.values())
    f = lambda sel: sum(a * a for k, a in h.items() if sel(k)) / tot  # noqa: E731
    return (f(lambda k: k >= 0.9 * M), f(lambda k: lo <= k < 0.9 * M), f(lambda k: 0.9 * kfc <= k <= kfc), f(lambda k: k > kfc)), tot


def block_ratios(F, R, M, K, mutate=""):
    """per block 0..K and the phase row: 2-norm of R over 2-norm of F (R = F + J dz)"""
    out = []
    sh = 4 * M if mutate == "blocks" else 0
    for b in range(K + 1):
        sl = slice(b * 4 * M + sh, (b + 1) * 4 * M + sh)
        out.append(float(np.linalg.norm(R[sl]) / max(np.linalg.norm(F[sl]), 1e-300)))
    out.append(float(abs(R[-1]) / max(abs(F[-1]), 1e-300)))
    return out


def dir_ratio(F, JD, mutate=""):
    """F.(J dz) / (-|F|^2): 1 for an exact Newton direction"""
    return float(np.dot(-F if mutate == "dir" else F, JD) / -np.dot(F, F))


def selftest(mutate):
    M, kf, K = 64, 41, 3
    th = np.pi * np.arange(M) / M
    dz = np.zeros(8 * M)
    amps = {61: 0.0, 55: 0.5, 47: 0.4, 39: 1.0, 37: 0.6, 13: 0.8}   # 0.9 M = 57.6, 0.8 M = 51.2 (47 below it), 0.9 kf = 36.9; 55 and 47 lie above kf
    for k, a in amps.items():
        dz[:M] += a * np.cos(k * th)
    s, tot = band_shares(dz, M, kf, mutate)
    e = sum(a * a for a in amps.values())
    want = (0.0, 0.25 / e, (1.0 + 0.36) / e, (0.25 + 0.16) / e)
    ok = all(abs(x - y) < 1e-9 for x, y in zip(s, want)) and abs(tot - e) < 1e-9
    rng = np.random.default_rng(4)
    F = rng.standard_normal(4 * M * (K + 1) + 1)
    err = np.zeros_like(F)
    for b in range(K + 1):                                     # J dz = -F + e: block b off by (b + 1) / 10 of F's size
        err[b * 4 * M:(b + 1) * 4 * M] = 0.1 * (b + 1) * F[b * 4 * M:(b + 1) * 4 * M]
    err[-1] = 0.5 * F[-1]
    JD = -F + err
    r = block_ratios(F, F + JD, M, K, mutate)
    want_r = [0.1 * (b + 1) for b in range(K + 1)] + [0.5]
    ok &= all(abs(x - y) < 1e-9 for x, y in zip(r, want_r))
    d = dir_ratio(F, JD, mutate)
    want_d = 1 - float(np.dot(F, err) / np.dot(F, F))
    ok &= abs(d - want_d) < 1e-9
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}); shares {np.round(s, 4)}, block ratios {np.round(r, 3)}, dir ratio {d:.6f} ({want_d:.6f})")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    import pilot
    from hpkernel.driver import dd_add, dd_axpy, dd_norm, load, newton_step
    from near_null import layout
    path, out, threads = sys.argv[1], sys.argv[2], int(arg("--threads", 8))
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(path))
    M, kf = int(meta["M"]), int(meta["kfreeze"])
    t0 = time.time()
    lines = []

    def log(m):
        line = f"{time.strftime('%H:%M:%S', time.gmtime())} {m}"
        print(line, flush=True)
        lines.append(line)
        open(out + ".md", "w").write("# " + os.path.basename(path) + " f64 step, directional derivative and line search\n\n" + "\n".join(lines) + "\n")

    log(f"kf_step {os.path.basename(path)}: M {M}, kfreeze {kf}, threads {threads}, hp rev {pilot.git_rev()}, HP_DENSE_M_MAX {os.environ.get('HP_DENSE_M_MAX')}")
    A, kappa = float(meta.get("A", 1.45e-3)), float(meta.get("kappa", 5.5))
    ch = pilot.Chart(zh, zl, meta, threads, A, kappa, 0, 1e-30, 0.05, segs_t, iv, log)
    s, K = ch.s, (len(zh) - 1) // (4 * M) - 1
    if arg("--dz_from"):   # a saved step (or, in a dry run, a planted one): the solve is skipped, the residual is evaluated here
        d = np.load(arg("--dz_from"))
        dh, dl = np.asarray(d["dh"]), np.asarray(d["dl"])
        Fh, Fl = (np.asarray(x) for x in s.residual(zh, zl))
        pmin = pmax = float("nan")
    else:
        dh, dl, Fh, Fl, pmin, pmax, info = newton_step(s, zh, zl, "f64")
        dh, dl, Fh, Fl = (np.asarray(x) for x in (dh, dl, Fh, Fl))
        np.savez(out + "_dz.npz", dz=dh + dl, dh=dh, dl=dl, Fh=Fh, Fl=Fl)
    dz, F = dh + dl, Fh + Fl
    n0, n0_2 = float(dd_norm(Fh, Fl)), float(np.linalg.norm(F))
    log(f"1. f64 step ({time.time() - t0:.0f} s): max|F| {n0:.4e}, |F|_2 {n0_2:.4e}, |dz|_2 {np.linalg.norm(dz):.4e}, max|dz| {np.abs(dz).max():.6g} at index {int(np.abs(dz).argmax())}, "
        f"pivots {pmin:.2e}..{pmax:.2e}")
    sh, tot = band_shares(dz, M, kf, mutate)
    log(f"2. p1 energy of dz {tot:.4e}; shares: k >= 0.9 M {sh[0]:.4f}; 0.8-0.9 M {sh[1]:.4f}; within 10% of the cutoff {kf} (0.9 kf..kf) {sh[2]:.4f}; above kf {sh[3]:.2e}")
    edges = [0.0, 0.5, 0.8, 0.9, 1.0001]
    fields, nodes = {}, {}
    for name, st, par in layout(M, K):
        h = harmonics(dz[st:st + M], par)
        e = [sum(a * a for k, a in h.items() if edges[i] <= k / M < edges[i + 1]) for i in range(4)]
        f = name.split(".")[-1]
        fields[f] = np.add(fields.get(f, 0), e)
        nodes[name] = sum(e)
    allE = sum(v.sum() for v in fields.values())
    log("   field shares of dz's energy by k/M [0,.5) [.5,.8) [.8,.9) [.9,1]: " + "; ".join(f"{f} " + " ".join(f"{x / allE:.3f}" for x in v) for f, v in fields.items()))
    log("   blocks holding most of dz's energy: " + ", ".join(f"{n} {v / allE:.3f}" for n, v in sorted(nodes.items(), key=lambda kv: -kv[1])[:5]))
    # 3. exact J dz
    res = {}
    for cut in (True, False):
        t1 = time.time()
        Jh, Jl = (np.asarray(x) for x in s.jvp(zh, zl, dh, dl, cut=cut)[:2])
        Rh, Rl = dd_axpy(1.0, Jh, Jl, Fh, Fl)
        R, JD = np.asarray(Rh) + np.asarray(Rl), Jh + Jl
        br = block_ratios(F, R, M, K, mutate)
        dr = dir_ratio(F, JD, mutate)
        res[cut] = (Jh, Jl)
        np.savez(out + f"_jvp_cut{int(cut)}.npz", Jh=Jh, Jl=Jl)
        log(f"3. jvp cut={cut} ({time.time() - t1:.0f} s): |F + J dz|_2 / |F|_2 {np.linalg.norm(R) / n0_2:.4e}, max|F + J dz| {dd_norm(Rh, Rl):.4e}; directional derivative F.(J dz) / (-|F|^2) = {dr:.6f}")
        log("   per block |F_b + (J dz)_b| / |F_b|: " + " ".join(f"{b}:{x:.3g}" for b, x in enumerate(br[:-1])) + f" phase:{br[-1]:.3g}")
    # 4. the freeze projector
    m2 = dict(meta)
    m2["kfreeze"] = None
    ch2 = pilot.Chart(zh, zl, m2, threads, A, kappa, 0, 1e-30, 0.05, segs_t, iv, log)
    s2 = ch2.s
    J2h, J2l = (np.asarray(x) for x in s2.jvp(zh, zl, dh, dl, cut=True)[:2])
    J1 = res[True][0] + res[True][1]
    J2 = J2h + J2l
    lo = K * 4 * M
    dif = np.nonzero(J1 != J2)[0]
    outside = dif[(dif < lo) | (dif >= lo + M)]
    hdz = harmonics(dz[:M], 1)
    log(f"4. jvp with the freeze on and off, along dz: rows that differ {len(dif)}, outside the horizon block's p rows {len(outside)}; max|dz p1 above kf| {max([a for k, a in hdz.items() if k > kf] or [0]):.2e}; "
        f"largest difference in those rows {np.abs(J1[lo:lo + M] - J2[lo:lo + M]).max():.3e} (frozen {np.abs(J1[lo:lo + M]).max():.3e}, unfrozen {np.abs(J2[lo:lo + M]).max():.3e})")
    # 5. the line search
    lam, best, rows = 1.0, (np.inf, 0.0, None), []
    for h in range(int(arg("--halvings", 10)) + 1):
        th, tl = dd_axpy(lam, dh, dl, zh, zl)
        Th, Tl = s.residual(th, tl)
        T = np.asarray(Th) + np.asarray(Tl)
        n2 = float(np.linalg.norm(T))
        pb = [float(np.abs(T[b * 4 * M:(b + 1) * 4 * M]).max()) for b in range(K + 1)]
        rows.append((lam, n2, float(dd_norm(Th, Tl)), pb))
        log(f"5. lam 2^-{h}: |F|_2 {n2:.4e} ({n2 / n0_2:.4f} of {n0_2:.4e}; Armijo {'met' if n2 <= (1 - 1e-4 * lam) * n0_2 else 'not met'}), max|F| {rows[-1][2]:.4e}; per block max: "
            + " ".join(f"{b}:{x:.2g}" for b, x in enumerate(pb)))
        if n2 < best[0]:
            best = (n2, lam, (th, tl))
        lam *= 0.5
    np.savez(out + "_line.npz", lam=[r[0] for r in rows], n2=[r[1] for r in rows], nmax=[r[2] for r in rows], blocks=[r[3] for r in rows])
    bh, bl = best[2]
    Uh, Ul = s2.residual(bh, bl)
    U = np.asarray(Uh) + np.asarray(Ul)
    ub = int(np.abs(U[:-1]).argmax()) // (4 * M)
    log(f"   best lam {best[1]:g}: frozen |F|_2 {best[0]:.4e}; unfrozen at that point: |F|_2 {np.linalg.norm(U):.4e}, max|F| {np.abs(U).max():.4e} (block {ub}); "
        f"unfrozen horizon p rows max {np.abs(U[lo:lo + M]).max():.4e}; their harmonics above kf: " + f"{max([a for k, a in harmonics(U[lo:lo + M], 1).items() if k > kf] or [0]):.3e}")
    log(f"done ({time.time() - t0:.0f} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
