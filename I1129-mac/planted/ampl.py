"""#1129, option (a): the late recurrence's own rounding growth. The horizon series (form S, Moebius a) to order K = N
by the mpmath reference of form_s.rs horizon_mob (mobius_mp.py, wip/large-d-inner 326ed1a9, through
solver/factored_s/profile_s.profile) at a working precision of PREC bits, saved order by order.
    ampl.py run STATE.npz MOBDIR K PREC OUT.npz [--hmob A]
    ampl.py cmp LO.npz REF.npz BITS [--K=K] [--json=OUT.json] [--mutate=scale]
PREC is met exactly: the run takes the largest dps whose mpmath precision is at most PREC bits and stops unless it is
PREC (the first runs, 2026-11-30 14:29 UTC, took dps = PREC/3.32 + 1, which mpmath rounds to 110 and 326 bits).
cmp: per field and order, the largest relative difference |y_lo - y_ref| / max|y_ref| over theta; the growth is that
difference over 2^-BITS. --mutate=scale multiplies LO's order K by 1 + 1e-20 (the control: order K's difference must
read 1e-20 or more). --K compares orders 0..K only (both files must reach K; default REF's K); --json writes rel per
field and order."""
import sys
import time
import numpy as np
import mpmath as mp

sys.path.insert(0, "/Users/nathan/Source/choptuik-large-d/solver/factored_s")
FIELDS = ("U", "V", "X", "c", "G")


def run(argv):
    from profile_s import profile
    path, mob, K, prec, out = argv[0], argv[1], int(argv[2]), int(argv[3]), argv[4]
    hm = [a.split("=")[1] for a in argv if a.startswith("--hmob=")]
    from mpmath.libmp import dps_to_prec
    dps = max(d for d in range(1, prec) if dps_to_prec(d) <= prec)
    assert dps_to_prec(dps) == prec, "no dps gives %d bits exactly (nearest %d)" % (prec, dps_to_prec(dps))
    t0 = time.time()
    mt, a, ln, sec, Dl, coef = profile(path, mob, K, dps, float(hm[0]) if hm else None, "0", "exact", "exact")
    assert mp.mp.prec == prec, mp.mp.prec
    print(f"state {path} D {mt['D']} M {mt['M']} a {a} K {K} dps {dps} (prec {mp.mp.prec} bits): series {sec:.0f} s, "
          f"all {time.time() - t0:.0f} s", flush=True)
    np.savez_compressed(out, **coef, prec=mp.mp.prec, dps=dps, K=K, a=a, D=mt["D"], Delta=str(Dl))
    for nm in ("U", "V", "c"):
        print(nm, "log norm at orders 0, 100, 200, 300, 400, K:",
              " ".join(f"{ln[nm][k] / np.log(10):.1f}" for k in (0, 100, 200, 300, 400, K) if k <= K), flush=True)


def cmp(argv):
    lo, ref, bits = np.load(argv[0]), np.load(argv[1]), int(argv[2])
    mut = "--mutate=scale" in argv
    mp.mp.dps = int(ref["dps"])
    kopt = [a.split("=")[1] for a in argv if a.startswith("--K=")]
    K = int(kopt[0]) if kopt else int(ref["K"])
    assert int(lo["K"]) >= K and int(ref["K"]) >= K, (int(lo["K"]), int(ref["K"]), K)
    u = mp.mpf(2) ** -bits
    worst = {}
    print(f"LO {argv[0]} (prec {int(lo['prec'])}) against REF {argv[1]} (prec {int(ref['prec'])}), K {K}; "
          f"growth = difference / 2^-{bits}", flush=True)
    for nm in FIELDS:
        rows = []
        for k in range(K + 1):
            yr = [mp.mpf(s) for s in ref[nm][k]]
            yl = [mp.mpf(s) for s in lo[nm][k]]
            if mut and k == K:
                yl = [v * (1 + mp.mpf("1e-20")) for v in yl]
            nr = max(abs(v) for v in yr)
            d = max(abs(x - y) for x, y in zip(yl, yr))
            rows.append((k, float(mp.log10(nr)) if nr else -999, float(d / nr) if nr else 0.0))
        worst[nm] = rows
        sel = [r for r in rows if r[0] in (0, 100, 200, 300, 400, 450, 499, 550, 600, 650, 700, 800, 900, 950, K - 1, K)]
        print(nm + ":", "  ".join(f"k {k}: |y| 1e{l:.0f}, rel {r:.2e}" for k, l, r in sel), flush=True)
    rN = max(worst[nm][K][2] for nm in FIELDS)
    rmax = max(r[2] for nm in FIELDS for r in worst[nm])
    print(f"order K = {K}: largest relative difference over fields {rN:.3e}, growth {rN / float(u):.3e}; "
          f"largest over all orders {rmax:.3e}", flush=True)
    jo = [a.split("=", 1)[1] for a in argv if a.startswith("--json=")]
    if jo:
        import json
        with open(jo[0], "w") as f:
            json.dump(dict(lo=argv[0], ref=argv[1], lo_prec=int(lo["prec"]), ref_prec=int(ref["prec"]), K=K, bits=bits,
                           mutate=mut, D=float(ref["D"]), a=float(ref["a"]),
                           rel={nm: [r[2] for r in worst[nm]] for nm in FIELDS},
                           log10_norm={nm: [r[1] for r in worst[nm]] for nm in FIELDS}), f)
    return rN


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(sys.argv[2:])
    else:
        r = cmp(sys.argv[2:])
        ok = r >= 1e-20 if "--mutate=scale" in sys.argv else True
        print("control:", "PASS (difference seen)" if ok else "FAIL", flush=True) if "--mutate=scale" in sys.argv \
            else None
        sys.exit(0 if ok else 1)
