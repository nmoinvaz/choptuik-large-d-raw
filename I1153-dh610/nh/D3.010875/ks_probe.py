#!/usr/bin/env python3
"""#1153: F's blocks at one state for different series orders (residual only, no Jacobian).

    python3 -I ks_probe.py STATE.npz OUT_PREFIX [--threads 4] [--hp DIR] [--ref F.npz]
    python3 -I ks_probe.py --selftest [--mutate=ratio|edge]

STATE.npz is a tilted-chart state (its meta holds the plan `segs`, valley angle `h`, `hp`). Each setting rebuilds the kernel solver through
pilot.Chart with the meta's ks (horizon series order) or kc (centre series order) replaced, keeps the state's plan, and evaluates F = Fh + Fl at the
same z. Settings: ks as the state's, 1.5x, 0.5x, and the state's again (determinism); kc 1.5x. Per block (22 blocks of 4M, the phase row last):
max|F|, |F|_2. Rule (t5): r = max|F| of the horizon block at 1.5 ks over its value at ks. HORIZON TRUNCATION if r <= 0.1 and every other block's max|F|
and |F|_2 change by < 1%; NO if 0.5 < r < 2; else INTERMEDIATE. The wiring check: ks 0.5x must change the horizon block, or no verdict is made.
--ref F.npz (jac_diag's) is compared bit for bit with the state's own setting.
"""
import json
import os
import sys

import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HP = os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp"))
sys.path.insert(0, os.path.join(HP, "i1153"))


def block_stats(F, M):
    nb = (len(F) - 1) // (4 * M)
    mx = [float(np.abs(F[b * 4 * M:(b + 1) * 4 * M]).max()) for b in range(nb)] + [float(abs(F[-1]))]
    n2 = [float(np.linalg.norm(F[b * 4 * M:(b + 1) * 4 * M])) for b in range(nb)] + [float(abs(F[-1]))]
    return np.array(mx), np.array(n2)


def verdict(base, up, hor, edge=0.1):
    """base, up: (max, norm2) arrays per block at ks and 1.5 ks; hor the horizon block's index"""
    r = up[0][hor] / base[0][hor]
    other = [i for i in range(len(base[0])) if i != hor]
    change = max(max(abs(up[j][i] - base[j][i]) / max(base[j][i], 1e-300) for i in other) for j in (0, 1))
    if r <= edge and change < 0.01:
        return "HORIZON TRUNCATION", r, change
    if 0.5 < r < 2:
        return "NO", r, change
    return "INTERMEDIATE", r, change


def selftest(mutate):
    hor, nb = 21, 23
    ok = True
    rng = np.random.default_rng(7)
    b0 = 1e-3 * (1 + rng.random(nb)); b0[hor] = 1e-2
    base = (b0.copy(), 0.5 * b0)
    cases = [("trunc", 0.05, 0.0, "HORIZON TRUNCATION"), ("no", 0.9, 0.0, "NO"), ("mid", 0.25, 0.0, "INTERMEDIATE"),
             ("trunc_but_others_move", 0.05, 0.05, "INTERMEDIATE"), ("worse", 3.0, 0.0, "INTERMEDIATE")]
    for name, r, oth, want in cases:
        u = b0.copy(); u[hor] *= r
        o = [i for i in range(nb) if i != hor]
        u[o[3]] *= 1 + oth
        up = (u, 0.5 * u)
        if mutate == "ratio":
            up = (b0.copy(), 0.5 * b0); up[0][hor] = b0[hor] / r; up[1][hor] = 0.5 * b0[hor] / r
        v, rr, ch = verdict(base, up, hor, 0.3 if mutate == "edge" else 0.1)
        good = v == want
        ok &= good
        print(f"case {name}: r {rr:.3f}, others {ch:.3f}: {v} (want {want}){'' if good else '  <- FAIL'}")
    # the planted block stats: the horizon block's max and norm, and the phase row last
    M = 8
    F = np.zeros(4 * M * 3 + 1); F[4 * M * 2 + 5] = 3.0; F[-1] = 0.5
    mx, n2 = block_stats(F, M)
    good = mx[2] == 3.0 and n2[2] == 3.0 and mx[-1] == 0.5 and len(mx) == 4 and mx[0] == 0
    ok &= good
    print("block_stats", "ok" if good else "FAIL")
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'})")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    import time
    import pilot
    from hpkernel.driver import load
    pa = [a for a in sys.argv[1:] if a.endswith(".npz") and not a.startswith("--")]
    state, out, threads = pa[0], arg("--out", None) or sys.argv[2], int(arg("--threads", 4))
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(state))
    M = int(meta["M"])
    ks0, kc0 = int(meta["ks"]), int(meta.get("kc", meta.get("kcs", 60)))
    lines = []

    def log(msg):
        line = f"{time.strftime('%H:%M:%S', time.gmtime())} {msg}"
        print(line, flush=True)
        lines.append(line)

    log(f"ks_probe {os.path.basename(state)}: M {M}, ks {ks0}, kc {kc0}, kt {meta['kt']}, threads {threads}")
    res = {}
    settings = [("ks", ks0, kc0), ("ks_1.5x", int(round(1.5 * ks0)), kc0), ("ks_0.5x", ks0 // 2, kc0), ("ks_again", ks0, kc0),
                ("kc_1.5x", ks0, int(round(1.5 * kc0)))]
    for name, ks, kc in settings:
        m2 = dict(meta); m2["ks"], m2["kc"] = ks, kc
        ch = pilot.Chart(zh, zl, m2, threads, float(meta.get("A", 1.45e-3)), float(meta.get("kappa", 5.5)), 0, 1e-30, 0.05, segs_t, iv, log)
        Fh, Fl = (np.asarray(x) for x in ch.s.residual(zh, zl))
        F = Fh + Fl
        res[name] = (F, Fh, Fl)
        mx, n2 = block_stats(F, M)
        log(f"{name}: ks {ks}, kc {kc}, |F|max {np.abs(F).max():.6e}, |F|_2 {np.linalg.norm(F):.6e}, horizon block max {mx[-2]:.4e}, centre block max {mx[0]:.4e}, steps {len(ch.segs[ch.b]) - 1}")
        del ch
    hor = len(res["ks"][0][:-1]) // (4 * M) - 1
    bs = {k: block_stats(v[0], M) for k, v in res.items()}
    base, up = bs["ks"], bs["ks_1.5x"]
    v, r, ch = verdict(base, up, hor, 0.3 if mutate == "edge" else 0.1)
    if mutate == "ratio":
        v, r, ch = verdict(base, (base[0] * 0 + base[0][hor] ** 2 / np.where(up[0] > 0, up[0], 1), up[1]), hor)
    wired = not np.array_equal(res["ks_0.5x"][0][hor * 4 * M:(hor + 1) * 4 * M], res["ks"][0][hor * 4 * M:(hor + 1) * 4 * M])
    det = np.array_equal(res["ks"][0], res["ks_again"][0])
    ref = arg("--ref")
    refok = None if not ref else bool(np.array_equal(np.load(ref)["Fh"], res["ks"][1]) and np.array_equal(np.load(ref)["Fl"], res["ks"][2]))
    L = [f"# ks probe at {os.path.basename(state)} (M {M}, horizon block {hor}, plan of the state)", ""] + lines + ["",
         "| setting | |F|max | |F|_2 | horizon max | horizon |F|_2 | share of |F|^2 | others max change vs ks | others |F|_2 change vs ks |", "|---|---|---|---|---|---|---|---|"]
    for k in res:
        mx, n2 = bs[k]
        o = [i for i in range(len(mx)) if i != hor]
        cm = max(abs(mx[i] - base[0][i]) / max(base[0][i], 1e-300) for i in o)
        cn = max(abs(n2[i] - base[1][i]) / max(base[1][i], 1e-300) for i in o)
        L.append(f"| {k} | {np.abs(res[k][0]).max():.4e} | {np.linalg.norm(res[k][0]):.4e} | {mx[hor]:.4e} | {n2[hor]:.4e} | "
                 f"{n2[hor] ** 2 / np.linalg.norm(res[k][0]) ** 2:.4f} | {cm:.3e} | {cn:.3e} |")
    L += ["", f"r = horizon max(1.5 ks)/max(ks) = {r:.5f}; in |F|_2 {up[1][hor] / base[1][hor]:.5f}; others' largest relative change {ch:.3e}; "
          f"ks 0.5x / ks: {bs['ks_0.5x'][0][hor] / base[0][hor]:.5f} (max), {bs['ks_0.5x'][1][hor] / base[1][hor]:.5f} (|F|_2)",
          f"kc 1.5x: block 0 max {bs['kc_1.5x'][0][0] / base[0][0]:.5f} of ks's, largest change among blocks other than 0: "
          f"{max(abs(bs['kc_1.5x'][0][i] - base[0][i]) / max(base[0][i], 1e-300) for i in range(1, len(base[0]))):.3e}",
          f"checks: ks 0.5x changes the horizon block (wired): {wired}; ks twice bit-equal: {det}; bit-equal to jac_diag's F: {refok}", "",
          f"**verdict: {v if wired and det else 'NO VERDICT (a check failed)'}**"]
    print("\n".join(L[-6:]))
    open(out + ".md", "w").write("\n".join(L) + "\n")
    np.savez(out + "_blocks.npz", **{f"{k}_max": bs[k][0] for k in bs}, **{f"{k}_n2": bs[k][1] for k in bs})
    return 0 if wired and det and refok is not False else 1


if __name__ == "__main__":
    sys.exit(main())
