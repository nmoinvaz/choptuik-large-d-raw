"""Taylor discs of hp's fields about a real point x0 (#1196).

The recursion is hp/src/model.rs `taylor_coeffs_fields` (the kernel's Python driver only calls it; hp/taylor_mp_check.py holds an
mpmath statement of the same recursion for form S, with a Hamiltonian-free a). Here it is written again in numpy with the series in the
scaled variable x = x0 + lam * s, so that a disc of radius R has scaled radius R / lam of order 1 and nothing overflows:

    x c_x         = G = (n-1) c (a^2 - 1)
    2 x a_x       = H = a (p^2 + m^2) + (n-1)(a - a^3)
    x (x - c) p_x = -omega x p_th + G p - c p + (n/2) c (p + m)
    x (x + c) m_x = -omega x m_th - G m + c m - (n/2) c (p + m)

Fields on the half tau grid (theta_j = pi j / M); p, m odd (d/dtheta by fseries.dmat_odd), a, c even. All coefficient arrays are
(K+1, M) in scaled units: C[k] = lam^k c_k. The coefficient of order k is a number of the same size as the field.

Estimators (Domb-Sykes, LS3) are e1lib's (#1193). Direction: sign pattern and a two-term linear recurrence (Prony of order 2).
"""
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1193/scripts")
sys.path.insert(0, "/home/sprite/w1196/solver/factored")
import e1lib as L  # noqa: E402
from fseries import dmat_odd  # noqa: E402

_DM = {}


def dmat(M, dtype=np.float64):
    key = (M, np.dtype(dtype).name)
    if key not in _DM:
        _DM[key] = dmat_odd(M).astype(dtype)  # the same float64 matrix at every precision: the operator is not what is tested
    return _DM[key]


def cs(A, B, k, lo=0):
    """sum_{j=lo}^{k} A[j] B[k-j], pointwise in theta (arrays of shape (>k, M))"""
    if k < lo:
        return 0.0 * A[0]
    return np.einsum("jm,jm->m", A[lo:k + 1], B[k - np.arange(lo, k + 1)])


def coeffs(D, Delta, nd, K, lam, mutate="", dtype=np.float64):
    """Taylor coefficients 0..K of (p, m, a, c) about nd['x'] in the variable s = (x - x0) / lam.
    nd: dict(x, p, m, a, c). Returns the four arrays of shape (K+1, M). mutate: one wrong term, for the controls."""
    M = len(nd["p"])
    n = dtype(D - 2.0)
    n1 = n - 1
    nh = n * dtype(0.5)
    if mutate == "nh":
        nh = n  # n/2 -> n
    if mutate == "n1":
        n1 = n  # (n-1) -> n in G and H
    om = dtype(2 * np.pi) / dtype(Delta)
    Dm = dmat(M, dtype)
    x0 = dtype(nd["x"])
    lam = dtype(lam)
    z = lambda: np.zeros((K + 2, M), dtype)  # noqa: E731
    p, m, a, c = z(), z(), z(), z()
    p[0], m[0], a[0], c[0] = (np.asarray(nd[q], dtype) for q in ("p", "m", "a", "c"))
    a2, q2, g, h, pth, mth, ww, vv = (z() for _ in range(8))
    for k in range(K):
        a2[k] = cs(a, a, k)
        q2[k] = cs(p, p, k) + cs(m, m, k)
        g[k] = (cs(c, a2, k) - c[k]) * n1
        h[k] = cs(a, q2, k) + (a[k] - cs(a, a2, k)) * n1
        pth[k] = om * (Dm @ p[k])
        mth[k] = om * (Dm @ m[k])
        xp = x0 * pth[k] + (lam * pth[k - 1] if k > 0 else 0.0)
        xm = x0 * mth[k] + (lam * mth[k - 1] if k > 0 else 0.0)
        if mutate == "theta":
            xp = x0 * pth[k]
            xm = x0 * mth[k]
        cp = cs(c, p, k)
        cm = cs(c, m, k)
        cpm = cp + cm
        rp = ((cs(g, p, k) - xp) - cp) + nh * cpm
        rm = ((cm - xm) - cs(g, m, k)) - nh * cpm
        r = lam / x0 / (k + 1)
        c[k + 1] = (g[k] - k * c[k]) * r
        a[k + 1] = ((h[k] * (1.0 if mutate == "a" else 0.5)) - k * a[k]) * r
        xc = x0 * c[k] + (lam * c[k - 1] if k > 0 else 0.0)
        x2 = (x0 * x0, 2 * x0 * lam, lam * lam)
        ww[k] = (x2[k] if k <= 2 else 0.0) - xc
        vv[k] = (x2[k] if k <= 2 else 0.0) + xc
        if k >= 1 and mutate != "W":
            idx = np.arange(1, k + 1)
            sp = np.einsum("j,jm,jm->m", (k + 1 - idx).astype(dtype), ww[idx], p[k + 1 - idx])
            sm = np.einsum("j,jm,jm->m", (k + 1 - idx).astype(dtype), vv[idx], m[k + 1 - idx])
        else:
            sp = sm = 0.0
        p[k + 1] = (lam * rp - sp) / (ww[0] * (k + 1))
        m[k + 1] = (lam * rm - sm) / (vv[0] * (k + 1))
    return p[:K + 1], m[:K + 1], a[:K + 1], c[:K + 1]


def horner(Y, t):
    """sum_k Y[k] t^k (Y (K+1, ...), t scalar, real or complex)"""
    s = np.zeros(Y.shape[1:], np.result_type(Y.dtype, np.asarray(t).dtype))
    for k in range(Y.shape[0] - 1, -1, -1):
        s = s * t + Y[k]
    return s


def step(D, Delta, nd, h, kt, mutate="", dtype=np.float64):
    """one hp Taylor step of order kt from the node dict nd to x0 + h (lam = h: the sum is at s = 1)"""
    P = coeffs(D, Delta, nd, kt, abs(h), mutate, dtype)
    sgn = 1.0 if h > 0 else -1.0
    return [horner(Y, sgn) for Y in P]


def norms(P):
    """sup norm over theta of each order, per field: four arrays of length K+1"""
    return [np.max(np.abs(Y), axis=1) for Y in P]


def radii(P, K=None, fracs=(1 / 3, 1 / 2, 2 / 3)):
    """Domb-Sykes and LS3 radii in scaled units, per field and for the sup over the four fields; windows' spread"""
    K = P[0].shape[0] - 1 if K is None else K
    Ns = [np.max(np.abs(Y[:K + 1]), axis=1) for Y in P]
    Ns.append(np.max(np.vstack(Ns), axis=0))
    names = ["p", "m", "a", "c", "all"]
    out = {}
    for nm, N in zip(names, Ns):
        est = L.est_radius(N, K // 2)
        w = [e["ds"] for e in L.windows(N, fracs)]
        out[nm] = dict(ds=est["ds"], ls3=est["ls3"], last=est["last"], g_ds=est["g_ds"], windows=w)
    return out


# ------------------------------------------------------------------------------------------------ direction


def sign_fraction(Y, klo, khi, ncols=8):
    """fraction of consecutive orders in [klo, khi] at which the sign flips, at the ncols columns of Y (K+1, M) with the
    largest terms in the window. Real singularity on the positive axis: 0; negative axis: 1; at +-i: 0.5."""
    w = Y[klo:khi + 1]
    cols = np.argsort(-np.max(np.abs(w), axis=0))[:ncols]
    fr = []
    for j in cols:
        s = np.sign(w[:, j])
        fr.append(float(np.mean(s[1:] != s[:-1])))
    return float(np.median(fr)), fr


def prony2(Ys, klo, khi, ncols=8, sign=1.0):
    """Two-term recurrence y_{k+1} = a y_k - b y_{k-1}, least squares over orders klo..khi and the ncols largest columns.
    Poles of the generating function at t = 1/z, z the roots of z^2 - a z + b: a conjugate pair z = r e^{+-i phi} puts the
    singularities at R e^{-+i phi}, R = 1/r = b^(-1/2); real roots: singularities on the real axis. Returns R, phi (rad; 0 for
    the positive axis, pi for the negative axis), and the relative misfit. `sign` -1 is the control (a -> -a)."""
    Y = np.hstack(Ys) if isinstance(Ys, (list, tuple)) else Ys
    w = Y[klo - 1:khi + 2]
    cols = np.argsort(-np.max(np.abs(w), axis=0))[:ncols]
    w = w[:, cols]
    w = w / np.max(np.abs(w), axis=0)
    A = np.vstack([w[1:-1].ravel(), -w[:-2].ravel()]).T
    y = w[2:].ravel()
    (a, b), res, *_ = np.linalg.lstsq(A, y, rcond=None)
    a *= sign
    mis = float(np.linalg.norm(A @ np.array([a * sign, b]) - y) / np.linalg.norm(y))
    disc = a * a - 4 * b
    if b > 0 and disc < 0:
        R = b ** -0.5
        phi = float(np.arccos(a / (2 * np.sqrt(b))))
        return dict(R=R, phi=phi, kind="pair", a=a, b=b, misfit=mis)
    roots = np.roots([1, -a, b])
    z = roots[np.argmax(np.abs(roots))]
    return dict(R=float(1 / abs(z)), phi=float(0.0 if z.real > 0 else np.pi), kind="real", a=a, b=b, misfit=mis)


# ------------------------------------------------------------------------------------------------ harmonics and complex theta


def harmonics(Y, even):
    """Fourier coefficients (h = -M..M-1 order of np.fft) of each row of Y (K+1, M) on the half grid: f(theta) = sum_h F_h e^{ih theta},
    theta_j = pi j / M. Odd fields (antiperiodic) extend as [f, -f], even as [f, f]."""
    full = np.concatenate([Y, Y if even else -Y], axis=1)
    return np.fft.fft(full, axis=1) / full.shape[1], np.fft.fftfreq(full.shape[1], 1.0 / full.shape[1])


def eval_theta(Fh, freq, theta):
    """sum_h F_h e^{i h theta} for complex theta (array)"""
    E = np.exp(1j * np.outer(np.atleast_1d(theta), freq))
    return E @ Fh


def decay_rate(Fh, freq, j0=None, j1=None, floor=1e-13):
    """slope beta of -ln|F_h| against h over the harmonics that lie above floor * max (envelope of the positive h)"""
    h = freq[(freq > 0)]
    amp = np.abs(Fh[(freq > 0)]) + np.abs(Fh[(freq < 0)][::-1][:len(h)] if False else 0)
    amp = np.abs(Fh)[np.argsort(freq)]
    fr = np.sort(freq)
    pos = fr > 0
    hh, aa = fr[pos], amp[pos]
    if aa.max() <= 0:
        return np.nan
    ok = aa > floor * aa.max()
    # take the envelope over blocks of 8 harmonics, then fit the stretch between 10% and 60% of the usable range
    hh, aa = hh[ok], aa[ok]
    if len(hh) < 12:
        return np.nan
    lo, hi = int(0.1 * hh.max()), int(0.6 * hh.max()) if j1 is None else j1
    lo = lo if j0 is None else j0
    sel = (hh >= lo) & (hh <= hi)
    if sel.sum() < 6:
        return np.nan
    nb = max(1, sel.sum() // 12)
    xs, ys = [], []
    for i in range(0, sel.sum() - nb + 1, nb):
        xs.append(hh[sel][i:i + nb].mean())
        ys.append(np.log(aa[sel][i:i + nb].max()))
    s = np.polyfit(xs, ys, 1)
    return float(-s[0])
