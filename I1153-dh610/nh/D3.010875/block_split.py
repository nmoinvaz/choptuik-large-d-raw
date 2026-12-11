#!/usr/bin/env python3
"""#1153: the Newton step split by the residual's blocks: dz = dz_h + dz_r, dz_h = -J^-1 (F with only the horizon block kept), dz_r = -J^-1 (the rest).

    python3 -I block_split.py STATE.npz OUT_PREFIX [--threads 8] [--ks N] [--block 21] [--edge 0.9] [--post POST.npz --lam L --max_dz X] [--hp DIR]
    python3 -I block_split.py --selftest [--mutate=mask|edge|norm|sum]

One f64 factorization (driver.newton_step, jac f64, the same as jac_diag's), then three solves with its LU (s.lu_solve): -F, -F_h, -F_r. The rows of F
are 4M per block (block 0 centre ... block K horizon), the phase row last (it belongs to the rest). Energy of a vector at orders >= edge M is the sum of
the squared harmonic amplitudes (near_null.harmonics, parity 1) of its first M entries, the p1 block. t5's rule: HORIZON-DRIVEN if E(dz_h) >= 0.5 E(dz);
otherwise both shares E(dz_h)/E(dz) and E(dz_r)/E(dz) are posted (they need not add to 1: the cross term is posted too).
Checks (each can fail, exit 1): |dz_h + dz_r - dz| <= 1e-6 max|dz|; with --post/--lam, max|dz| of the call's step against the log (--max_dz) to 1e-6 relative and
the step against the call's to 1e-6 |dz|; the factor's pivots are logged. --ks N rebuilds the solver with that horizon series order (the state's otherwise).
--selftest uses a planted linear operator (a known J^-1 mixing F's blocks into the p1 block) with planted harmonics and checks the shares to 1e-9;
--mutate=mask keeps block K-1 instead of K, edge moves the 0.9 edge to 0.5, norm takes amplitudes instead of squares, sum divides by E_h + E_r: each fails.
"""
import json
import os
import sys

import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HP = os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp"))
sys.path.insert(0, os.path.join(HP, "i1153"))
sys.path.insert(0, HP)
from near_null import harmonics  # noqa: E402


def energy(v, M, edge, power=2):
    h = harmonics(np.asarray(v[:M], float), 1)
    return float(sum(a ** power for k, a in h.items() if k >= edge * M))


def split_rows(F, M, block, mutate=""):
    """(F with only the block kept, the rest); mutate=mask keeps the block below"""
    b = block - 1 if mutate == "mask" else block
    keep = np.zeros(len(F), bool)
    keep[b * 4 * M:(b + 1) * 4 * M] = True
    return np.where(keep, F, 0.0), np.where(keep, 0.0, F)


def shares(dz, dzh, dzr, M, edge, mutate=""):
    p = 1 if mutate == "norm" else 2
    e, eh, er = (energy(x, M, edge, p) for x in (dz, dzh, dzr))
    den = eh + er if mutate == "sum" else e
    return dict(E=e, E_h=eh, E_r=er, share_h=eh / den, share_r=er / den,
                verdict="HORIZON-DRIVEN" if eh / den >= 0.5 else "NOT HORIZON-DRIVEN")


def selftest(mutate):
    M, K = 32, 3
    N = 4 * M * (K + 1) + 1
    th = np.pi * np.arange(M) / M
    rng = np.random.default_rng(11)
    ok = True
    edge = 0.5 if mutate == "edge" else 0.9
    # k 31 >= 0.9 M = 28.8 (odd), k 19 in [0.5 M, 0.9 M)
    for name, ah, al, want in [("horizon", 1.0, 0.5, True), ("rest", 0.3, 1.0, False)]:
        F = 1e-3 * rng.standard_normal(N)
        F[K * 4 * M:K * 4 * M + M] = ah * np.cos(31 * th)                       # horizon block's first M rows
        F[:M] = al * np.cos(31 * th) + 2.0 * np.cos(19 * th)                      # centre block: same harmonic (a cross term) and one below the edge
        F[(K - 1) * 4 * M:(K - 1) * 4 * M + M] = 5.0 * np.cos(31 * th)            # decoy in the block below the horizon (caught by --mutate=mask)

        def solve(b):                                                             # planted dz = -J^-1 F: p1 of dz = -(2 F_horizon rows + F_centre rows), the rest 0
            out = np.zeros(N)
            out[:M] = -(2 * b[K * 4 * M:K * 4 * M + M] + b[:M])
            return out
        Fh, Fr = split_rows(F, M, K, mutate)
        dz, dzh, dzr = solve(-F), solve(-Fh), solve(-Fr)
        ok &= np.allclose(dzh + dzr, dz, atol=1e-12)
        r = shares(dz, dzh, dzr, M, edge, mutate)
        want_E, want_h, want_r = (2 * ah + al) ** 2, (2 * ah) ** 2, al ** 2
        good = (abs(r["E"] - want_E) < 1e-9 and abs(r["E_h"] - want_h) < 1e-9 and abs(r["E_r"] - want_r) < 1e-9 and
                abs(r["share_h"] - want_h / want_E) < 1e-9 and (r["verdict"] == "HORIZON-DRIVEN") == want)
        ok &= good
        print(f"case {name}: E {r['E']:.6f} (planted {want_E:.6f}), E_h {r['E_h']:.6f} ({want_h:.6f}), E_r {r['E_r']:.6f} ({want_r:.6f}), "
              f"share_h {r['share_h']:.4f} ({want_h / want_E:.4f}): {r['verdict']}{'' if good else '  <- FAIL'}")
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'})")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    import time
    import pilot
    from hpkernel.driver import dd_norm, load, newton_step
    pa = [a for a in sys.argv[1:] if a.endswith(".npz")]
    if "--replay_test" in sys.argv:        # the report on a made-up split of the call's own step (no factorization): the path after the solves
        zh, zl, meta, _, _ = pilot.start_state(*load(pa[0]))
        zp = np.load(pa[1], allow_pickle=True)
        dz = ((zp["zh"] - zh) + (zp["zl"] - zl)) / float(arg("--lam"))
        M = int(meta["M"])
        K = (len(dz) - 1) // (4 * M) - 1
        w = np.zeros(len(dz)); w[:M] = 0.25                   # dz_h takes a quarter of the p1 block and a third of the rest
        w[M:] = 1 / 3
        return report(dz, w * dz, (1 - w) * dz, M, int(meta["ks"]), K, K, float(arg("--edge", 0.9)), [], pa, sys.argv[sys.argv.index(pa[1]) + 1], mutate, zh, zl)
    out, threads, edge = sys.argv[sys.argv.index(pa[0]) + 1], int(arg("--threads", 8)), float(arg("--edge", 0.9))
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(pa[0]))
    M = int(meta["M"])
    if arg("--ks"):
        meta["ks"] = int(arg("--ks"))
    lines = []

    def log(msg):
        line = f"{time.strftime('%H:%M:%S', time.gmtime())} {msg}"
        print(line, flush=True)
        lines.append(line)

    t0 = time.time()
    log(f"block_split {os.path.basename(pa[0])}: M {M}, ks {meta['ks']}, kc {meta.get('kc')}, threads {threads}, hp rev {pilot.git_rev()}")
    ch = pilot.Chart(zh, zl, meta, threads, float(meta.get("A", 1.45e-3)), float(meta.get("kappa", 5.5)), 0, 1e-30, 0.05, segs_t, iv, log)
    s, K = ch.s, len(ch.nodes)
    block = int(arg("--block", K))
    dh, dl, Fh, Fl, pmin, pmax, info = newton_step(s, zh, zl, "f64")
    dz = np.asarray(dh) + np.asarray(dl)
    F = np.asarray(Fh) + np.asarray(Fl)
    log(f"f64 step: |F| {dd_norm(Fh, Fl):.4e}, |dz| {dd_norm(dh, dl):.4e}, pivots {pmin:.2e}..{pmax:.2e} ({time.time() - t0:.0f} s)")
    fhh, frh = split_rows(np.asarray(Fh), M, block, mutate)
    fhl, frl = split_rows(np.asarray(Fl), M, block, mutate)
    sol = lambda bh, bl: (lambda t: np.asarray(t[0]) + np.asarray(t[1]))(s.lu_solve(np.ascontiguousarray(-bh), np.ascontiguousarray(-bl)))  # noqa: E731
    dzh, dzr = sol(fhh, fhl), sol(frh, frl)
    log(f"solves done ({time.time() - t0:.0f} s)")
    return report(dz, dzh, dzr, M, int(meta["ks"]), block, K, edge, lines, pa, out, mutate, zh, zl)


def report(dz, dzh, dzr, M, ks_, block, K, edge, lines, pa, out, mutate, zh, zl):
    mx = float(np.abs(dz).max())
    err = float(np.abs(dzh + dzr - dz).max())
    okk = err <= 1e-6 * mx
    L = [f"# block split of the step at {os.path.basename(pa[0])} (M {M}, ks {ks_}, block {block} of {K}, edge {edge} M)", "", *lines, "",
         f"max|dz| {mx:.10g}; max|dz_h + dz_r - dz| {err:.3e} ({'ok' if okk else 'MISMATCH'}, bar 1e-6 max|dz|)"]
    ok = okk
    if arg("--post"):
        zp = np.load(arg("--post"), allow_pickle=True)
        dzc = ((zp["zh"] - zh) + (zp["zl"] - zl)) / float(arg("--lam"))
        d = float(np.linalg.norm(dzc - dz) / np.linalg.norm(dz))
        L.append(f"the call's step (post - start)/lam: max|dz| {np.abs(dzc).max():.10g}; |dz_call - dz|/|dz| {d:.3e} ({'ok' if d <= 1e-6 else 'MISMATCH'})")
        ok &= d <= 1e-6
    if arg("--max_dz"):
        r = float(arg("--max_dz"))
        L.append(f"against the logged max|dz| {r:.10g}: {'ok' if abs(mx - r) <= 1e-6 * r else 'MISMATCH'}")
        ok &= abs(mx - r) <= 1e-6 * r
    r = shares(dz, dzh, dzr, M, edge, mutate)
    cross = float(2 * np.dot(dzh, dzr) / np.dot(dz, dz))
    L += ["", f"p1 energy at k >= {edge} M (sum of squared harmonic amplitudes): dz {r['E']:.4e}, dz_h {r['E_h']:.4e}, dz_r {r['E_r']:.4e}",
          f"**share of dz_h: {r['share_h']:.4f}; share of dz_r: {r['share_r']:.4f}**",
          f"norms |dz_h|_2 {np.linalg.norm(dzh):.4e}, |dz_r|_2 {np.linalg.norm(dzr):.4e}, |dz|_2 {np.linalg.norm(dz):.4e}; cross term 2<dz_h,dz_r>/|dz|^2 {cross:.4f}; "
          f"max|dz_h| {np.abs(dzh).max():.4e}, max|dz_r| {np.abs(dzr).max():.4e}", "",
          "p1 energy of dz_h, dz_r and dz by order bin (10 bins of M/10):", "", "| k range | dz_h | dz_r | dz |", "|---|---|---|---|"]
    for b in range(10):
        lo, hi = b * M // 10, (b + 1) * M // 10
        row = []
        for x in (dzh, dzr, dz):
            h = harmonics(x[:M], 1)
            row.append(sum(a * a for k, a in h.items() if lo <= k < hi))
        L.append(f"| {lo}-{hi - 1} | " + " | ".join(f"{v:.3e}" for v in row) + " |")
    L += ["", f"**verdict: {r['verdict']}**" + ("" if ok else "  (a check failed)")]
    print("\n".join(L[-18:]))
    open(out + ".md", "w").write("\n".join(L) + "\n")
    np.savez(out + "_dz.npz", dz=dz, dzh=dzh, dzr=dzr)
    return 0 if ok else 1




if __name__ == "__main__":
    sys.exit(main())
