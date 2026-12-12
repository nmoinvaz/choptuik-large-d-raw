"""resample_z (method exact) and its helpers, lines 387-455 of hp/python/hpkernel/driver.py at main cb6c9ab96, verbatim.
resample_z_numpy is not needed. The venv-1153 kernel predates the exact method."""
import functools
import operator

import mpmath as mp
import numpy as np


_RS_BITS = 256  # fixed-point bits of resample_z's cosine table, against f64's 53
_RS_MUT = 0  # the controls of resample_check.py: 1 table entries off, 2 Nyquist weight, 3 top harmonic dropped, 4 parities swapped


@functools.lru_cache(maxsize=None)
def _resample_kernel(M_old, M_new, odd, mut=0):
    """rows[n][m] = sum over the harmonics k of the block's parity (odd or even k) of w_k round(2^_RS_BITS cos(2 pi k d / N)),
    d = n M_old - m M_new, N = 2 M_old M_new, w_k the weights of the trigonometric sum (1 at k = 0 and M_old, else 2); and
    eh, the bound of the error of an entry in the same unit (one per table entry, which is rounded from a cos at 64 more bits)."""
    N = 2 * M_old * M_new
    ks = [(k, 1 if k == 0 or (k == M_old and mut != 2) else 2) for k in range(int(odd != (mut == 4)), min(M_old, M_new) + 1, 2)]
    if mut == 3:
        ks = ks[:-1]
    tab = {}

    def cint(q):
        q = min(q % N, N - q % N)
        if q not in tab:
            tab[q] = int(mp.nint(mp.ldexp(mp.cospi(mp.mpf(2 * q) / N), _RS_BITS))) + ((1 << _RS_BITS - 48) if mut == 1 and q % 3 == 0 else 0)
        return tab[q]

    Hd, rows = {}, []
    with mp.workprec(_RS_BITS + 64):
        for n in range(M_new):
            row = []
            for m in range(M_old):
                d = (n * M_old - m * M_new) % N
                d = min(d, N - d)
                if d not in Hd:
                    Hd[d] = sum(w * cint(k * d) for k, w in ks)
                row.append(Hd[d])
            rows.append(row)
    return rows, sum(w for _, w in ks)


def _resample_sums(f, M_old, M_new, odd):
    """One field block, f the M_old samples (f64) of a function with f(tau + pi) = +-f(tau) (odd: -): integers A_n and D with
    the resampled value y_n = A_n / D, and e, the bound of |A_n - D y_n|. y_n = (1/M_old) sum_m f_m sum_k w_k cos(k (tau_n -
    tau_m)), over the k of the block's parity: the full-circle trigonometric interpolation of numpy's rfft path with the
    two halves of the circle folded together. The f_m are exact dyadic rationals, so the sums are exact integers."""
    rows, eh = _resample_kernel(M_old, M_new, odd, _RS_MUT)
    ratios = [float(v).as_integer_ratio() for v in f]
    e = [d.bit_length() - 1 for _, d in ratios]
    s = max(e)
    fi = [a << (s - x) for (a, _), x in zip(ratios, e)]
    return [sum(map(operator.mul, fi, row)) for row in rows], M_old << (s + _RS_BITS), eh * sum(map(abs, fi))


def resample_z(zh, M_old, M_new, K, method="exact"):
    """Change the tau grid: every field block resampled (trigonometric interpolation of the f64 values zh, lo parts
    dropped). "exact": each value is the exact interpolation of zh, rounded once to f64, from integer arithmetic and a
    cosine table of mpmath (no FFT, no libm), so the same bits on every platform; "numpy": numpy's rfft and exp, whose
    last bits depend on the platform."""
    if method == "numpy":
        return resample_z_numpy(zh, M_old, M_new, K)
    if method != "exact":
        raise ValueError(f"resample_z: method must be 'exact' or 'numpy', not {method!r}")
    zh = np.asarray(zh, dtype=np.float64)
    if not np.isfinite(zh).all():
        raise ValueError("resample_z: the state is not finite")
    M_old, M_new = int(M_old), int(M_new)
    parity = ["odd", "even"] + ["odd", "odd", "even", "even"] * K + ["odd", "even"]
    out = []
    for j in range(4 * (K + 1)):
        A, D, _ = _resample_sums(zh[j * M_old:(j + 1) * M_old], M_old, M_new, parity[j] == "odd")
        out.append(np.array([a / D for a in A]))
    zn = np.concatenate(out + [zh[-1:]])
    return zn, np.zeros_like(zn)



def resample_z_numpy(*a, **k):
    raise NotImplementedError
