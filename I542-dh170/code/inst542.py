#!/usr/bin/env python3
"""#542: where does the null vector of a zero of det M(lambda) live, and does a finer grid reproduce it?

    python3 inst542.py selftest                      planted truth on random matrices (no kernel); exit 1 on a failure
    python3 inst542.py run CASE OUTDIR [--stage=controls,planted,extras,m40] [--zeros=a,b] [--threads=8]

Layout of an unknown vector (24 blocks of M points on the half grid, Delta fixed, phase row dropped):
p1, c0 | 5 nodes x (p, m, a, c) | m_h, a_h; parity odd, even | odd, odd, even, even | odd, even (hpkernel resample_z).
The mode matrix A(lam) is the complex 24M x 24M matrix of hp/modecount_cx (hi + lo summed to complex128). Rows and
columns are equilibrated once per (state, M) by Ruiz's iteration (hp/mode_scale.ruiz) of |A(1.7)| and the scalings
(powers of two) are kept for every lam: S = Dr A Dc, y = Dc^-1 x.

Per zero (lam*, x), at M:
  null vector: Newton on lam with the smallest singular triplet of S (S v = sigma u; lam <- lam - sigma / u^H S' v,
      S' by a difference quotient against the previous iterate); y = v, x = Dc y.
  m1:   share of |y|^2 on p1's harmonics 14 .. kf (the centre data's unpinned weak ladder).
  m2:   share of |y|^2 on harmonics above M/2 (all blocks); k*: the harmonic with the largest share.
  r(M'): x resampled to M' by resample_z (Re x and Im x), r = |Dr' A'(lam*) R x| / median |Dr' A'(lam*) v_j|, with v_j
      random-phase copies of R x (same magnitude per block and harmonic).
Verdict (bars fixed in the plan, comment 7358244417): with b1, b2, b3 the largest m1, m2, r(64) of the three controls,
resolved if m1, m2, r(64) are each <= 10 b, artifact if any is >= 100 b, else undetermined.
"""
import csv
import json
import math
import os
import sys
import time

import numpy as np
from scipy.linalg import svd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
for d in (os.environ.get("HP_DIR"), os.path.expanduser("~/Source/choptuik-large-d-542/hp"),
          os.path.expanduser("~/Source/choptuik-large-d/hp")):
    if d and os.path.isdir(d):            # the first that exists only: a later insert would shadow it
        HP_USED = d
        sys.path.insert(0, d)
        break

MUT = os.environ.get("INST542_MUTATE", "")      # parity | scramble | wrongkf: selftest controls, each must fail it
FLOOR = 1e-12                                    # the bars' noise floor: a control that measures exactly 0 has no multiple
K = 5
PAR = ["odd", "even"] + ["odd", "odd", "even", "even"] * K + ["odd", "even"]
NB = len(PAR)
LAM_REF = 1.7
RES_BAR, ART_BAR = 10.0, 100.0


# ------------------------------------------------------------------ harmonics
def wts(M):
    w = np.full(M + 1, 2.0)
    w[0] = w[M] = 1.0
    return w


def harm(f, par):
    """c_k = rfft of the odd or even extension of the half-grid field f, over 2M (the convention of resample_z)"""
    if MUT == "parity":
        par = "even" if par == "odd" else "odd"
    full = np.r_[f, -f] if par == "odd" else np.r_[f, f]
    return np.fft.rfft(full) / (2 * len(f))


def synth(c, M):
    k = np.arange(M + 1)
    th = np.pi * np.arange(M) / M
    return ((wts(M) * c)[None, :] * np.exp(1j * np.outer(th, k))).real.sum(1)


def spectrum(v, M):
    """E[b, k]: the mean square of harmonic k of block b (Re and Im parts added); the sum is |v|^2 / M"""
    E = np.zeros((NB, M + 1))
    for part in (v.real, v.imag):
        for b in range(NB):
            E[b] += wts(M) * np.abs(harm(part[b * M:(b + 1) * M], PAR[b])) ** 2
    return E


def measures(v, M, kf, kweak=14):
    if MUT == "wrongkf":
        kweak = 2
    E = spectrum(v, M)
    tot = E.sum()
    prof = E.sum(0)
    return dict(m1=float(E[0, kweak:kf + 1].sum() / tot), m2=float(E[:, M // 2 + 1:].sum() / tot),
                kstar=int(np.argmax(prof)), kmean=float((prof * np.arange(M + 1)).sum() / tot))


def resample(x, M0, M1):
    from hpkernel.driver import resample_z
    out = []
    for part in (x.real, x.imag):
        z, _ = resample_z(np.r_[part, 0.0], M0, M1, K)
        out.append(z[:-1])
    return out[0] + 1j * out[1]


def scramble(x, M, rng):
    """random phases on every (block, harmonic): the same magnitudes as x, nothing else"""
    if MUT == "scramble":
        return x.copy()
    out = []
    for part in (x.real, x.imag):
        v = np.empty_like(part)
        for b in range(NB):
            c = harm(part[b * M:(b + 1) * M], PAR[b])
            v[b * M:(b + 1) * M] = synth(np.abs(c) * np.exp(2j * np.pi * rng.random(M + 1)), M)
        out.append(v)
    return out[0] + 1j * out[1]


def band_vector(M, kmin, kmax, rng, scale=None):
    """a complex vector of 24 blocks with random coefficients on harmonics kmin..kmax allowed by each block's parity"""
    out = []
    for _ in range(2):
        v = np.empty(NB * M)
        for b in range(NB):
            c = np.zeros(M + 1, complex)
            for k in range(kmin, min(kmax, M - 1) + 1):
                if (k % 2 == 1) == (PAR[b] == "odd"):
                    c[k] = (rng.standard_normal() + 1j * rng.standard_normal()) * (1.0 if scale is None else scale(b, k))
            v[b * M:(b + 1) * M] = synth(c, M)
        out.append(v)
    return out[0] + 1j * out[1]


# ------------------------------------------------------------------ matrices
def ruiz_scalings(A):
    from mode_scale import ruiz
    r, c = ruiz(A)
    return np.exp2(r), np.exp2(c)


def block_scaling(Dc, M):
    """Dc's geometric mean per block: the same scale per field, no entry-to-entry staircase"""
    out = np.empty_like(Dc)
    for b in range(NB):
        out[b * M:(b + 1) * M] = np.exp2(np.mean(np.log2(Dc[b * M:(b + 1) * M])))
    return out


class Real:
    """the stored state's mode matrices at complex lam, cached on disk"""

    def __init__(self, path, kf, M, cache, threads=8, log=print, fmax=1e-15):
        # fmax 1e-15 is the counts' value (--fmax in #230, #238, #252): the stored states' own |F| is 1.6e-19 at D 55 M 48
        from modecount_common import setup
        self.st = setup(path, kf=kf, threads=threads, log=log, fmax=fmax)
        log(f"  state {os.path.basename(path)}: |F| in {self.st.F_in:.2e}, after {self.st.F:.2e} (fmax {fmax:.0e})")
        assert self.st.M == M and len(self.st.meta["nodes"]) == K, (self.st.M, M)
        self.M, self.kf, self.N, self.path = M, kf, NB * M, path
        self.tag = f"D{self.st.D:.6f}_M{M}_kf{kf}"
        self.cache = cache
        os.makedirs(cache, exist_ok=True)
        self.nb = 0
        self.t_build = 0.0
        self.lam_ref = complex(LAM_REF)
        self.Dr, self.Dc = ruiz_scalings(self.A(self.lam_ref))
        self.Dcb = block_scaling(self.Dc, M)

    def A(self, lam):
        lam = complex(lam)
        f = os.path.join(self.cache, f"{self.tag}_{lam.real!r}_{lam.imag!r}.npy")
        if os.path.exists(f):
            return np.load(f)
        t = time.time()
        rh, rl, ih, il = self.st.c.mode_matrix(self.st.zh, self.st.zl, lam.real, lam.imag)
        A = (np.asarray(rh) + np.asarray(rl)) + 1j * (np.asarray(ih) + np.asarray(il))
        self.nb += 1
        self.t_build += time.time() - t
        np.save(f, A)
        return A

    def zbase(self):
        return np.asarray(self.st.zh)[:self.N] + np.asarray(self.st.zl)[:self.N]


class Planted:
    """A(lam) = A0 (I - (lam / lam_p) x y^H), y = x / x^H x: det B = det A0 (1 - lam / lam_p), a zero at lam_p with null
    vector x and everything else as the base matrix's. persist=False leaves the matrix plain (the mode is not there)."""

    def __init__(self, base, lam_p, x, persist=True):
        self.base, self.M, self.kf, self.N = base, base.M, base.kf, base.N
        self.Dr, self.Dc, self.Dcb = base.Dr, base.Dc, base.Dcb
        self.lam_p, self.persist = lam_p, persist
        self.A0 = base.A(base.lam_ref)
        if persist:
            self.Ax = self.A0 @ x
            self.yh = (x / np.vdot(x, x)).conj()

    def A(self, lam):
        if not self.persist:
            return self.base.A(lam)
        return self.A0 - (complex(lam) / self.lam_p) * np.outer(self.Ax, self.yh)


class Synth:
    """a random complex matrix on the layout of M (selftest; no kernel): block-constant row and column scales over
    several decades times I + 0.3 G / sqrt(N), so that a planted mode is the one small singular value"""

    def __init__(self, M, seed, kf=23):
        rng = np.random.default_rng(seed)
        self.M, self.kf, self.N = M, kf, NB * M
        self.lam_ref = complex(LAM_REF)
        sr = np.repeat(np.exp(2.0 * rng.standard_normal(NB)), M)
        sc = np.repeat(np.exp(2.0 * rng.standard_normal(NB)), M)
        G = (rng.standard_normal((self.N, self.N)) + 1j * rng.standard_normal((self.N, self.N))) / math.sqrt(2 * self.N)
        self.A0 = sr[:, None] * (np.eye(self.N) + 0.3 * G) * sc[None, :]
        self.Dr, self.Dc = ruiz_scalings(self.A0)
        self.Dcb = block_scaling(self.Dc, M)

    def A(self, lam):
        return self.A0

    def zbase(self):
        return np.zeros(self.N)


# ------------------------------------------------------------------ null vector
def newton_null(prov, lam0, nmax=5, tol=1e-9, h=1e-5, log=print, maxstep=0.5):
    """the zero of det A nearest lam0 and its null vector: Newton with the smallest singular triplet of S = Dr A Dc"""
    Dr, Dc = prov.Dr, prov.Dc
    S = lambda lam: prov.A(lam) * Dr[:, None] * Dc[None, :]
    lam = complex(lam0)
    prev = (lam + h, S(lam + h))
    hist = []
    status = "max_iter"
    for it in range(nmax + 1):
        Sk = S(lam)
        U, s, Vh = svd(Sk, full_matrices=False, check_finite=False)
        u, v = U[:, -1], Vh[-1].conj()
        hist.append(dict(it=it, lam=[lam.real, lam.imag], sigma=float(s[-1]), sigma2=float(s[-2])))
        log(f"    it {it}: lam {lam.real:.10f} {lam.imag:+.10f}i  sigma {s[-1]:.3e}  sigma2 {s[-2]:.3e}")
        if it == nmax:
            break
        dS = (Sk - prev[1]) / (lam - prev[0])
        step = -(u.conj() @ (Sk @ v)) / (u.conj() @ (dS @ v))
        if abs(step) > maxstep:
            status = "diverged"
            break
        if abs(step) < tol * max(1.0, abs(lam)):
            status = "converged"
            break
        prev = (lam, Sk)
        lam = lam + step
    return dict(lam=lam, sigma=float(s[-1]), sigma2=float(s[-2]), y=v, x=Dc * v, status=status, hist=hist)


def r_at(fine, lam, x, M0, rng, ndraw=6):
    """|Dr' A'(lam) R x| over the median of the random-phase copies' (fine: a provider at M')"""
    xr = resample(x, M0, fine.M)
    keep = float(np.linalg.norm(xr) / np.linalg.norm(x))
    if keep < 1e-12:
        return float("nan"), float("nan"), float("nan"), keep
    A = fine.A(lam)
    res = float(np.linalg.norm(fine.Dr * (A @ xr)))
    base = [float(np.linalg.norm(fine.Dr * (A @ scramble(xr, fine.M, rng)))) for _ in range(ndraw)]
    b = float(np.median(base))
    return res / b, res, b, keep


def evaluate(prov, fines, lam0, rng, log=print, nmax=6, tol=1e-8):
    """null vector at prov's M from lam0, then the measures and r(M') for the providers in fines {M': provider}"""
    nv = newton_null(prov, lam0, nmax=nmax, tol=tol, log=log)
    out = dict(lam=nv["lam"], sigma=nv["sigma"], sigma2=nv["sigma2"], status=nv["status"], hist=nv["hist"], y=nv["y"],
               x=nv["x"])
    out.update(measures(nv["y"], prov.M, prov.kf))                               # posted: Ruiz-scaled unknowns
    out.update({k + "_blk": v for k, v in measures(nv["x"] / prov.Dcb, prov.M, prov.kf).items()})
    out.update({k + "_phys": v for k, v in measures(nv["x"], prov.M, prov.kf).items()})
    for Mp, fine in fines.items():
        r, res, b, keep = r_at(fine, nv["lam"], nv["x"], prov.M, rng)
        out[f"r{Mp}"], out[f"res{Mp}"], out[f"rbase{Mp}"], out[f"keep{Mp}"] = r, res, b, keep
    return out


# ------------------------------------------------------------------ verdict
KEYS = ("m1", "m2", "r64")


def bars(controls, sfx=""):
    return {k: max(max(c[k + sfx if k != "r64" else k] for c in controls), FLOOR) for k in KEYS}


def verdict(row, b, sfx=""):
    q = [row[k + sfx if k != "r64" else k] / b[k] for k in KEYS]
    if any(x >= ART_BAR for x in q):
        return "artifact", q
    if all(x <= RES_BAR for x in q):
        return "resolved", q
    return "undetermined", q


# ------------------------------------------------------------------ selftest
def slogdet(S):
    """(unit phase, ln|det|) from a partially pivoted LU (numpy's slogdet warns spuriously on this Mac's LAPACK)"""
    from scipy.linalg import lu_factor
    lu, piv = lu_factor(S, check_finite=False)
    d = np.diag(lu)
    ph = np.prod(d / np.abs(d)) * (-1) ** int(np.sum(piv != np.arange(len(piv))))
    return ph, float(np.log(np.abs(d)).sum())


def cosine(a, b):
    return abs(np.vdot(a, b)) / (np.linalg.norm(a) * np.linalg.norm(b))


def selftest(M0=24, M1=32, log=lambda *a: None):
    """planted truth on synthetic matrices of the real layout: no kernel, nothing of the physics. Exit status 1 on a
    failed check. INST542_MUTATE=parity|scramble|wrongkf breaks one piece on purpose; the run must then fail."""
    fails = []

    def check(name, ok, msg=""):
        print(("PASS " if ok else "FAIL ") + name + ("  " + msg if msg else ""), flush=True)
        if not ok:
            fails.append(name)

    rng = np.random.default_rng(20261202)

    # ---- harmonics: round trip, Parseval, bands
    f = rng.standard_normal(M0)
    c = harm(f, "odd")
    check("harm/synth round trip", np.allclose(synth(c, M0), f, atol=1e-13))
    check("Parseval", abs((wts(M0) * np.abs(harm(f, "even")) ** 2).sum() - (f @ f) / M0) < 1e-13 * (f @ f) / M0)
    lo = band_vector(M0, 1, 6, rng)
    hi = band_vector(M0, M0 // 2 + 1, M0 - 1, rng)
    mlo, mhi = measures(lo, M0, 20), measures(hi, M0, 20)
    check("low band: m2 = 0, k* <= 6", mlo["m2"] < 1e-24 and mlo["kstar"] <= 6, f"m2 {mlo['m2']:.1e} k* {mlo['kstar']}")
    check("high band: m2 = 1, k* > M/2", mhi["m2"] > 1 - 1e-12 and mhi["kstar"] > M0 // 2,
          f"m2 {mhi['m2']:.12f} k* {mhi['kstar']}")
    p1 = np.zeros(NB * M0, complex)
    c15 = np.zeros(M0 + 1, complex)
    c15[15] = 1.0
    p1[:M0] = synth(c15, M0)
    check("m1 sees p1's harmonic 15", measures(p1, M0, 20)["m1"] > 1 - 1e-12, f"{measures(p1, M0, 20)['m1']:.12f}")
    c7 = np.zeros(M0 + 1, complex)
    c7[7] = 1.0
    p1[:M0] = synth(c7, M0)
    check("m1 ignores p1's harmonic 7", measures(p1, M0, 20)["m1"] < 1e-24, f"{measures(p1, M0, 20)['m1']:.1e}")

    # ---- scramble: the spectrum stays, the vector does not
    sc = scramble(lo, M0, rng)
    d = np.abs(spectrum(sc, M0) - spectrum(lo, M0)).max() / spectrum(lo, M0).max()
    check("scramble keeps the spectrum", d < 1e-12, f"{d:.1e}")
    check("scramble changes the vector", cosine(sc, lo) < 0.5, f"cosine {cosine(sc, lo):.3f}")

    # ---- resample keeps the low band
    r = resample(lo, M0, M1)
    E0, E1 = spectrum(lo, M0), spectrum(r, M1)
    d = np.abs(E1[:, :7] - E0[:, :7]).max() / E0.max()
    check("resample keeps harmonics 1..6", d < 1e-12, f"{d:.1e}")

    # ---- one null vector, found from 0.05 off
    base0, base1 = Synth(M0, 1), Synth(M1, 2)

    def planted(lam_p, x, persist_fine=True):
        xf = resample(x, M0, M1)
        return Planted(base0, lam_p, x), Planted(base1, lam_p, xf, persist=persist_fine)

    lam_p = 0.9 + 1.3j
    x = band_vector(M0, 1, 8, rng)
    p0, p1_ = planted(lam_p, x)
    nv = newton_null(p0, lam_p + 0.03 + 0.04j, log=log)
    check("Newton finds the planted zero", nv["status"] == "converged" and abs(nv["lam"] - lam_p) < 1e-9,
          f"|dlam| {abs(nv['lam'] - lam_p):.1e} {nv['status']}")
    check("null vector is the planted x", cosine(nv["x"], x) > 1 - 1e-9, f"1 - cos {1 - cosine(nv['x'], x):.1e}")
    check("sigma gap", nv["sigma"] < 1e-8 * nv["sigma2"], f"{nv['sigma']:.1e} vs {nv['sigma2']:.1e}")

    # ---- the verdicts: controls, C1, C2, C3, and the r-only case
    def run(lam_p, x, persist_fine=True):
        a, b = planted(lam_p, x, persist_fine)
        return evaluate(a, {"64": b}, lam_p + 0.03 + 0.04j, rng, log=log)

    ctrl = [run(l, band_vector(M0, 1, 4, rng)) for l in (0.5 + 0.2j, 1.5 - 0.4j, 2.0 + 0.1j)]
    xlo, xhi = band_vector(M0, 1, 8, rng), band_vector(M0, M0 // 2 + 1, M0 - 1, rng)
    cases = {"C1 low": run(0.9 + 1.3j, xlo), "C2 high": run(0.7 + 1.1j, xhi),
             "C3 low, as C2's slot": run(0.7 + 1.1j, xlo), "C3 high, as C1's slot": run(0.9 + 1.3j, xhi),
             "C5 low, absent at the fine grid": run(0.9 + 1.3j, xlo, persist_fine=False)}
    for sfx, name in (("_blk", "block scale"), ("", "Ruiz scale (posted)")):
        b = bars(ctrl, sfx)
        v = {k: verdict(row, b, sfx) for k, row in cases.items()}
        print(f"  [{name}] bars m1 {b['m1']:.1e} m2 {b['m2']:.1e} r {b['r64']:.1e}; "
              + "; ".join(f"{k}: {v[k][0]} ({', '.join(f'{q:.0e}' for q in v[k][1])})" for k in v))
        if sfx == "_blk":
            check("controls resolved", all(verdict(c, b, sfx)[0] == "resolved" for c in ctrl))
            check("C1 low band: resolved", v["C1 low"][0] == "resolved")
            check("C2 high band: artifact", v["C2 high"][0] == "artifact")
            check("C3 flips C1 -> artifact", v["C3 high, as C1's slot"][0] == "artifact")
            check("C3 flips C2 -> resolved", v["C3 low, as C2's slot"][0] == "resolved")
            check("C5 absent at the fine grid: artifact", v["C5 low, absent at the fine grid"][0] == "artifact")
            rr = cases["C5 low, absent at the fine grid"]["r64"]
            c5 = cases["C5 low, absent at the fine grid"]
            check("C5 by r alone", rr > ART_BAR * b["r64"] and c5["m2_blk"] < b["m2"] * RES_BAR,
                  f"r {rr:.2f} m2 {c5['m2_blk']:.1e}")

    # ---- the planted matrix has the determinant it claims; the winding about a circle moves by 1 across its edge
    def winding(pl, centre, rad, n=96):
        th = 2 * np.pi * (np.arange(n) + 0.5) / n
        ph = np.array([slogdet(pl.A(centre + rad * np.exp(1j * t)) * pl.Dr[:, None] * pl.Dc[None, :])[0]
                       for t in th])
        step = np.angle(np.roll(ph, -1) / ph)
        assert np.abs(step).max() < np.pi / 2, "contour under-sampled"
        return int(round(step.sum() / (2 * np.pi)))

    xx = band_vector(M0, 1, 8, rng)
    A_in, A_out = Planted(base0, 1.0 + 0.1j, xx), Planted(base0, 1.0 + 0.9j, xx)
    sc = lambda pl, lam: slogdet(pl.A(lam) * pl.Dr[:, None] * pl.Dc[None, :])
    d0, d1 = sc(A_in, 0.3), sc(A_in, 0.7 + 0.2j)
    ratio = (d1[0] * np.exp(d1[1] - d0[1])) / (d0[0])
    want = (1 - (0.7 + 0.2j) / (1.0 + 0.1j)) / (1 - 0.3 / (1.0 + 0.1j))
    check("planted det = det A0 (1 - lam/lam_p)", abs(ratio - want) < 1e-9 * abs(want), f"{abs(ratio - want):.1e}")
    w_in, w_out = winding(A_in, 1.0, 0.5), winding(A_out, 1.0, 0.5)
    check("winding: 1 inside, 0 when lam_p crosses the edge", (w_in, w_out) == (1, 0), f"{w_in}, {w_out}")

    print("selftest: " + ("all checks pass" if not fails else f"FAILED: {', '.join(fails)}"))
    return 1 if fails else 0


# ------------------------------------------------------------------ the run on stored states
COLS = ["D", "M", "kf", "state", "name", "kind", "lam_re", "lam_im", "dlam_known", "newton", "sigma_min", "sigma2",
        "m1", "m2", "kstar", "m1_blk", "m2_blk", "kstar_blk", "m1_phys", "m2_phys", "kstar_phys",
        "r40", "r64", "keep40", "keep64", "q_m1", "q_m2", "q_r64", "verdict", "verdict_blk", "verdict_phys", "note"]


def dtheta(zb, M):
    """d/dtheta of every block of a real state vector by the spectral derivative of its odd or even extension"""
    out = np.empty_like(zb)
    k = np.arange(M + 1)
    for b in range(NB):
        c = harm(zb[b * M:(b + 1) * M], PAR[b]) * (1j * k)
        if PAR[b] == "even":
            c[M] = 0
        out[b * M:(b + 1) * M] = synth(c, M)
    return out


class Out:
    def __init__(self, d):
        self.d = d
        os.makedirs(d, exist_ok=True)
        self.csv = os.path.join(d, "mode_zeros.csv")
        self.jl = os.path.join(d, "mode_zeros.jsonl")
        if not os.path.exists(self.csv):
            with open(self.csv, "w", newline="") as fh:
                csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n").writeheader()

    def add(self, row, rec):
        with open(self.csv, "a", newline="") as fh:
            csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n", extrasaction="ignore").writerow(
                {k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in row.items()})
        rec = {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in rec.items() if k not in ("x", "y")}
        with open(self.jl, "a") as fh:
            fh.write(json.dumps(rec, default=complex_json) + "\n")

    def vec(self, name, x):
        np.savez_compressed(os.path.join(self.d, f"vec_{name}.npz"), x=x)


def complex_json(o):
    if isinstance(o, complex):
        return [o.real, o.imag]
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    raise TypeError(type(o))


def make_row(spec, base, name, kind, ev, known=None, bs=None, note=""):
    row = dict(D=spec["D"], M=base.M, kf=base.kf, state=os.path.basename(base.path), name=name, kind=kind,
               lam_re=ev["lam"].real, lam_im=ev["lam"].imag, newton=ev["status"], sigma_min=ev["sigma"],
               sigma2=ev["sigma2"], note=note)
    if known is not None:
        row["dlam_known"] = abs(ev["lam"] - known)
    for k in ("m1", "m2", "kstar", "m1_blk", "m2_blk", "kstar_blk", "m1_phys", "m2_phys", "kstar_phys", "r40", "r64",
              "keep40", "keep64"):
        if k in ev:
            row[k] = ev[k]
    if bs is not None:
        for sfx, nm in (("", "verdict"), ("_blk", "verdict_blk"), ("_phys", "verdict_phys")):
            v, q = verdict(ev, bs[sfx], sfx)
            row[nm] = v
            if sfx == "":
                row["q_m1"], row["q_m2"], row["q_r64"] = q
    return row


def run(spec_path, outdir, stages, threads=8):
    spec = json.load(open(spec_path))
    cache = os.path.expanduser(spec.get("cache", "~/Source/i542_cache"))
    out = Out(outdir)
    t0 = time.time()
    log = lambda *a: print(time.strftime("%H:%M:%S", time.gmtime()), *a, flush=True)
    log(f"spec {spec_path}: D {spec['D']} M {spec['M']} kf {spec['kf']} stages {stages}")
    M = spec["M"]
    base = Real(spec["states"][str(M)], spec["kf"], M, cache, threads, log=log)
    fines = {str(m): Real(spec["states"][str(m)], spec["kf"], m, cache, threads, log=log) for m in spec["fine"]}
    log(f"providers ready: {len(fines) + 1} Ruiz scalings, {base.nb + sum(f.nb for f in fines.values())} builds, "
        f"hpkernel {getattr(sys.modules.get('hpkernel'), '__file__', '?')}")
    rng = np.random.default_rng(spec.get("seed", 542))
    ctrl, ctrl_ev = [], []
    known = dict(phys=spec["lam_phys"], gauge=base.st.lam_g, tau=0.0)
    off = 0.03 + 0.04j
    rc = 0
    if "controls" in stages:
        for nm in ("phys", "gauge", "tau"):
            log(f"control {nm}: known {known[nm]:.6f}, start {known[nm] + off}")
            ev = evaluate(base, fines, known[nm] + off, rng, log=log)
            dl = abs(ev["lam"] - known[nm])
            ok = ev["status"] == "converged" and dl < 1e-3 and ev["sigma"] < 1e-3 * ev["sigma2"]
            note = ""
            if nm == "tau":
                dz = dtheta(base.zbase(), M)
                cs = cosine(ev["x"], dz)
                note = f"cos with dz/dtheta {cs:.9f}"
                ok = ok and cs > 1 - 1e-3
            row = make_row(spec, base, f"control_{nm}", "control", ev, known[nm], None, note)
            row["verdict"] = "control" if ok else "CONTROL FAILED"
            out.add(row, dict(ev, **row))
            out.vec(f"{spec['D']:.4f}_M{M}_control_{nm}", ev["x"])
            log(f"  {row['verdict']}: lam {ev['lam']:.8f} dlam {dl:.1e} sigma {ev['sigma']:.1e}/{ev['sigma2']:.1e} "
                f"m1 {ev['m1']:.2e} m2 {ev['m2']:.2e} k* {ev['kstar']} r40 {ev.get('r40', float('nan')):.2e} "
                f"r64 {ev.get('r64', float('nan')):.2e} {note}; builds {base.nb}+{sum(f.nb for f in fines.values())}, "
                f"{time.time() - t0:.0f} s")
            ctrl.append(row)
            ctrl_ev.append(ev)
            if not ok:
                log(f"STOP: control {nm} not found as expected (P1): the instrument is not trusted")
                return 2
    bs = {sfx: bars(ctrl_ev, sfx) for sfx in ("", "_blk", "_phys")}
    log("bars (m1, m2, r64): " + "; ".join(f"{sfx or 'posted'}: {b['m1']:.2e} {b['m2']:.2e} {b['r64']:.2e}" for sfx, b in bs.items()))
    if "planted" in stages:
        lp = complex(*spec.get("planted_lam", [0.9, 1.3]))
        lp2 = lp + 0.4 - 0.2j
        xlo = band_vector(M, 1, 8, rng)
        xhi = band_vector(M, M // 2 + 1, M - 1, rng)
        cases = [("C1_low", lp, xlo, True), ("C2_high", lp2, xhi, True), ("C3_high_in_C1_slot", lp, xhi, True),
                 ("C3_low_in_C2_slot", lp2, xlo, True), ("C5_low_absent_fine", lp, xlo, False)]
        want = dict(C1_low="resolved", C2_high="artifact", C3_high_in_C1_slot="artifact", C3_low_in_C2_slot="resolved",
                    C5_low_absent_fine="artifact")
        got = {}
        for nm, lam_p, x, persist_fine in cases:
            pb = Planted(base, lam_p, x)
            pf = {k: Planted(f, lam_p, resample(x, M, f.M), persist=persist_fine) for k, f in fines.items()}
            ev = evaluate(pb, pf, lam_p + off, rng, log=log)
            row = make_row(spec, base, nm, "planted", ev, lam_p, bs, "planted " + want[nm] + " expected")
            out.add(row, dict(ev, **row))
            got[nm] = row["verdict"]
            log(f"  {nm}: found {ev['lam']:.8f} (dlam {abs(ev['lam'] - lam_p):.1e}) -> {row['verdict']} (blk {row['verdict_blk']}, "
                f"phys {row['verdict_phys']}); q {row['q_m1']:.1e} {row['q_m2']:.1e} {row['q_r64']:.1e}")
        bad = [k for k in want if got[k] != want[k]]
        if bad:
            log(f"STOP: planted truth failed (P5): {bad}; the posted verdicts are {got}")
            return 3
        log("planted C1, C2, C3 and C5 as expected (posted scaling)")
    if "extras" in stages:
        for i, e in enumerate(spec["extras"]):
            lam0 = complex(e["lam"][0], e["lam"][1])
            log(f"extra {e.get('name', i)}: start {lam0}")
            ev = evaluate(base, fines, lam0, rng, log=log)
            note = f"stored {e.get('src', '')}"
            row = make_row(spec, base, e.get("name", f"extra{i}"), "extra", ev, lam0, bs, note)
            out.add(row, dict(ev, **row))
            out.vec(f"{spec['D']:.4f}_M{M}_{e.get('name', i)}", ev["x"])
            log(f"  lam {ev['lam']:.8f} (moved {abs(ev['lam'] - lam0):.1e}, {ev['status']}) sigma {ev['sigma']:.1e}/{ev['sigma2']:.1e} -> "
                f"{row['verdict']} (blk {row['verdict_blk']}, phys {row['verdict_phys']}); m1 {ev['m1']:.2e} m2 {ev['m2']:.2e} "
                f"k* {ev['kstar']} r40 {ev.get('r40', float('nan')):.2e} r64 {ev.get('r64', float('nan')):.2e}; "
                f"{time.time() - t0:.0f} s")
    log(f"done, {time.time() - t0:.0f} s")
    return rc


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        sys.exit(selftest())
    if len(sys.argv) > 3 and sys.argv[1] == "run":
        st = "controls,planted,extras"
        th = 8
        for a in sys.argv[4:]:
            if a.startswith("--stages="):
                st = a.split("=", 1)[1]
            if a.startswith("--threads="):
                th = int(a.split("=", 1)[1])
        sys.exit(run(sys.argv[2], sys.argv[3], st.split(","), th))
    sys.exit("usage: inst542.py selftest | run SPEC.json OUTDIR [--stages=controls,planted,extras] [--threads=8]")
