"""Form S's residual at a saved state from the hpkernel this Python loads: its parts and seconds per horizon form, saved
to compare two builds, and the comparison of two such files block by block.

    python3 fs_compare.py save HPDIR STATE OUT.npz [--parts 8] [--reps 1] [--threads 4] [--only u,mob0,mob1]
    python3 fs_compare.py diff A.npz B.npz

A state with hmob runs its own Moebius series, relaxed off and on; a u state (hmob 0) runs the u series at its ks and
the Moebius series at a 8, ks 600, relaxed off and on. diff prints, per form, the largest |F_A - F_B| in each block of
3M rows (block 0 the centre's, block K the horizon's, the rest the steps'; the last row the phase), the parts summed
at 200 digits, and each file's seconds.
"""
import os
import sys
import time

import numpy as np


def save(hpdir, state, out, parts, reps, threads, only):
    sys.path.insert(0, hpdir)
    import mpmath as mp
    import hpkernel
    from form_s import make_solver_s
    from octo_corrector import load_o

    print("hpkernel", hpkernel.__file__, flush=True)
    z8, m = load_o(state)
    with mp.workdps(60):
        D = mp.mpf(m["D_str"])
    hmob = float(m.get("hmob", 0.0) or 0.0)
    forms = [("mob", hmob, int(m["ks"]))] if hmob else [("u", 0.0, int(m["ks"])), ("mob", 8.0, 600)]
    z = [np.ascontiguousarray(z8[q]) for q in range(parts)]
    res = {}
    for name, mob, ks in forms:
        s = make_solver_s(D, int(m["M"]), list(m["nodes"]), kfreeze=int(m.get("kfreeze", 3)), kt=int(m["kt"]),
                          kc=int(m["kc"]), ks=ks, threads=threads, segs=m["segs"], mob=mob)
        for relaxed in ((0, 1) if mob else (0,)):
            tag = f"{name}{relaxed}" if mob else name
            if only and tag not in only:
                continue
            if mob:
                s.set_horizon_relaxed(relaxed)
            ts = []
            for _ in range(reps):
                t0 = time.time()
                F = s.residual_s(z, 0)
                ts.append(time.time() - t0)
            res[tag] = np.array([np.asarray(f) for f in F])
            res[tag + "_s"] = np.array(ts)
            print(f"{tag}: ks {ks}, {len(res[tag][0])} rows, seconds {', '.join(f'{t:.2f}' for t in ts)}", flush=True)
        if mob:
            s.set_horizon_relaxed(0)
    np.savez(out, M=int(m["M"]), K=len(m["nodes"]), **res)


def diff(a_path, b_path):
    import mpmath as mp

    mp.mp.dps = 200
    a, b = np.load(a_path), np.load(b_path)
    M, K = int(a["M"]), int(a["K"])
    for tag in sorted(k for k in a.files if k not in ("M", "K") and not k.endswith("_s") and k in b.files):
        fa, fb = a[tag], b[tag]
        n = fa.shape[1]
        d = [abs(mp.fsum(mp.mpf(float(x)) for x in fa[:, i]) - mp.fsum(mp.mpf(float(x)) for x in fb[:, i]))
             for i in range(n)]
        big = max(abs(mp.fsum(mp.mpf(float(x)) for x in fa[:, i])) for i in range(n))
        blocks = [max(d[j * 3 * M:(j + 1) * 3 * M]) for j in range(K + 1)]
        rest = max(d[(K + 1) * 3 * M:], default=mp.mpf(0))
        same = sum(1 for i in range(n) if np.array_equal(fa[:, i], fb[:, i]))
        print(f"{tag}: max|F| {mp.nstr(big, 3)}; |F_A - F_B| centre {mp.nstr(blocks[0], 3)}, steps "
              f"{mp.nstr(max(blocks[1:K], default=0), 3)}, horizon {mp.nstr(blocks[K], 3)}, phase {mp.nstr(rest, 3)}; "
              f"{same} of {n} rows bit-identical; seconds A {', '.join(f'{t:.2f}' for t in a[tag + '_s'])}, "
              f"B {', '.join(f'{t:.2f}' for t in b[tag + '_s'])}", flush=True)


def opt(argv, name, default):
    return type(default)(argv[argv.index(name) + 1]) if name in argv else default


if __name__ == "__main__":
    av = sys.argv[1:]
    if av[0] == "save":
        save(av[1], av[2], av[3], opt(av, "--parts", 8), opt(av, "--reps", 1), opt(av, "--threads", 4),
             [t for t in opt(av, "--only", "").split(",") if t])
    else:
        diff(av[1], av[2])
