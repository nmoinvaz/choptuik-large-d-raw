"""#1129: the per-vector frozen coordinates a_k = v_k^T (z - z0), sigma_k and w_k for the real starts (a report
beside realstart.py measure; no bar).

    realstart_avec.py START.npz [START.npz ...] [--z0=start/D1000_zJ0.5.npz] [--kp=s2/K_D1000.npz] [--rk=28]
        [--sbar=1.144e-25] [--ref=realstart/measure.json] [--json=realstart/avec.json]

Check: per start, max_k |a_k| and sum_k w_k a_k equal measure.json's as_built max and pred to 1e-10 relative.
Control: the first start's a against the last start's measure.json entry must fail.
Exit 0 iff every check passes and the control fires.
"""
import json
import os
import sys
import time

import mpmath as mp
import numpy as np

import realstart as rs

b, fz, q, opt = rs.b, rs.fz, rs.q, rs.opt
TOL = 1e-10


def main():
    t0 = time.time()
    paths = [x for x in sys.argv[1:] if not x.startswith("--")]
    z0p = opt("z0", "start/D1000_zJ0.5.npz")
    ref = json.load(open(opt("ref", "realstart/measure.json")))["starts"]
    z0, mt, M, L, D, N, ksf = b.start(z0p)
    b.head("realstart_avec", z0p, mt, ksf, N)
    fz.NMAX = 10 ** 6
    K, Ki, gain = fz.kmats(np.load(opt("kp", "s2/K_D1000.npz")), L)
    sv = fz.ritz(Ki, L, k=int(opt("rk", "28")))
    Va, Ua, w, info = fz.frozen(K, Ki, L, sv, float(opt("sbar", "1.144e-25")))
    n = info["n"]
    sig = [float(sv[k][0]) for k in range(n)]
    print(f"V: n {n}, |w|^2 {info['vDelta2']:.13e}; {time.time() - t0:.0f} s", flush=True)
    out, ok, first = {}, True, None
    for p in paths:
        nm = os.path.basename(p).removesuffix(".npz")
        z, _ = b.load_o(p)
        z = [np.ascontiguousarray(x) for x in z]
        dz = fz.zdiff(z, z0, L)
        a = [mp.fsum(fz.mpm(Va[i, k]) * dz[i] for i in range(L)) for k in range(n)]
        pred = mp.fsum(w[k] * a[k] for k in range(n))
        mx = max(abs(x) for x in a)
        r = ref[nm]["as_built"]
        cm, cp = abs(float(mx) / r["max"] - 1), abs(float(pred) / r["pred"] - 1)
        good = max(cm, cp) <= TOL
        ok = ok and good
        print(f"{nm}: max_k |a_k| {float(mx):.6e} (measure {r['max']:.6e}, rel {cm:.1e}); w.a {float(pred):+.6e} "
              f"(measure {r['pred']:+.6e}, rel {cp:.1e}): {'PASS' if good else 'FAIL'}", flush=True)
        print("    k   sigma_k     |a_k|      w_k         w_k a_k", flush=True)
        for k in range(n):
            print(f"    {k:2d}  {sig[k]:.3e}  {float(abs(a[k])):.3e}  {float(w[k]):+.3e}  {float(w[k] * a[k]):+.3e}", flush=True)
        out[nm] = {"a": [float(x) for x in a], "w": [float(x) for x in w], "sigma": sig, "pred": float(pred)}
        first = first or (nm, float(mx))
    last = os.path.basename(paths[-1]).removesuffix(".npz")
    cc = abs(first[1] / ref[last]["as_built"]["max"] - 1)
    fired = cc > TOL
    print(f"control, {first[0]}'s max_k |a_k| against {last}'s measure entry: rel {cc:.2e}: "
          f"{'fired' if fired else 'DID NOT FIRE'}", flush=True)
    ok = ok and fired
    json.dump(out, open(opt("json", "realstart/avec.json"), "w"), indent=1)
    print(f"realstart_avec: {'checks PASS, control fired' if ok else 'a check or the control is wrong'}; "
          f"{time.time() - t0:.0f} s; rc {0 if ok else 1}; {q.utc()}", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
