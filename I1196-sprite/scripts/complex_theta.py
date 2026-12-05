"""Step 3 of #1196: at the disc's nearest singularity x_s = x_a + R e^{+-i phi}, does z - c(z, theta)^2 = (x - c)(x + c) vanish for complex theta?

c(x, theta) = sum_h Chat_h(x) e^{i h theta}; Chat_h(x) is the disc's Taylor sum of c's harmonics at x = x_a + t. The harmonic sum is a valid
continuation in theta only inside the strip |Im theta| < beta(x), the decay rate of |Chat_h|; the zero search is restricted to |Im theta| <= 0.9 beta.
f = |t| / R in {0, 0.25, 0.5}: the Taylor sum is accurate there (its high-order terms, which carry float64 noise at the 1e-2 level, are damped by f^k),
and the singularity itself is not summed. A zero outside the strip is reported only from the local quadratic model (inferred): eta_0 = sqrt(2 g / kappa).
usage: complex_theta.py DISCS.json OUT.json"""
import json
import re
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1196/scripts")
import disc as Dc  # noqa: E402
import states as St  # noqa: E402

src, out = sys.argv[1], sys.argv[2]
J = json.load(open(src))
S = St.load(J["key"])
rows_out = []


def get_nd(r):
    nd = St.node_at(S, r["x"])
    if nd is not None:
        return nd
    base = float(re.search(r"marched from ([0-9.]+)", r["how"]).group(1))
    return St.march_to(S, r["x"], base)


def newton(Ch, fr, x, th0, bmax, it=40):
    th = th0
    for _ in range(it):
        e = np.exp(1j * fr * th)
        c = np.dot(Ch, e)
        dc = np.dot(1j * fr * Ch, e)
        F = x - c
        step = F / (-dc)
        th = th - step
        if abs(th.imag) > bmax or not np.isfinite(th):
            return None
        if abs(step) < 1e-13:
            break
    e = np.exp(1j * fr * th)
    return th if abs(x - np.dot(Ch, e)) < 1e-9 * abs(x) and abs(th.imag) <= bmax else None


for r in J["rows"]:
    if r["flag_x0"]:
        continue
    nd = get_nd(r)
    K, lam, R, phi = r["K"], r["lam"], r["head"]["R"], r["head"]["phi"]
    P = Dc.coeffs(S["D"], S["Delta"], nd, K, lam)
    Fc, fr = Dc.harmonics(P[3], even=True)
    keep = np.where(np.abs(fr) <= S["M"])[0]
    xa, g, kappa = nd["x"], r["g"], r["kappa"]
    eta0 = float(np.sqrt(2 * g / kappa)) if kappa > 0 else float("nan")
    rec = dict(tag=r["tag"], x=xa, g=g, R=R, phi=phi, kappa=kappa, eta0=eta0, res=[])
    for f in (0.0, 0.25, 0.5):
        for sg in (+1, -1):
            if f == 0.0 and sg == -1:
                continue
            s = f * (R / lam) * np.exp(sg * 1j * phi)
            x = xa + lam * s
            Ch = Dc.horner(Fc, s)
            beta = Dc.decay_rate(Ch, fr)
            # cut at the noise floor; eta_valid: the neglected tail amp(H) e^{eta H} stays below 1% of g
            amp = np.abs(Ch)
            ah = np.abs(fr)
            floor = np.median(amp[ah > 0.85 * ah.max()])
            above = ah[(amp > 5 * floor) & (ah > 10)]
            Hf = int(above.max()) if above.size else int(ah.max())
            Ch = np.where(ah <= Hf, Ch, 0.0)
            aH = max(float(np.max(amp[(ah > 0.9 * Hf) & (ah <= Hf)])), 1e-300)
            eta_valid = float(np.log(max(0.01 * g / aH, 1.0)) / Hf) if Hf > 0 else 0.0
            bmax = min(0.9 * beta, eta_valid)
            th_r = np.linspace(0, np.pi, 241)
            eta = np.linspace(-bmax, bmax, 41)
            TH = th_r[:, None] + 1j * eta[None, :]
            E = np.exp(1j * np.outer(TH.ravel(), fr))
            Cc = (E @ Ch).reshape(TH.shape)
            F1 = np.abs(x - Cc)
            F2 = np.abs(x + Cc)
            i1 = np.unravel_index(np.argmin(F1), F1.shape)
            # zero of x - c inside the strip by Newton from the best grid points of each Im theta
            zs = []
            for j in np.argsort(F1.min(axis=0))[:6]:
                z = newton(Ch, fr, x, th_r[np.argmin(F1[:, j])] + 1j * eta[j], bmax)
                if z is not None and all(abs(z - w) > 1e-6 for w in zs):
                    zs.append(z)
            real_min = float(np.min(np.abs(x - Cc[:, len(eta) // 2])))
            rec["res"].append(dict(f=f, sign=sg, x_re=float(x.real), x_im=float(x.imag), beta=float(beta), H_floor=Hf, eta_valid=float(eta_valid), bmax=float(bmax), min_F1_box=float(F1.min()), min_F1_real_theta=real_min,
                                   min_F1_over_g=float(F1.min() / g), at_eta=float(eta[i1[1]]), min_F2_box=float(F2.min()), zeros_in_strip=[[float(z.real), float(z.imag)] for z in zs],
                                   eta0_over_beta=float(eta0 / beta) if beta == beta else None))
    rows_out.append(rec)
    q = [z for z in rec["res"] if z["f"] == 0.5 and z["sign"] == 1][0]
    zz = sorted(q["zeros_in_strip"], key=lambda z: abs(z[1]))
    print("%-14s x_a %.6f g %.2e R %.2e eta0 %.3f | f=.5: beta %.4f valid |Im|<=%.4f, min|x-c|/g %.3f at Im %+.3f, zeros in range %d %s, min|x+c|/g %.1f" % (
        r["tag"], xa, g, R, eta0, q["beta"], q["bmax"], q["min_F1_over_g"], q["at_eta"], len(zz), [(round(a, 3), round(b, 3)) for a, b in zz[:3]], q["min_F2_box"] / g), flush=True)
    json.dump(dict(key=J["key"], rows=rows_out), open(out, "w"), indent=1)
