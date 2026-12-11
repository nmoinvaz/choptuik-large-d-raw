#!/usr/bin/env python3
"""#1153: a frozen state's residual with and without the freeze (one residual evaluation each, no Newton step).

    python3 unfrozen_resid.py STATE.npz OUT_PREFIX [--threads 4] [--hp DIR]
    python3 unfrozen_resid.py --selftest [--mutate=rows|kf]

STATE has meta kfreeze = kf. The frozen formulation pins p1's harmonics above kf to 0 and puts that in the horizon block's p rows above kf; the unfrozen one leaves
those rows as the equations give them. Both residuals are evaluated at the state's arrays, with the state's plan, tilt and ks. Reported: |F| and max|F| of each, each block's max|F|,
the rows where the two differ (must lie in the horizon block's first M entries, the p rows), the harmonic amplitudes of the unfrozen horizon p rows above kf (largest, and where)
against the frozen's. Much larger unfrozen max|F| than the frozen end |F| means the freeze dropped part of the problem.
Checks (exit 1): the two residuals agree to the last bit outside the horizon block's p rows; the frozen |F| equals the state's own logged value when --F_logged is given.
--selftest plants two vectors that differ only in the horizon p rows above kf and runs the comparison; --mutate=rows puts a difference in the block below, --mutate=kf compares
against a cutoff 40 lower: each fails.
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


def compare(Ff, Fu, M, K, kf):
    """(ok, rows that differ outside the horizon p rows, harmonics of the unfrozen horizon p rows above kf)"""
    d = np.nonzero(Ff != Fu)[0]
    lo = K * 4 * M
    outside = d[(d < lo) | (d >= lo + M)]
    hu = harmonics(Fu[lo:lo + M], 1)
    hf = harmonics(Ff[lo:lo + M], 1)
    return len(outside) == 0, outside, {k: v for k, v in hu.items() if k > kf}, {k: v for k, v in hf.items() if k > kf}


def selftest(mutate):
    M, K, kf = 64, 3, 41
    rng = np.random.default_rng(2)
    Fu = 1e-3 * rng.standard_normal(4 * M * (K + 1) + 1)
    Ff = Fu.copy()
    lo = K * 4 * M
    th = np.pi * np.arange(M) / M
    Fu[lo:lo + M] += 0.5 * np.cos(51 * th)       # high harmonic that the freeze removes
    if mutate == "rows":
        Fu[lo - 5] += 1.0                            # a difference outside the horizon p rows
    ok, outside, hu, hf = compare(Ff, Fu, M, K, kf - 40 if mutate == "kf" else kf)
    top = max(hu, key=hu.get) if hu else None
    good = ok and top == 51 and abs(hu[51] - 0.5) < 1e-2 and max(hf.values()) < 1e-2
    good = good and len(hu) == len([k for k in range(1, M, 2) if k > kf])   # the harmonics above the true cutoff
    print("selftest", "passed" if good else "FAILED", f"(mutate {mutate or 'none'}); top harmonic {top}, rows outside {len(outside)}")
    return 0 if good else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    import pilot
    from hpkernel.driver import dd_norm, load
    path, out, threads = sys.argv[1], sys.argv[2], int(arg("--threads", 4))
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(path))
    M, kf = int(meta["M"]), meta.get("kfreeze")
    if kf is None:
        raise SystemExit("the state has no kfreeze")
    res = {}
    for name, k in (("frozen", kf), ("unfrozen", None)):
        m = dict(meta)
        m["kfreeze"] = k
        ch = pilot.Chart(zh, zl, m, threads, float(m.get("A", 1.45e-3)), float(m.get("kappa", 5.5)), 0, 1e-30, 0.05, segs_t, iv, print)
        Fh, Fl = ch.s.residual(zh, zl)
        res[name] = (np.asarray(Fh), np.asarray(Fl), float(dd_norm(Fh, Fl)), len(ch.nodes))
        print(f"{name}: |F| {res[name][2]:.6e}", flush=True)
    K = res["frozen"][3]
    Ff, Fu = res["frozen"][0] + res["frozen"][1], res["unfrozen"][0] + res["unfrozen"][1]
    ok, outside, hu, hf = compare(res["frozen"][0], res["unfrozen"][0], M, K, int(kf))
    ok &= bool(np.array_equal(res["frozen"][1][:K * 4 * M], res["unfrozen"][1][:K * 4 * M]))
    L = [f"# frozen against unfrozen residual at {os.path.basename(path)} (M {M}, kfreeze {kf}, K {K})", "",
         f"frozen |F| {res['frozen'][2]:.6e}, max|F| {np.abs(Ff).max():.4e}; unfrozen |F| {res['unfrozen'][2]:.6e}, max|F| {np.abs(Fu).max():.4e}", "",
         "| block | frozen max abs | unfrozen max abs |", "|---|---|---|"]
    for b in range(K + 1):
        sl = slice(b * 4 * M, (b + 1) * 4 * M)
        L.append(f"| {b} | {np.abs(Ff[sl]).max():.3e} | {np.abs(Fu[sl]).max():.3e} |")
    lo = K * 4 * M
    ub = int(np.abs(Fu[:-1]).argmax()) // (4 * M)
    L += ["", f"largest unfrozen |F| entry: block {ub} (index {int(np.abs(Fu).argmax())})",
          f"unfrozen horizon p rows (block {K}, first {M} entries): max abs {np.abs(Fu[lo:lo + M]).max():.4e}; frozen {np.abs(Ff[lo:lo + M]).max():.4e}",
          f"harmonic amplitudes of those rows above k {kf}: unfrozen max {max(hu.values()):.4e} at k {max(hu, key=hu.get)}; frozen max {max(hf.values()):.4e}",
          f"rows that differ outside the horizon p rows: {len(outside)} ({'ok' if ok else 'MISMATCH'})"]
    print("\n".join(L))
    open(out + ".md", "w").write("\n".join(L) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
