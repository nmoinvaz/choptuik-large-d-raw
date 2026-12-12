"""Does |F| of a pilot state move with the rounding of the chart's h, h' (pilot.tilt_chart builds them with numpy's FFT)?
    PYTHONPATH=SITE python h_variants.py HPDIR STATE.npz OUT.json [--threads N]
Reads |F| of the tilted block (the segment ending at the valley's upper node) and of everything else, with h, h' from:
numpy's FFT (the default), scipy's FFT, a direct DFT summed in float64, the exact spectral integral rounded once
(mpmath, 50 digits), and the default's h, h' with each entry moved by random +-1 ulp (the control: its |F| must move)."""
import json
import os
import sys

HPD = os.path.abspath(sys.argv[1])
sys.path[:0] = [HPD, os.path.join(HPD, "i1153")]
import mpmath as mp  # noqa: E402
import numpy as np  # noqa: E402
import pilot  # noqa: E402
from hpkernel.driver import load  # noqa: E402

a = sys.argv
threads = int(a[a.index("--threads") + 1]) if "--threads" in a else 4
zh, zl, meta = load(a[2])
segs_t, iv = [list(g) for g in meta["segs"]], int(meta["iv"])
M, A, kappa = int(meta["M"]), float(meta["A"]), float(meta["kappa"])
ch = pilot.Chart(zh, zl, meta, threads, A, kappa, 0, 1e-30, 0.05, segs_t, iv, print)
bl = ch.b + 1
o0, o1 = 4 * M * bl, 4 * M * (bl + 1)  # rows of the tilted segment's block (block 0 is the centre series)


def read(h, hp):
    ch.h, ch.hp = np.asarray(h, float), np.asarray(hp, float)
    ch.set(0)
    fh, fl = ch.s.residual(zh, zl)
    f = np.abs(np.asarray(fh) + np.asarray(fl))
    return dict(F=float(f.max()), F_tilted_block=float(f[o0:o1].max()), F_other=float(np.delete(f, np.arange(o0, o1)).max()))


h0, hp0 = ch.h.copy(), ch.hp.copy()
th = np.pi * np.arange(2 * M) / M
out = {"numpy_fft": read(h0, hp0)}
# scipy
import scipy.fft as sf  # noqa: E402
phi = np.exp(kappa * (np.cos(2 * (th - th[iv])) - 1))
hp_ = A * (phi - phi.mean())
k = np.fft.fftfreq(2 * M, d=1.0 / (2 * M)); k[M] = 0.0
with np.errstate(divide="ignore", invalid="ignore"):
    hs = np.real(sf.ifft(np.where(k != 0, sf.fft(hp_) / (1j * k), 0.0)))
out["scipy_fft"] = read(hs[:M], hp_[:M])
# exact: phi, its mean and the spectral integral from 50-digit arithmetic, rounded once
mp.mp.dps = 50
ph = [mp.exp(kappa * (mp.cos(2 * (mp.pi * j / M - mp.pi * iv / M)) - 1)) for j in range(2 * M)]
mean = sum(ph) / (2 * M)
hpm = [A * (p - mean) for p in ph]
kk = [int(x) for x in k]
hm = []
for j in range(M):
    s = mp.mpf(0)
    for n in range(1, M):  # real h from h' = sum_n a_n cos(n th) + b_n sin(n th); here by the DFT pair of the code
        pass
    hm.append(None)
# h by the code's formula in mpmath: h_j = Re sum_k (hk/(i k)) e^{2 pi i jk/(2M)} / (2M), hk = DFT(hp)
hk = []
for q in range(2 * M):
    hk.append(sum(hpm[j] * mp.expjpi(-mp.mpf(2) * j * q / (2 * M)) for j in range(2 * M)))
h_ex = []
for j in range(M):
    s = mp.mpf(0)
    for q in range(2 * M):
        if kk[q] != 0:
            s += mp.re(hk[q] / (1j * kk[q]) * mp.expjpi(mp.mpf(2) * j * q / (2 * M)))
    h_ex.append(s / (2 * M))
out["exact_rounded_once"] = read([float(x) for x in h_ex], [float(x) for x in hpm[:M]])
out["exact_vs_numpy_max_rel"] = dict(h=float(max(abs(float(a) - b) for a, b in zip(h_ex, h0)) / max(abs(h0))),
                                     hp=float(max(abs(float(a) - b) for a, b in zip(hpm[:M], hp0)) / max(abs(hp0))))
rng = np.random.default_rng(1)
for tag, scale in (("ulp_noise_1", 1), ("ulp_noise_2", 1)):
    nh = h0 + rng.choice([-1, 0, 1], M) * np.spacing(np.abs(h0)); nhp = hp0 + rng.choice([-1, 0, 1], M) * np.spacing(np.abs(hp0))
    out[tag] = read(nh, nhp)
out["meta"] = dict(state=os.path.basename(a[2]), M=M, block=bl, rows=[o0, o1], hpdir=HPD, rev=pilot.git_rev())
json.dump(out, open(a[3], "w"), indent=1)
print(json.dumps(out, indent=1))
