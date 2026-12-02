"""#1129 held item, option (b), a diagnostic after F1 (no bar; raw README, "F1 and what it predicts"): the nonlinear
part of the planted residual carried through the frozen inverse, against h and the number of frozen vectors.
F_p(h) = F(z0 + h e_D) - F(z0) (hp's full system at the start's kfreeze, as freeze.py). For each n, V is K's n smallest
right singular vectors (freeze.ritz, k vectors), d = -P K^-1 F_p, and N(h) = d_D + h (1 - |V^T e_D|^2) is the part of
d_D that a linear F_p would not give. N(h1)/N(h2) = (h1/h2)^2 marks a quadratic term; N/h^2 is its coefficient c.
Check (must hold): at n 20 and h 1e-17, d_D equals --ref's d_Delta to 7 digits (F1's freeze/f1_ident.log).
Control: --hscale=1.001 multiplies every h by 1.001, and the check must then fail.
Usage (from this folder): fcurv.py START.npz K.npz [--hs=1e-17,1e-18,-1e-17] [--ns=0,20,22,24,26,28] [--k=30]
    [--ref=freeze/f1_ident.log] [--hscale=1]
Exit 0 iff the check passes (or, with --hscale other than 1, iff it fails as it must)."""
import json
import os
import sys
import time

import numpy as np
from flint import arb, ctx

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import basin as b  # noqa: E402
import freeze as fz  # noqa: E402

q, opt = b.q, b.opt


def main(a):
    t0 = time.time()
    path, kpath = a[0], a[1]
    hsc = float(opt("hscale", "1"))
    hs = [float(x) * hsc for x in opt("hs", "1e-17,1e-18,-1e-17").split(",")]
    ns = [int(x) for x in opt("ns", "0,20,22,24,26,28").split(",")]
    k = int(opt("k", "30"))
    ref = opt("ref", os.path.join(q.HERE, "freeze", "f1_ident.log"))
    dref = None
    for ln in open(ref):
        if ln.startswith("F1 at"):
            dref = ln.split("d_Delta ")[1].split()[0]
    if dref is None:
        print(f"fcurv: no F1 line in {ref}", flush=True)
        return 1
    z0, mt, M, L, D, N, ksf = b.start(path)
    b.head("freeze fcurv", path, mt, ksf, N)
    print(f"reference d_Delta {dref} ({ref})", flush=True)
    fz.NMAX = 10 ** 6
    K, Ki, gain = fz.kmats(np.load(kpath), L)
    sv = fz.ritz(Ki, L, k=k)
    print("ritz (k %d): sigma " % k + ", ".join(f"{float(s):.4e}" for s, _ in sv) + f"; {time.time() - t0:.0f} s",
          flush=True)
    sF = q.solver(mt, D, ksf, q.AF)
    t1 = time.time()
    cpath = os.path.join(q.HERE, "freeze", "fcurv_Fp.json")  # F_p's midpoints by start and h, so a rerun skips F
    cache = json.load(open(cpath)) if os.path.exists(cpath) else {}
    key = lambda h: f"{os.path.basename(path)} {h!r}"  # noqa: E731
    F0, Fp, nF = None, {}, 0
    for h in hs:
        if key(h) in cache:
            ctx.prec = q.BC
            Fp[h] = [arb(x) for x in cache[key(h)]]
            src = "cached"
        else:
            if F0 is None:
                F0 = q.hp_rows(sF, z0)
                nF += 1
            e = np.zeros(L)
            e[L - 1] = h
            Fp[h] = q.sub(q.hp_rows(sF, q.axpy(z0, [e] + [np.zeros(L)] * 7)), F0)
            nF += 1
            cache[key(h)] = [x.mid().str(320, radius=False) for x in Fp[h]]
            json.dump(cache, open(cpath, "w"))
            src = "evaluated"
        print(f"F_p at h {h:+.4e} ({src}): max|F_p| {q.amax(Fp[h]):.4e}", flush=True)
    print(f"F: {nF} evaluations, {time.time() - t1:.0f} s", flush=True)
    check = None
    for n in ns:
        if n == 0:
            Va, w2, gP = None, 0.0, gain
        else:
            bar = float((sv[n - 1][0] * sv[n][0]) ** 0.5) if n < len(sv) else float(sv[n - 1][0]) * 2
            Va, _, w, info = fz.frozen(K, Ki, L, sv, bar)
            if info["n"] != n:
                print(f"n {n}: the bar {bar:.3e} gives n {info['n']}; skipped", flush=True)
                continue
            w2, gP = info["vDelta2"], info["gainP"]
        sn = f"{float(sv[n - 1][0]):.4e}" if n else "-"
        sn1 = f"{float(sv[n][0]):.4e}" if n < len(sv) else "-"
        print(f"n {n} (sigma_n {sn}, sigma_n+1 {sn1}): |V^T e_D|^2 {w2:.4e}, gain_P {gP:.4e}; frozen offset "
              f"h |V^T e_D|^2 {1e-17 * w2:.3e} at 1e-17, {1e-10 * w2:.3e} at 1e-10", flush=True)
        Nh = {}
        for h in hs:
            d = fz.pstep(Ki, Va, Fp[h], L)
            ctx.prec = q.BK
            dD = fz.mpm(d[L - 1])
            Nv = dD + fz.mpf(h) * (1 - fz.mpf(w2))
            Nh[h] = Nv
            dmax = max(abs(float(d[i].mid())) for i in range(L - 1))
            print(f"  h {h:+.4e}: d_Delta {float(dD):+.6e}; N {float(Nv):+.4e}; N/h^2 {float(Nv / h ** 2):+.4e}; "
                  f"max|d| off Delta {dmax:.3e}", flush=True)
            if n == 20 and abs(h / hsc - 1e-17) < 1e-30:
                check = f"{float(dD):+.6e}"
        if len(hs) >= 2 and Nh[hs[1]] != 0:
            print(f"  N(h1)/N(h2) {float(Nh[hs[0]] / Nh[hs[1]]):.6f} (quadratic: {(hs[0] / hs[1]) ** 2:.6f})"
                  + (f"; N(h3)/N(h1) {float(Nh[hs[2]] / Nh[hs[0]]):.6f} (quadratic: 1)" if len(hs) >= 3 else ""),
                  flush=True)
    ok = check is not None and dref is not None and check == dref
    print(f"check: d_Delta at n 20, h 1e-17 {check} against F1's {dref}: {'PASS' if ok else 'FAIL'}"
          + (f" [control hscale {hsc:g}: must FAIL]" if hsc != 1 else "") + f"; {time.time() - t0:.0f} s; {q.utc()}",
          flush=True)
    if hsc != 1:
        return 0 if not ok else 1
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
