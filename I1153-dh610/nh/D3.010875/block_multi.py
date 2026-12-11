#!/usr/bin/env python3
"""#1153: the Newton step split over several residual blocks: dz = sum_b dz_b + dz_rest, dz_b = -J^-1 (F with only block b kept), dz_rest = -J^-1 (F with
those blocks removed, the phase row included).

    python3 block_multi.py STATE.npz OUT_PREFIX [--blocks 6,7,21] [--threads 8] [--ks N] [--edge 0.9] [--under 0.8]
        [--post POST.npz --lam L --max_dz X] [--ref block_split_m384_dz.npz --ref_block 21] [--hp DIR]
    python3 block_multi.py --selftest [--mutate=mask|edge|norm|sum|band]

One f64 factorization (driver.newton_step, jac f64, as block_split.py), then len(blocks) + 2 solves with its LU. Block b of F is rows 4M b .. 4M (b + 1), block 0
the centre, block K the horizon. Energy of a vector in a band of orders is the sum of the squared harmonic amplitudes (near_null.harmonics, parity 1) of its first M
entries, the p1 block, over k >= edge M ("edge") and over under M <= k < edge M ("under"). The report gives each part's share of dz's energy in both bands, the
parts' norms, the Gram cross terms and the energy by bin. A part DRIVES the edge mode if its edge share is >= 0.5.
Checks (each can fail, exit 1): |sum of parts - dz| <= 1e-6 max|dz|; with --post/--lam the call's step against dz to 1e-6 |dz|; --max_dz the logged max|dz| to 1e-6
relative; --ref a block_split dz file: dz to 1e-6 |dz| and its dz_h against the part of --ref_block (default K).
--selftest plants a linear operator mixing F's blocks into the p1 block with known harmonics in both bands and checks every share to 1e-9; --mutate=mask keeps block
b - 1 instead of b, edge moves the edge to 0.5, norm takes amplitudes instead of squares, sum divides by the parts' energy sum, band moves the under edge to 0.6: each fails.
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


def energy(v, M, lo, hi, power=2):
    h = harmonics(np.asarray(v[:M], float), 1)
    return float(sum(a ** power for k, a in h.items() if lo * M <= k < hi * M))


def split_parts(F, M, blocks, mutate=""):
    """[F with only block b kept for b in blocks] + [F with those blocks removed]; mutate=mask keeps the block below"""
    parts, taken = [], np.zeros(len(F), bool)
    for b in blocks:
        bb = b - 1 if mutate == "mask" else b
        keep = np.zeros(len(F), bool)
        keep[bb * 4 * M:(bb + 1) * 4 * M] = True
        parts.append(np.where(keep, F, 0.0))
        taken |= keep
    parts.append(np.where(taken, 0.0, F))
    return parts


def shares(dz, dzs, M, edge, under, mutate=""):
    p = 1 if mutate == "norm" else 2
    under = 0.6 if mutate == "band" else under
    edge_ = 0.5 if mutate == "edge" else edge
    e = energy(dz, M, edge_, 1.0001, p)
    u = energy(dz, M, under, edge_, p)
    es = [energy(x, M, edge_, 1.0001, p) for x in dzs]
    us = [energy(x, M, under, edge_, p) for x in dzs]
    den, denu = (sum(es), sum(us)) if mutate == "sum" else (e, u)
    return dict(E=e, U=u, E_parts=es, U_parts=us, share=[x / den if den else 0.0 for x in es], share_under=[x / denu if denu else 0.0 for x in us])


def selftest(mutate):
    M, K = 32, 4
    N = 4 * M * (K + 1) + 1
    th = np.pi * np.arange(M) / M
    rng = np.random.default_rng(5)
    F = 1e-3 * rng.standard_normal(N)
    # edge 0.9 M = 28.8: k 31 above; under band [0.8 M, 0.9 M) = [25.6, 28.8): k 27
    amp = {1: (0.4, 0.0), 2: (1.0, 0.7), 3: (0.2, 1.3), K: (0.3, 0.1), 0: (0.6, 0.2)}
    for b, (ae, au) in amp.items():
        F[b * 4 * M:b * 4 * M + M] = ae * np.cos(31 * th) + au * np.cos(27 * th)
    F[3 * 4 * M:3 * 4 * M + M] += 0.9 * np.cos(23 * th)   # below the under band: only a wider band (--mutate=band) sees it
    w = {0: 1.0, 1: 2.0, 2: 1.5, 3: 0.5, K: 3.0}   # planted p1 of dz = -sum_b w_b F_b (first M rows of block b)

    def solve(bv):
        out = np.zeros(N)
        for b, wb in w.items():
            out[:M] += -wb * bv[b * 4 * M:b * 4 * M + M]
        return out
    blocks = [1, 2, K]
    parts = split_parts(F, M, blocks, mutate)
    dz, dzs = solve(-F), [solve(-p) for p in parts]
    ok = np.allclose(sum(dzs), dz, atol=1e-12)
    r = shares(dz, dzs, M, 0.9, 0.8, mutate)
    # planted amplitudes: the part of block b is -w_b F_b; the rest holds blocks 0 and 3
    ww = lambda ids, i: sum(w[b] * amp[b][i] for b in ids)  # noqa: E731
    wantE = [ww([1], 0) ** 2, ww([2], 0) ** 2, ww([K], 0) ** 2, ww([0, 3], 0) ** 2]
    wantU = [ww([1], 1) ** 2, ww([2], 1) ** 2, ww([K], 1) ** 2, ww([0, 3], 1) ** 2]
    E, U = ww(list(w), 0) ** 2, ww(list(w), 1) ** 2
    good = (abs(r["E"] - E) < 1e-9 and abs(r["U"] - U) < 1e-9 and all(abs(a - b) < 1e-9 for a, b in zip(r["E_parts"], wantE)) and
            all(abs(a - b) < 1e-9 for a, b in zip(r["U_parts"], wantU)) and
            all(abs(a - b / E) < 1e-9 for a, b in zip(r["share"], wantE)) and all(abs(a - b / U) < 1e-9 for a, b in zip(r["share_under"], wantU)))
    ok &= good
    print(f"edge energy E {r['E']:.6f} (planted {E:.6f}), parts {np.round(r['E_parts'], 6)} ({np.round(wantE, 6)}); under U {r['U']:.6f} ({U:.6f}), parts "
          f"{np.round(r['U_parts'], 6)} ({np.round(wantU, 6)}){'' if good else '  <- FAIL'}")
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'})")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    import time
    import pilot
    from hpkernel.driver import dd_norm, load, newton_step
    pa = [a for a in sys.argv[1:] if a.endswith(".npz") and a not in (arg("--post"), arg("--ref"))]
    out, threads = sys.argv[sys.argv.index(pa[0]) + 1], int(arg("--threads", 8))
    edge, under = float(arg("--edge", 0.9)), float(arg("--under", 0.8))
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
    log(f"block_multi {os.path.basename(pa[0])}: M {M}, ks {meta['ks']}, kc {meta.get('kc')}, threads {threads}, hp rev {pilot.git_rev()}")
    ch = pilot.Chart(zh, zl, meta, threads, float(meta.get("A", 1.45e-3)), float(meta.get("kappa", 5.5)), 0, 1e-30, 0.05, segs_t, iv, log)
    s, K = ch.s, len(ch.nodes)
    blocks = [int(b) for b in arg("--blocks", "6,7,21").split(",")]
    dh, dl, Fh, Fl, pmin, pmax, info = newton_step(s, zh, zl, "f64")
    dz = np.asarray(dh) + np.asarray(dl)
    log(f"f64 step: |F| {dd_norm(Fh, Fl):.4e}, |dz| {dd_norm(dh, dl):.4e}, pivots {pmin:.2e}..{pmax:.2e} ({time.time() - t0:.0f} s)")
    ph, pl = split_parts(np.asarray(Fh), M, blocks, mutate), split_parts(np.asarray(Fl), M, blocks, mutate)
    sol = lambda bh, bl: (lambda t: np.asarray(t[0]) + np.asarray(t[1]))(s.lu_solve(np.ascontiguousarray(-bh), np.ascontiguousarray(-bl)))  # noqa: E731
    dzs = []
    for i, (bh, bl) in enumerate(zip(ph, pl)):
        dzs.append(sol(bh, bl))
        log(f"solve {i + 1} of {len(ph)} done ({time.time() - t0:.0f} s)")
    names = [f"block {b}" for b in blocks] + ["rest"]
    return report(dz, dzs, names, blocks, M, int(meta["ks"]), K, edge, under, lines, pa, out, mutate, zh, zl, np.asarray(Fh) + np.asarray(Fl), meta)


def report(dz, dzs, names, blocks, M, ks_, K, edge, under, lines, pa, out, mutate, zh, zl, F, meta):
    mx = float(np.abs(dz).max())
    err = float(np.abs(sum(dzs) - dz).max())
    ok = err <= 1e-6 * mx
    L = [f"# block split of the step at {os.path.basename(pa[0])} (M {M}, ks {ks_}, blocks {blocks} of {K}, edge {edge} M, under {under} M)", "", *lines, "",
         f"max|dz| {mx:.10g}; max|sum of parts - dz| {err:.3e} ({'ok' if ok else 'MISMATCH'}, bar 1e-6 max|dz|)"]
    if arg("--post"):
        zp = np.load(arg("--post"), allow_pickle=True)
        dzc = ((zp["zh"] - zh) + (zp["zl"] - zl)) / float(arg("--lam"))
        d = float(np.linalg.norm(dzc - dz) / np.linalg.norm(dz))
        L.append(f"the call's step (post - start)/lam: max|dz| {np.abs(dzc).max():.10g}; |dz_call - dz|/|dz| {d:.3e} ({'ok' if d <= 1e-6 else 'MISMATCH'})")
        ok &= d <= 1e-6
    if arg("--max_dz"):
        r0 = float(arg("--max_dz"))
        L.append(f"against the logged max|dz| {r0:.10g}: {'ok' if abs(mx - r0) <= 1e-6 * r0 else 'MISMATCH'}")
        ok &= abs(mx - r0) <= 1e-6 * r0
    if arg("--ref"):
        z = np.load(arg("--ref"))
        d1 = float(np.linalg.norm(z["dz"] - dz) / np.linalg.norm(dz))
        rb = int(arg("--ref_block", K))
        d2 = float(np.linalg.norm(z["dzh"] - dzs[blocks.index(rb)]) / np.linalg.norm(z["dzh"])) if rb in blocks else float("nan")
        good = d1 <= 1e-6 and (d2 <= 1e-6 or d2 != d2)
        L.append(f"the earlier run ({os.path.basename(arg('--ref'))}): |dz - dz_ref|/|dz| {d1:.3e}; part of block {rb} against its dz_h {d2:.3e} ({'ok' if good else 'MISMATCH'})")
        ok &= good
    r = shares(dz, dzs, M, edge, under, mutate)
    tot = float(np.dot(dz, dz))
    gram = np.array([[float(np.dot(a, b)) for b in dzs] for a in dzs])
    cross = float((gram.sum() - np.trace(gram)) / tot)
    L += ["", f"p1 energy of dz at k >= {edge} M (sum of squared harmonic amplitudes) {r['E']:.4e}; at {under} M <= k < {edge} M {r['U']:.4e}", "",
          f"| part | |.|_2 | max abs | share of the edge energy (k >= {edge} M) | share of the under band | max abs F of the block |", "|---|---|---|---|---|---|"]
    for i, (n, x) in enumerate(zip(names, dzs)):
        bm = f"{np.abs(F[blocks[i] * 4 * M:(blocks[i] + 1) * 4 * M]).max():.3e}" if i < len(blocks) else ""
        L.append(f"| {n} | {np.linalg.norm(x):.4e} | {np.abs(x).max():.4e} | {r['share'][i]:.4f} | {r['share_under'][i]:.4f} | {bm} |")
    L += ["", f"|dz|_2 {np.linalg.norm(dz):.4e}; cross terms sum_(i != j) <dz_i, dz_j> / |dz|^2 {cross:.4f}", "",
          "p1 energy by order bin (10 bins of M/10):", "", "| k range | " + " | ".join(names) + " | dz |", "|---|" + "---|" * (len(names) + 1)]
    for b in range(10):
        lo, hi = b * M // 10, (b + 1) * M // 10
        row = []
        for x in (*dzs, dz):
            h = harmonics(x[:M], 1)
            row.append(sum(a * a for k, a in h.items() if lo <= k < hi))
        L.append(f"| {lo}-{hi - 1} | " + " | ".join(f"{v:.3e}" for v in row) + " |")
    drivers = [n for n, sh in zip(names, r["share"]) if sh >= 0.5]
    L += ["", "**" + (f"edge mode driven by: {', '.join(drivers)}" if drivers else "no single part holds 0.5 of the edge energy") + "**" +
          ("" if ok else "  (a check failed)")]
    print("\n".join(L[-30:]))
    open(out + ".md", "w").write("\n".join(L) + "\n")
    np.savez(out + "_dz.npz", dz=dz, **{f"part{i}": x for i, x in enumerate(dzs)})
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
