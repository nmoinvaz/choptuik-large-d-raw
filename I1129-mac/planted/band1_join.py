"""#1129, option (a), acceptance step 1: band 1's term at the join (criteria: ../README.md, the option (a) paragraph).
    band1_join.py SERIES.npz --N=499 [--zJ=0.6666666666666667] [--plant=600] [--json=OUT.json]
SERIES: the horizon series in t (Moebius a) at high precision, orders 0..K (ampl.py run). t_J = (1 - z_J)/(1 + a z_J).
B_1 = max over U, V, X, c, G of max_theta |sum_(k=N..K) y_k t_J^k| / max_theta |S|, S = sum_(k=0..K) y_k t_J^k. The
tail past K is bounded per field by T_K r/(1 - r), T_k = max_theta |y_k| t_J^k / max_theta |S| and r = T_K/T_(K-1)
(no bound when r >= 1). Verdict: B_1 + tail <= 1e-30.
--plant=k adds to y_k, on every field and theta, delta = 1e-25 max_theta |S| / t_J^k: B_1 must read 1e-25 to 1% (it
sees order k). Exit 0 iff the unplanted verdict is PASS, or under --plant iff the plant is read."""
import sys
import json
import numpy as np
import mpmath as mp

FIELDS = ("U", "V", "X", "c", "G")


def opt(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


def main():
    path = [x for x in sys.argv[1:] if not x.startswith("--")][0]
    d = np.load(path)
    mp.mp.dps = int(d["dps"]) + 10
    a = mp.mpf(float(d["a"]))
    N = int(opt("N", "499"))
    z = mp.mpf(opt("zJ", "0.6666666666666667"))
    tJ = (1 - z) / (1 + a * z)
    kp = int(opt("plant", "-1"))
    K = len(d["U"]) - 1
    pw = [tJ ** k for k in range(K + 1)]
    B1, tail, per = mp.mpf(0), mp.mpf(0), {}
    for nm in FIELDS:
        y = [[mp.mpf(s) for s in d[nm][k]] for k in range(K + 1)]
        M = len(y[0])
        S = [mp.fsum(y[k][i] * pw[k] for k in range(K + 1)) for i in range(M)]
        nS = max(abs(v) for v in S)
        if kp >= 0:
            dl = mp.mpf("1e-25") * nS / pw[kp]
            y[kp] = [v + dl for v in y[kp]]
            S = [mp.fsum(y[k][i] * pw[k] for k in range(K + 1)) for i in range(M)]
            nS = max(abs(v) for v in S)
        b = max(abs(mp.fsum(y[k][i] * pw[k] for k in range(N, K + 1))) for i in range(M)) / nS
        TK = max(abs(v) for v in y[K]) * pw[K] / nS
        TK1 = max(abs(v) for v in y[K - 1]) * pw[K - 1] / nS
        r = TK / TK1
        tl = TK * r / (1 - r) if r < 1 else mp.inf
        per[nm] = dict(B1=float(mp.log10(b)) if b else None, tail=float(mp.log10(tl)) if tl else None, r=float(r))
        B1, tail = max(B1, b), max(tail, tl)
    tot = B1 + tail
    ok = tot <= mp.mpf("1e-30")
    print(f"{path}: a {float(a)}, N {N}, K {K}, z_J {float(z):.4f} (t_J {float(tJ):.6f}){', PLANT at order %d' % kp if kp >= 0 else ''}: "
          f"B_1 1e{float(mp.log10(B1)):.2f}, tail past K <= 1e{float(mp.log10(tail)):.2f}; B_1 + tail <= 1e-30: "
          f"{'PASS' if ok else 'FAIL'}; per field (log10 B_1, log10 tail, r): " +
          ", ".join(f"{k} ({v['B1']:.2f}, {v['tail']:.2f}, {v['r']:.4f})" for k, v in per.items()), flush=True)
    out = dict(series=path, a=float(a), N=N, K=K, zJ=float(z), tJ=float(tJ), plant=kp, log10_B1=float(mp.log10(B1)),
               log10_tail=float(mp.log10(tail)), verdict="PASS" if ok else "FAIL", per=per)
    if kp >= 0:
        rd = B1 / mp.mpf("1e-25")
        out["plant_read"] = float(rd)
        fired = abs(rd - 1) <= mp.mpf("0.01")
        print(f"  plant: B_1 / 1e-25 = {float(rd):.6f}: {'read (control PASS)' if fired else 'NOT read (control FAIL)'}")
        ok = fired
    jo = opt("json", "")
    if jo:
        json.dump(out, open(jo, "w"), indent=1)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
