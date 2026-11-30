"""#1129, option (a): F_0's centre series summed at the joins z_J = x_J^2 (criteria: ../README.md, the interior
paragraph, written before the runs).
    interior_mp.py STATE.npz --K=K [--zJ=0.5,0.6666666666666667,0.8] [--bits=106] [--ref=326] [--ctl=53]
        [--mutate=n] [--json=OUT.json]
F_0 is interior_s.py's centre0 (#1126, origin/wip/i1126-factored: form_s.rs centre_series_s's recurrence, scale 1),
ported to mpmath object arrays and run at a set precision. Its data (p1, c0, Delta) are the state's, rounded to --bits;
every run starts from those same values. omega = 2 pi/Delta in the run's own precision; the theta matrices and
(omega De - (n - 1))^-1 too.
  C1, the series is right: form S's rows (interior_s.form_s: E1, E3, E4, E5) at x = 0.3 and 0.5 from the --ref series,
     each at most 1e-80 of the row's largest term; F_0 against the state's node values (p, m, c) at every node, at most
     1e-20 of the node's size. --mutate=n forms F_0 with 1.2 n (the rows keep n): C1 must FAIL.
  C2, terms: T(k) = max over p, m, c, B of max_theta |a_k| x_J^k / max_theta |S(x_J)|, from the --ref series.
     K_0 = the first order from which T stays below 1e-64 through K. Valid only if T(K) <= 1e-70.
  C3, rounding: err = max over p, m, c, B of max_theta |S_bits - S_ref| / max_theta |S_ref|, each series summed to K_0
     by Horner in its own precision at the same x_J (rounded to --bits). Controls: the --ctl run's err must exceed
     1e-27; the --bits series' order 5 times 1 + 1e-15 must read its predicted err to 1%.
Exit 1 when C1 fails, when a control does not do what it must, or when T(K) > 1e-70; the C3 verdicts are printed."""
import sys
import json
import math
import time
import numpy as np
import mpmath as mp

FIELDS = ("p", "m", "c", "B")
PARTS = ("zh", "zl", "z2", "z3", "z4", "z5", "z6", "z7")


def opt(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


def zeros(*shape):
    a = np.empty(shape, dtype=object)
    a.fill(mp.mpf(0))
    return a


def load(path, bits):
    d = np.load(path, allow_pickle=True)
    mt = json.loads(str(d["meta"]))
    parts = [d[k].astype(float) for k in PARTS if k in d.files]
    with mp.workprec(1200):
        z = [mp.fsum(mp.mpf(float(p[i])) for p in parts) for i in range(len(parts[0]))]
    with mp.workprec(bits):
        zr = [+v for v in z]
    return mt, z, zr


def dmats(M):
    Do, De = zeros(M, M), zeros(M, M)
    for i in range(M):
        for j in range(M):
            v = mp.mpf(0)
            for jj, sgn in ((j, 1), (j + M, -1)):
                if jj != i:
                    s = 1 if (i - jj) % 2 == 0 else -1
                    v += sgn * s * mp.cot((i - jj) * mp.pi / (2 * M)) / 2
            Do[i, j] = v
            if i != j:
                s = 1 if (i - j) % 2 == 0 else -1
                De[i, j] = s * mp.cot((i - j) * mp.pi / M)
    return Do, De


def ints(lo, hi, step):
    return np.array([mp.mpf(v) for v in range(lo, hi, step)], dtype=object)[:, None]


def centre0(p1, c0, Delta, n, M, K, prec):
    """F_0 at prec bits: interior_s.centre0 line by line"""
    with mp.workprec(prec):
        om = 2 * mp.pi / Delta
        Do, De = dmats(M)
        A = om * De - (n - 1) * np.identity(M, dtype=object)
        Ai = mp.inverse(mp.matrix(A.tolist()))
        Ainv = np.array([[Ai[i, j] for j in range(M)] for i in range(M)], dtype=object)
        pp, mm, cc, bb, ia, q, dmx = (zeros(K + 2, M) for _ in range(7))
        bb[0] = mp.mpf(1)
        ia[0] = mp.mpf(1)
        cc[0] = np.array([+v for v in c0], dtype=object)
        pp[1] = np.array([+v for v in p1], dtype=object)
        mm[1] = -pp[1]
        nh = n / 2
        for k in range(2, K + 1):
            dp = om * (Do @ pp[k - 1])
            dm = om * (Do @ mm[k - 1])
            w = ints(k - 1, 0, -1)
            s1p = (cc[1:k] * pp[k - 1:0:-1] * w).sum(0)
            s1m = (cc[1:k] * mm[k - 1:0:-1] * w).sum(0)
            xpx = pp[k - 1] * (k - 1) - s1p
            xmx = mm[k - 1] * (k - 1) + s1m
            jw = ints(1, k + 1, 1)
            xcxp = (cc[1:k + 1] * pp[k - 1::-1] * jw).sum(0)
            xcxm = (cc[1:k + 1] * mm[k - 1::-1] * jw).sum(0)
            cp = (cc[:k + 1] * pp[k::-1]).sum(0)
            cm = (cc[:k + 1] * mm[k::-1]).sum(0)
            cpm = cp + cm
            r3 = dp + xpx - xcxp + cp - nh * cpm
            r4 = dm + xmx + xcxm - cm + nh * cpm
            mu11, mu12, mu21, mu22 = 1 - k - nh, -nh, nh, k - 1 + nh
            det = -(k - 1) * (k - 1 + n)
            pp[k] = (mu12 * r4 - mu22 * r3) / cc[0] / det
            mm[k] = (mu21 * r3 - mu11 * r4) / cc[0] / det
            dmx[k] = (pp[:k + 2] * pp[k + 1::-1]).sum(0) - (mm[:k + 2] * mm[k + 1::-1]).sum(0)
            q[k] = (pp[:k + 1] * pp[k::-1]).sum(0) + (mm[:k + 1] * mm[k::-1]).sum(0) - (cc[:k + 1] * dmx[k::-1]).sum(0)
            bb[k] = Ainv @ (q[1:k + 1] * bb[k - 1::-1]).sum(0)
            ia[k] = -(bb[1:k + 1] * ia[k - 1::-1]).sum(0)
            cc[k] = (n - 1) / k * (cc[:k] * ia[k:0:-1]).sum(0)
        return dict(p=pp[:K + 1], m=mm[:K + 1], c=cc[:K + 1], B=bb[:K + 1], om=om, Do=Do, De=De)


def horner(A, x, K, prec, deriv=False):
    with mp.workprec(prec):
        v = A[K].copy()
        d = zeros(A.shape[1])
        for k in range(K - 1, -1, -1):
            if deriv:
                d = d * x + v
            v = v * x + A[k]
        return (v, d) if deriv else v


def amax(v):
    return max(abs(e) for e in v)


def rows(F, x, n, prec):
    """form S's rows at x, each over its largest term (max over theta)"""
    with mp.workprec(prec):
        K = F["p"].shape[0] - 1
        (p, px), (m, mx), (c, cx), (B, Bx) = (horner(F[f], x, K, prec, True) for f in FIELDS)
        om, Do, De = F["om"], F["Do"], F["De"]
        G = (n - 1) * c * (1 / B - 1)
        q = ((x - c) * p * p + (x + c) * m * m) / x
        pt, mt, Bt = Do @ p, Do @ m, De @ B
        terms = dict(E1=[x * cx, -G],
                     E3=[x * (x - c) * px, om * x * pt, -G * p, c * p, -(n / 2) * c * (p + m)],
                     E4=[x * (x + c) * mx, om * x * mt, G * m, -c * m, (n / 2) * c * (p + m)],
                     E5=[om * Bt, -((n - 1) + q) * B, (n - 1) * np.array([mp.mpf(1)] * len(B), dtype=object)])
        return {r: float(amax(sum(t[1:], t[0])) / max(amax(u) for u in t)) for r, t in terms.items()}


def main():
    path = [x for x in sys.argv[1:] if not x.startswith("--")][0]
    K = int(opt("K", "0"))
    bits, ref, ctl = int(opt("bits", "106")), int(opt("ref", "326")), int(opt("ctl", "53"))
    zJs = [mp.mpf(s) for s in opt("zJ", "0.5,0.6666666666666667,0.8").split(",")]
    mut = opt("mutate", "")
    mt, zx, z = load(path, bits)
    M, D = int(mt["M"]), mp.mpf(mt.get("D_str", mt["D"]))
    n = D - 2
    nodes = [mp.mpf(v) for v in mt["nodes"]]
    p1, c0, Delta = z[:M], z[M:2 * M], z[-1]
    out = dict(state=path, D=float(D), M=M, K=K, bits=bits, ref=ref, ctl=ctl, mutate=mut, Delta=str(Delta))
    t0 = time.time()
    nf = 1.2 * n if mut == "n" else n
    Fr = centre0(p1, c0, Delta, nf, M, K, ref)
    out["sec_ref"] = time.time() - t0
    ok = True
    # C1: rows and the node match (exact state values at the reference precision)
    rw = {str(xt): rows(Fr, mp.mpf(xt), n, ref + 40) for xt in ("0.3", "0.5")}
    rmax = max(v for r in rw.values() for v in r.values())
    nm = []
    with mp.workprec(ref + 40):
        for i, xn in enumerate(nodes):
            base = 2 * M + 3 * M * i
            w = 0.0
            for j, f in enumerate(("p", "m", "c")):
                nv = zx[base + j * M:base + (j + 1) * M]
                sv = horner(Fr[f], xn, K, ref + 40)
                w = max(w, float(amax([a - b for a, b in zip(sv, nv)]) / amax(nv)))
            nm.append(w)
    c1 = rmax <= 1e-80 and max(nm) <= 1e-20
    out.update(rows=rw, rows_max=rmax, node_match=nm, C1="PASS" if c1 else "FAIL")
    print(f"state {path} D {float(D):g} M {M} K {K}{', MUTATED n -> 1.2 n' if mut else ''}: {ref}-bit series "
          f"{out['sec_ref']:.0f} s", flush=True)
    print(f"  C1 rows at x 0.3, 0.5: largest {rmax:.2e} (bar 1e-80); node match "
          f"{', '.join('%.2e' % v for v in nm)} at x {', '.join('%.4f' % float(v) for v in nodes)} (bar 1e-20): "
          f"{out['C1']}", flush=True)
    if mut == "n":
        jo = opt("json", "")
        if jo:
            json.dump(out, open(jo, "w"), indent=1)
        print(f"  control --mutate=n: C1 {'FAILED as it must' if not c1 else 'PASSED: the control did not fire'}")
        sys.exit(0 if not c1 else 1)
    ok &= c1
    # root-test radius over the upper half of the orders
    with mp.workprec(ref):
        Rc = min(min(float(amax(Fr[f][k]) ** (-mp.mpf(1) / k)) for k in range(K // 2, K + 1) if amax(Fr[f][k]) > 0)
                 for f in FIELDS)
    out["Rc_min_upper_half"] = Rc
    t1 = time.time()
    Fl = centre0(p1, c0, Delta, n, M, K, bits)
    out["sec_bits"] = time.time() - t1
    t1 = time.time()
    Fc = centre0(p1, c0, Delta, n, M, K, ctl)
    out["sec_ctl"] = time.time() - t1
    print(f"  root-test radius (smallest over fields, orders {K // 2}..{K}) {Rc:.4f}; {bits}-bit series "
          f"{out['sec_bits']:.0f} s, {ctl}-bit {out['sec_ctl']:.0f} s", flush=True)
    out["joins"] = []
    for zJ in zJs:
        with mp.workprec(bits):
            xJ = mp.sqrt(zJ)
        r = dict(zJ=float(zJ), xJ=float(xJ))
        with mp.workprec(ref + 40):
            Sr = {f: horner(Fr[f], xJ, K, ref) for f in FIELDS}
            nS = {f: amax(Sr[f]) for f in FIELDS}
            T = [max(float(amax(Fr[f][k]) * xJ ** k / nS[f]) for f in FIELDS) for k in range(K + 1)]
        K0 = next((k for k in range(K + 1) if all(t < 1e-64 for t in T[k:])), None)
        r.update(T_K=T[K], T_max=max(T), k_Tmax=T.index(max(T)), K0=K0, valid=T[K] <= 1e-70)
        ok &= r["valid"]
        if K0 is None:
            print(f"  z_J {float(zJ):.4f} (x_J {float(xJ):.6f}): T(K) {T[K]:.2e}, no K_0 by K: INVALID", flush=True)
            out["joins"].append(r)
            continue
        with mp.workprec(ref + 40):
            Sr0 = {f: horner(Fr[f], xJ, K0, ref) for f in FIELDS}
            Sl0 = {f: horner(Fl[f], xJ, K0, bits) for f in FIELDS}
            Sc0 = {f: horner(Fc[f], xJ, K0, ctl) for f in FIELDS}
            per = {f: float(amax([a - b for a, b in zip(Sl0[f], Sr0[f])]) / amax(Sr0[f])) for f in FIELDS}
            perc = {f: float(amax([a - b for a, b in zip(Sc0[f], Sr0[f])]) / amax(Sr0[f])) for f in FIELDS}
            # plant: the bits series' order 5 times 1 + 1e-15
            Fp = {f: Fl[f].copy() for f in FIELDS}
            with mp.workprec(bits):
                for f in FIELDS:
                    Fp[f][5] = Fp[f][5] * (1 + mp.mpf("1e-15"))
            Sp0 = {f: horner(Fp[f], xJ, K0, bits) for f in FIELDS}
            errp = max(float(amax([a - b for a, b in zip(Sp0[f], Sr0[f])]) / amax(Sr0[f])) for f in FIELDS)
            pred = max(float(amax(Fl[f][5]) * mp.mpf("1e-15") * xJ ** 5 / amax(Sr0[f])) for f in FIELDS)
        err, errc = max(per.values()), max(perc.values())
        fire_c, fire_p = errc > 1e-27, abs(errp / pred - 1) <= 0.01
        ok &= fire_c and fire_p
        r.update(err=err, err_fields=per, err_ctl=errc, plant_err=errp, plant_pred=pred, ctl_fires=fire_c,
                 plant_fires=fire_p, C3="PASS" if err <= 1e-27 else "FAIL")
        out["joins"].append(r)
        print(f"  z_J {float(zJ):.4f} (x_J {float(xJ):.6f}): K_0(1e-64) {K0}, T(K) {T[K]:.2e}, largest term over the "
              f"value {max(T):.3f} at order {r['k_Tmax']}; {bits}-bit err of the sum {err:.3e} "
              f"({', '.join('%s %.1e' % kv for kv in per.items())}) against 1e-27: {r['C3']}; controls: {ctl}-bit err "
              f"{errc:.2e} ({'fires' if fire_c else 'DOES NOT FIRE'}), plant at order 5 reads {errp:.3e} against "
              f"{pred:.3e} ({'fires' if fire_p else 'DOES NOT FIRE'})", flush=True)
    jo = opt("json", "")
    if jo:
        json.dump(out, open(jo, "w"), indent=1, default=float)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
