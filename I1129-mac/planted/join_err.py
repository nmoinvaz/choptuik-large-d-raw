"""#1129: the rounding error of the horizon series' sum at a join z_J (reported, not judged; ../README.md, the moved-join
paragraph).
    join_err.py LO.npz REF.npz [--zJ=0.5,0.6666666666666667,0.8] [--K=] [--mutate=y5] [--json=OUT.json]
LO and REF: the same state's t series at one a, at two precisions. Per join z_J, t_J = (1 - z_J)/(1 + a z_J). Per field,
S(theta) = sum_{k<=K} y_k(theta) t_J^k, K = the smaller file's order (or --K). err = max_theta |S_lo - S_ref| /
max_theta |S_ref|; also the largest single order's share, max_k max_theta |y_k^lo - y_k^ref| t_J^k / max_theta |S_ref|,
and the order where it falls. --mutate=y5 multiplies LO's order 5 by 1 + 1e-15 (a control: err must rise to about
1e-15 |y_5| t_J^5 / |S|, far above the unmutated value). Exit 0; the numbers are printed."""
import sys
import json
import numpy as np
import mpmath as mp

FIELDS = ("U", "V", "X", "c", "G")


def opt(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


def main():
    lo_p, ref_p = [x for x in sys.argv[1:] if not x.startswith("--")]
    lo, ref = np.load(lo_p), np.load(ref_p)
    mp.mp.dps = int(ref["dps"]) + 10
    a = mp.mpf(float(ref["a"]))
    assert float(lo["a"]) == float(ref["a"])
    K = int(opt("K", min(len(lo["U"]), len(ref["U"])) - 1))
    mut = opt("mutate", "")
    rows = []
    for zs in opt("zJ", "0.5,0.6666666666666667,0.8").split(","):
        z = mp.mpf(zs)
        tJ = (1 - z) / (1 + a * z)
        pw = [tJ ** k for k in range(K + 1)]
        worst, share, kshare = mp.mpf(0), mp.mpf(0), 0
        for nm in FIELDS:
            M = len(ref[nm][0])
            yl = [[mp.mpf(s) for s in lo[nm][k]] for k in range(K + 1)]
            yr = [[mp.mpf(s) for s in ref[nm][k]] for k in range(K + 1)]
            if mut == "y5":
                yl[5] = [v * (1 + mp.mpf("1e-15")) for v in yl[5]]
            Sl = [mp.fsum(yl[k][i] * pw[k] for k in range(K + 1)) for i in range(M)]
            Sr = [mp.fsum(yr[k][i] * pw[k] for k in range(K + 1)) for i in range(M)]
            nS = max(abs(v) for v in Sr)
            e = max(abs(u - v) for u, v in zip(Sl, Sr)) / nS
            for k in range(K + 1):
                sk = max(abs(yl[k][i] - yr[k][i]) for i in range(M)) * pw[k] / nS
                if sk > share:
                    share, kshare = sk, k
            worst = max(worst, e)
        rows.append(dict(zJ=float(z), tJ=float(tJ), K=K, err=float(worst), share=float(share), k_share=kshare))
        print(f"a {float(a)}, z_J {float(z):.4f} (t_J {float(tJ):.6f}), K {K}{', MUTATED y5' if mut else ''}: "
              f"err of the sum {float(worst):.3e}; largest single order's share {float(share):.3e} at order {kshare}",
              flush=True)
    jo = opt("json", "")
    if jo:
        with open(jo, "w") as fh:
            json.dump(dict(lo=lo_p, ref=ref_p, a=float(a), mutate=mut, rows=rows), fh, indent=1)


if __name__ == "__main__":
    main()
