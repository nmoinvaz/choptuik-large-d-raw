#!/usr/bin/env python3
"""#542 Beyn pilot, pre-check 2: planted pencil with emulated build noise, double-double solves.

Pencil on the real cached matrix S0 (M 48, lam 1.7, Ruiz-scaled), exactly one det zero at tau = 0:
    S_pl(tau) = S0 (I - xh xh^H) + tau y xh^H,      xh = x / |x|, y a random unit vector.
Null vector at tau = 0: xh. Residue of S_pl^-1 b at 0: xh (u^H b) / (u^H y), u the left null vector of S0 (I - xh xh^H).
x_est = (1/N) sum_j tau_j S_pl(tau_j)^-1 b over the circle |tau - c| = rho, summed in double-double.
Noise: each node's matrix gets scale * |P| g, P the measured build noise pattern (the second difference of three builds at
lam = -h, 0, h, h = 2^-56, divided by sqrt 6; noise_est.py: Frobenius 2.3e-20, 14% of the entries), g standard normal fresh per
node (non-analytic in tau). scale 1 is the real build noise.
Checks:  c0  circle around the zero, eps in EPS: 1 - |cos(x_est, xh)|
         c1  circle with no zero inside: |x_est| is the noise floor
         c2  a stronger noise (EPS_MUT) must break c0 (the check can fail)
"""
import json, math, os, sys, time
import numpy as np
sys.path.insert(0, "/home/nathan/Source/i542_code")
import inst542dd as D  # noqa: E402
import inst542 as I  # noqa: E402
import multidouble as md  # noqa: E402

log = lambda *a: print(time.strftime("%H:%M:%S", time.gmtime()), *a, flush=True)
spec = json.load(open("/home/nathan/Source/i542_code/spec_D55_pilot.json"))
M = 48
base = D.RealDD(spec["states"]["48"], 23, M, os.path.expanduser("~/Source/i542_cache"), 8, log=log, fmax=1e-15)
n = base.N
NNODE = int(os.environ.get("NNODE", "8"))
EPS = [float(e) for e in os.environ.get("EPS", "0,1e-12,1e-8,1e-4,1e-2,1").split(",")]
rng = np.random.default_rng(int(os.environ.get("SEED", "1")))
KIND = os.environ.get("KIND", "real")        # real: the cached D 55 matrix; clean: synthetic, no junk; ladder: synthetic, junk down to 4e-17
if KIND == "real":
    S0 = base.model(1.7 + 0j).at(0j)
else:
    sy = D.SynthDD(M, 3, njunk=0 if KIND == "clean" else 8)
    S0 = tuple(a * (sy.Dr[:, None] * sy.Dc[None, :]) for a in sy.dd)
    log(f"synthetic {KIND}: n {n}")


def sigma_min(S0, iters=6):
    """smallest singular value of S0 by dd inverse iteration on the real block form (upper bound; the junk is resolved)"""
    Ah, Al = D.block(S0)
    vh, vl = D.invit(Ah, Al, np.random.default_rng(5).standard_normal(2 * n), np.zeros(2 * n), iters)
    rh, rl = md.dd_matvec(Ah, Al, vh, vl)
    return float(np.linalg.norm(rh + rl) / np.linalg.norm(vh))


def unit(v):
    return v / np.linalg.norm(v)


def cmv(S, v):
    """complex dd matrix times complex f64 vector, in double-double"""
    z = np.zeros(n)
    f = lambda A, B, w: md.dd_matvec(np.ascontiguousarray(A), np.ascontiguousarray(B), w, z)
    a1, a2 = f(S[0], S[1], np.ascontiguousarray(v.real)), f(S[2], S[3], np.ascontiguousarray(v.imag))
    b1, b2 = f(S[0], S[1], np.ascontiguousarray(v.imag)), f(S[2], S[3], np.ascontiguousarray(v.real))
    ur = D.dd_add2(a1[0], a1[1], -a2[0], -a2[1])
    ui = D.dd_add2(b1[0], b1[1], b2[0], b2[1])
    return ur[0], ur[1], ui[0], ui[1]


xh = unit(I.band_vector(M, 1, 8, rng))
y = unit(rng.standard_normal(n) + 1j * rng.standard_normal(n))
b = unit(rng.standard_normal(n) + 1j * rng.standard_normal(n))
u = cmv(S0, xh)                                    # S0 xh
log(f"|S0 xh| = {np.hypot(u[0], u[2]).sum() if False else np.linalg.norm(np.hypot(u[0] + u[1], u[2] + u[3])):.3e}")
fc = xh.conj()
yv = (y.real, np.zeros(n), y.imag, np.zeros(n))


def noise_pattern():
    cdir = "/home/nathan/Source/i542_beyn_cache"
    h = 2.0 ** -56
    sc = base.Dr[:, None] * base.Dc[None, :]
    B = [tuple(np.load(os.path.join(cdir, f"D55.035148_M48_kf23_{l!r}_0.0_dd.npy")) * sc[None]) for l in (h, 0.0, -h)] if False else None
    Bs = []
    for l in (h, 0.0, -h):
        b0 = np.load(os.path.join(cdir, f"D55.035148_M48_kf23_{l!r}_0.0_dd.npy"))
        Bs.append(tuple(a * sc for a in b0))
    d1, d2 = D.cdd_sub(Bs[0], Bs[1]), D.cdd_sub(Bs[1], Bs[2])
    dd2 = D.cdd_sub(d1, d2)
    return np.abs(dd2[0] + dd2[1]) / math.sqrt(6), np.abs(dd2[2] + dd2[3]) / math.sqrt(6)


PAT = noise_pattern()
log(f"noise pattern: Frobenius {math.hypot(np.linalg.norm(PAT[0]), np.linalg.norm(PAT[1])):.3e}")


def pencil(tau, eps, nrng):
    ty = D.cdd_scale(yv, complex(tau))
    w = D.cdd_sub(u, ty)
    Wm = D.cdd_scale(tuple(a[:, None] for a in w), fc[None, :])
    S = D.cdd_sub(S0, Wm)
    if eps:
        r = D.dd_addf(S[0], S[1], eps * PAT[0] * nrng.standard_normal(S[0].shape))
        i = D.dd_addf(S[2], S[3], eps * PAT[1] * nrng.standard_normal(S[2].shape))
        S = (r[0], r[1], i[0], i[1])
    return S


def estimate(centre, rho, eps, tag):
    nrng = np.random.default_rng(abs(hash(tag)) % 2 ** 32)
    acc = None
    zmax = 0.0
    for j in range(NNODE):
        th = 2 * math.pi * (j + 0.5) / NNODE
        tau = complex(centre + rho * np.exp(1j * th))
        Ah, Al = D.block(pencil(tau, eps, nrng))
        bh = np.r_[b.real, b.imag]
        xh_, xl_ = md.dd_solve(Ah, Al, bh, np.zeros(2 * n))
        z = (xh_[:n], xl_[:n], xh_[n:], xl_[n:])
        zmax = max(zmax, float(np.linalg.norm(xh_)))
        # weight tau_j / N (circle |tau - centre| = rho: d tau = i (tau - centre) dtheta; the residue at 0 is the sum of tau-weighted...)
        wj = complex(rho * np.exp(1j * th)) / NNODE            # (tau_j - centre)/N: integral of f over the circle / (2 pi i)
        if os.environ.get("BMUT") == "1":                      # mutant: drop the (tau_j - centre) weight; must fail c0
            wj = 1.0 / NNODE
        t = D.cdd_scale(z, wj)
        acc = t if acc is None else (lambda a, c: tuple(D.dd_add2(a[2 * i], a[2 * i + 1], c[2 * i], c[2 * i + 1])[k] for i in range(2) for k in range(2)))(acc, t)
    # acc is ordered (re_h, re_l, im_h, im_l) already by construction
    est = (acc[0] + acc[1]) + 1j * (acc[2] + acc[3])
    return est, zmax


def cosdev(e):
    return 1.0 - abs(np.vdot(xh, e)) / np.linalg.norm(e)


rho = 1.0
SIG = sigma_min(S0)
log(f"kind {KIND}: sigma_min(S0) {SIG:.2e}")
log(f"N {NNODE} nodes, rho {rho}; EPS {EPS}")
res = []
for eps in EPS:
    t0 = time.time()
    est, zmax = estimate(0.0, rho, eps, f"z{eps}")
    cd = cosdev(est)
    log(f"c0 zero inside, eps {eps:.0e}: |x_est| {np.linalg.norm(est):.3e}, 1-|cos| {cd:.3e}, max |S^-1 b| over nodes {zmax:.3e}; {time.time() - t0:.0f} s")
    est1, zmax1 = estimate(3.0, rho, eps, f"o{eps}")
    log(f"c1 no zero inside, eps {eps:.0e}: |x_est| {np.linalg.norm(est1):.3e} (noise floor), max |S^-1 b| {zmax1:.3e}")
    res.append(dict(eps=eps, norm_signal=float(np.linalg.norm(est)), cos_dev=float(cd), norm_floor=float(np.linalg.norm(est1)), zmax=zmax))
json.dump(dict(kind=KIND, sigma_min=SIG, N=NNODE, rho=rho, M=M, rows=res), open(os.environ.get("OUT", "beyn_planted.json"), "w"), indent=1)
log("done")
