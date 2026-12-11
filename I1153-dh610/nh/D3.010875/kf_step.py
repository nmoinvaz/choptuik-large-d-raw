#!/usr/bin/env python3
"""#1153: one f64 Newton step of a frozen state, saved, with the line search written out (no exact retry).

    python3 kf_step.py STATE.npz OUT_PREFIX [--threads 8] [--halvings 10] [--hp DIR]    (HP_DENSE_M_MAX >= M in the environment: the dense f64 Jacobian)
    python3 kf_step.py --selftest [--mutate=band|cut]

Same step as the pilot's first (driver.newton_step, "f64"). dz is saved to OUT_dz.npz before anything else is done with it. Reported: |F|, |dz|, max|dz|, the p1 energy of dz
(sum of squared harmonic amplitudes, near_null.harmonics) in k >= 0.9 M, in 0.8 M <= k < 0.9 M, within 10% of the cutoff (0.9 kf <= k <= kf) and above kf, each as a share of the total;
then the residual norm of z + lam dz for lam = 1, 1/2, ... 2^-halvings, and the largest |F| entry of the best of them, in which block.
--selftest plants a dz with known shares in those bands and checks them to 1e-9; --mutate=band moves the 0.8 M edge to 0.7 M, --mutate=cut puts the cutoff 20 lower: each fails.
"""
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


def selftest(mutate):
    M, kf = 64, 41
    th = np.pi * np.arange(M) / M
    dz = np.zeros(8 * M)
    amps = {61: 0.0, 55: 0.5, 47: 0.4, 39: 1.0, 37: 0.6, 13: 0.8}   # 0.9 M = 57.6; 0.8 M = 51.2; 0.9 kf = 36.9; band 0.8 M..0.9 M holds 55 (47 sits below 0.8 M = 51.2); 37, 39 in the cutoff band
    for k, a in amps.items():
        dz[:M] += a * np.cos(k * th)
    s, tot = band_shares(dz, M, kf, mutate)
    e = sum(a * a for a in amps.values())
    want = (0.0, 0.25 / e, (1.0 + 0.36) / e, (0.25 + 0.16) / e)   # above kf: 55 and 47
    ok = all(abs(x - y) < 1e-9 for x, y in zip(s, want)) and abs(tot - e) < 1e-9
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}); got {np.round(s, 6)}, planted {np.round(want, 6)}")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    import pilot
    from hpkernel.driver import dd_add, dd_norm, load, newton_step
    path, out, threads = sys.argv[1], sys.argv[2], int(arg("--threads", 8))
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(path))
    M, kf = int(meta["M"]), meta.get("kfreeze")
    t0 = time.time()
    lines = []

    def log(m):
        line = f"{time.strftime('%H:%M:%S', time.gmtime())} {m}"
        print(line, flush=True)
        lines.append(line)

    log(f"kf_step {os.path.basename(path)}: M {M}, kfreeze {kf}, threads {threads}, hp rev {pilot.git_rev()}, HP_DENSE_M_MAX {os.environ.get('HP_DENSE_M_MAX')}")
    ch = pilot.Chart(zh, zl, meta, threads, float(meta.get("A", 1.45e-3)), float(meta.get("kappa", 5.5)), 0, 1e-30, 0.05, segs_t, iv, log)
    s = ch.s
    dh, dl, Fh, Fl, pmin, pmax, info = newton_step(s, zh, zl, "f64")
    dz = np.asarray(dh) + np.asarray(dl)
    np.savez(out + "_dz.npz", dz=dz, dh=np.asarray(dh), dl=np.asarray(dl))
    n0 = float(dd_norm(Fh, Fl))
    log(f"f64 step ({time.time() - t0:.0f} s): |F| {n0:.4e}, |dz| {dd_norm(dh, dl):.4e}, max|dz| {np.abs(dz).max():.6g} at index {int(np.abs(dz).argmax())}, pivots {pmin:.2e}..{pmax:.2e}")
    sh, tot = band_shares(dz, M, int(kf) if kf is not None else M, mutate)
    log(f"p1 energy of dz {tot:.4e}; shares: k >= 0.9 M {sh[0]:.4f}; 0.8-0.9 M {sh[1]:.4f}; within 10% of the cutoff {int(kf)} (0.9 kf..kf) {sh[2]:.4f}; above kf {sh[3]:.2e}")
    best = (n0, 0.0)
    lam = 1.0
    for h in range(int(arg("--halvings", 10)) + 1):
        th, tl = dd_add(zh, zl, dh * lam, dl * lam)
        Th, Tl = s.residual(th, tl)
        n1 = float(dd_norm(Th, Tl))
        log(f"lam 2^-{h}: |F| {n1:.4e} ({'below' if n1 < n0 else 'not below'} {n0:.4e})")
        if n1 < best[0]:
            best = (n1, lam)
        lam *= 0.5
    log(f"best |F| {best[0]:.4e} at lam {best[1]:g}")
    open(out + ".md", "w").write("# " + os.path.basename(path) + " f64 step\n\n" + "\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
