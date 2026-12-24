"""centre_npz.py OUT.npz STATE... [--mutate]: the centre data of form S states for t5: per state the coefficients of
y = p - m in powers of x (orders 0..41, per odd tau harmonic), omega = 2 pi / Delta, c0 (c at the centre, on the tau grid
and per even harmonic). Checks that the harmonics rebuild the tau values (exit 1 if not); --mutate drops harmonic 1 of y
before the check and must exit 1"""
import os, sys
os.environ.update(HP_EXACT_RECIP="1", HP_EXACT_DMAT="1", HP_HORIZON_RELAXED="1", OPENBLAS_NUM_THREADS="1")
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326h/hp"))
import numpy as np
import mpmath as mp
from hpkernel.driver import make_solver
from octo_corrector import load_o
import form_s as fs
import modecount_common as mc

NORD = 42
mut = "--mutate" in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith("--")]
out, states = args[0], args[1:]
res, bad = {}, False
for path in states:
    z8, meta = load_o(path)
    M, nodes = int(meta["M"]), [float(x) for x in meta["nodes"]]
    D = float(meta["D_str"]); kc = int(meta["kc"]); kf = meta.get("kfreeze")
    with mp.workdps(60):
        Delta = mp.fsum(mp.mpf(float(q[-1])) for q in z8)
        omega = 2 * mp.pi / Delta
        tot = lambda sl: np.array([float(mp.fsum(mp.mpf(float(q[i])) for q in z8)) for i in range(sl.start, sl.stop)])
    c0 = tot(slice(M, 2 * M))
    zh, zl = (np.ascontiguousarray(v) for v in fs.form_a_dd(z8, meta))
    s = make_solver(D, M, nodes=nodes, kt=int(meta.get("kt", 36)), kc=kc, ks=int(meta["ks"]), threads=1, kfreeze=kf, horizon_alpha=0)
    C, sig = mc._series(s, zh, zl, 0)
    C = np.asarray(C)[:NORD]
    yo = C[:, 0, :] - C[:, 1, :]  # scaled orders, tau
    j = np.arange(M)
    ko = np.arange(1, M, 2)
    Wo = np.exp(-1j * np.pi * np.outer(ko, j) / M)
    yh = (2.0 / M) * np.einsum("kj,oj->ok", Wo, yo)  # orders, odd harmonics
    ke = np.arange(0, M + 1, 2)
    We = np.exp(-1j * np.pi * np.outer(ke, j) / M)
    ch = (1.0 / M) * We @ c0
    ch[1:-1] *= 2
    if mut:
        yh[:, 0] = 0
    rebuilt = np.real(np.einsum("ok,kj->oj", yh, np.conj(Wo)))
    err = np.abs(rebuilt - yo).max() / max(np.abs(yo).max(), 1e-300)
    err_c = np.abs(np.real(np.einsum("k,kj->j", ch, np.conj(We))) - c0).max() / np.abs(c0).max()
    tag = f"D{D:g}"
    res[tag + "_y_scaled_harmonics"] = yh
    res[tag + "_y_x_harmonics"] = yh / sig ** np.arange(NORD)[:, None]
    res[tag + "_y_tau"] = yo / sig ** np.arange(NORD)[:, None]
    res[tag + "_series_scaled_pmac_tau"] = np.transpose(C, (0, 1, 2))
    res[tag + "_sigma"] = sig
    res[tag + "_omega"] = float(omega)
    res[tag + "_omega_str"] = mp.nstr(omega, 30)
    res[tag + "_Delta_str"] = mp.nstr(Delta, 30)
    res[tag + "_c0_tau"] = c0
    res[tag + "_c0_harmonics"] = ch
    res[tag + "_M_kc_ks"] = np.array([M, kc, int(meta["ks"])])
    print(f"{tag}: M {M} kc {kc} sigma {sig} omega {float(omega):.15f} Delta {mp.nstr(Delta,20)} c0 [{c0.min():.6e}, {c0.max():.6e}] "
          f"rebuild y {err:.2e} c0 {err_c:.2e}  y odd orders only: {np.abs(yo[0::2]).max():.1e}/{np.abs(yo).max():.1e}", flush=True)
    if err > 1e-13 or err_c > 1e-13:
        bad = True
res["harmonics_y"] = ko
res["harmonics_c0"] = ke
res["orders"] = np.arange(NORD)
np.savez(out, **res)
sys.exit(1 if bad else 0)
