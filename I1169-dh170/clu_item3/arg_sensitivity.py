"""How likely is a one-ulp change of pivot phases to move arg det: python3 -I arg_sensitivity.py TAG.npz [--trials=2000] [--all]

`clu_logdet` forms arg det as a plain f64 sum, `arg += pi` at each row interchange and `arg += arg u_kk` per pivot, reduced
mod 2 pi at the end. The sum reaches the thousands, where one ulp is 2^-40 or more, so a one-ulp (4e-16) change of a
phase usually rounds away. This replays the sum from a saved sample (sample_evals.py's argu and rows), checks it against
the saved head arg bit for bit, then moves k random pivot phases one ulp up or down (k = 1, 6, 50, 250, and with --all every pivot's, the case of a
libm that moves all of them) and reports the fraction of trials in which the reduced sum changes and by how much. Exits 1 if the replay does not reproduce the saved arg at every point.
"""
import math
import sys

import numpy as np

rng = np.random.default_rng(1169)
two_pi = 2.0 * math.pi


def replay(argu, rows):
    a = 0.0
    for k in range(len(argu)):
        if rows[k] != k:
            a += math.pi
        a += float(argu[k])
    r = a % two_pi
    return r - two_pi if r > math.pi else r, a


def main():
    d = np.load(sys.argv[1])
    trials = int([x for x in sys.argv if x.startswith("--trials=")][0][9:]) if any(x.startswith("--trials=") for x in sys.argv) else 2000
    ok = True
    for i in range(len(d["re"])):
        argu, rows = d["argu"][i], d["rows"][i]
        r, raw = replay(argu, rows)
        same = r.hex() == float(d["head"][i][1]).hex()
        ok &= same
        print(f"point {i}: raw sum {raw:.3f} (ulp {math.ulp(raw):.2e}), replay equals head arg: {same}")
        if not same:
            continue
        for kk in (1, 6, 50, 250) + ((len(argu),) if "--all" in sys.argv else ()):
            moved = []
            for _ in range(trials):
                a2 = np.array(argu, dtype=float)
                idx = rng.choice(len(a2), kk, replace=False)
                a2[idx] = np.nextafter(a2[idx], rng.choice([-np.inf, np.inf], kk))
                r2, _ = replay(a2, rows)
                moved.append(r2 - r)
            moved = np.array(moved)
            print(f"    {kk:4d} phases one ulp off: reduced sum changes in {np.mean(moved != 0):.4f} of {trials} trials, "
                  f"largest change {np.abs(moved).max():.2e}")
    sys.exit(0 if ok else 1)


main()
