#!/usr/bin/env python3
"""#1153 D 3.0145 desk check (t5, 10 Dec 14:30 UTC): variants of the predicted start with the high harmonics of a_h and m_h replaced.
    ~/Source/venv-1153/bin/python3 desk_h.py make [--mutate low]   writes desk_h/<variant>.npz and the signed coefficients
    ~/Source/venv-1153/bin/python3 desk_h.py table                 reads desk_h/dh_*_F.npz (jac_diag --blocks_only) into desk_h/table.md
    ~/Source/venv-1153/bin/python3 desk_h.py selftest [--mutate low]
Variants: H0 k >= 60 held at Z1, H1 k >= 60 as 2 Z1 - Z2, H2 k >= 40 held at Z1, H3 H0 and the same on the fields of node 20.
The projector P_hi keeps the harmonics |k| >= kc of a block on the half grid theta_j = pi j / M (even blocks: FFT index n is k = 2n; odd
blocks: FFT of f e^(-i theta) has k = 2n + 1). The new block is pred + P_hi(target - pred), the difference formed in double-double.
selftest: a planted cos(80 theta) + cos(20 theta) keeps only the first (|error| < 1e-12); --mutate low keeps k < kc instead and fails."""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
NH = os.path.join(HERE, "..")
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1153-nh/hp"))
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1153-nh/hp/i1153"))
from near_null import layout  # noqa: E402
from hpkernel.driver import dd_axpy  # noqa: E402

M, K = 320, 21
MUT = sys.argv[sys.argv.index("--mutate") + 1] if "--mutate" in sys.argv else ""
S = {"pred": os.path.join(HERE, "nh3145s_D3.0145_M320.npz"), "Z1": os.path.join(NH, "D3.015/nh3150r_D3.0150_M320.npz"),
     "Z2": os.path.join(NH, "nhr_D3.0155_M320.npz"), "Z3": os.path.join(NH, "nhr_D3.0160_M320.npz")}
OUT = os.path.join(HERE, "desk_h")


def p_hi(x, parity, kc, mutate=""):
    n = np.fft.fftfreq(len(x)) * len(x)
    k = 2 * n + parity
    j = np.arange(len(x))
    ph = np.exp(-1j * np.pi * j / len(x)) if parity else 1.0
    X = np.fft.fft(x * ph)
    keep = np.abs(k) < kc if mutate == "low" else np.abs(k) >= kc
    return np.real(np.fft.ifft(X * keep) * (np.conj(ph) if parity else 1.0))


def selftest():
    th = np.pi * np.arange(M) / M
    ok = True
    for par, k1, k2 in ((0, 80, 20), (1, 81, 21)):
        x = 3e-7 * np.cos(k1 * th) + 5e-7 * np.sin(k1 * th) + 1e-3 * np.cos(k2 * th)
        y = p_hi(x, par, 60, MUT)
        err = np.abs(y - (x - 1e-3 * np.cos(k2 * th))).max()
        ok &= err < 1e-12
        print(f"parity {par}: kept k {k1}, dropped k {k2}: max error {err:.2e}")
    print("selftest", "passed" if ok else "FAILED")
    return 0 if ok else 1


def load(p):
    z = np.load(p, allow_pickle=True)
    return np.asarray(z["zh"]), np.asarray(z["zl"]), z


def coef(x, k, parity):
    th = np.pi * np.arange(len(x)) / len(x)
    return (1 if k == 0 else 2) / len(x) * np.sum(x * np.cos(k * th)), 2 / len(x) * np.sum(x * np.sin(k * th))


def blocks(names):
    return {n: (s, par) for n, s, par in layout(M, K) if n in names}


def make():
    ph, pl, zp = load(S["pred"])
    z1h, z1l, _ = load(S["Z1"])
    z2h, z2l, _ = load(S["Z2"])
    lin_h, lin_l = (np.asarray(v) for v in dd_axpy(2.0, z1h, z1l, -z2h, -z2l))  # 2 Z1 - Z2
    hh = blocks(["a_h", "m_h"])
    n20 = blocks([f"node20.{f}" for f in "pmac"])
    spec = {"H0": (60, (z1h, z1l), hh), "H1": (60, (lin_h, lin_l), hh), "H2": (40, (z1h, z1l), hh), "H3": (60, (z1h, z1l), {**hh, **n20})}
    os.makedirs(OUT, exist_ok=True)
    rep = []
    for v, (kc, (th_, tl_), bl) in spec.items():
        dh, dl = (np.asarray(x) for x in dd_axpy(-1.0, ph, pl, th_, tl_))  # target - pred
        d = dh + dl
        corr = np.zeros_like(d)
        for n, (s, par) in bl.items():
            corr[s:s + M] = p_hi(d[s:s + M], par, kc, MUT)
        nh_, nl_ = (np.asarray(x) for x in dd_axpy(1.0, corr, np.zeros_like(corr), ph, pl))
        meta = {k: zp[k] for k in zp.files if k not in ("zh", "zl")}
        np.savez(os.path.join(OUT, f"{v}.npz"), zh=nh_, zl=nl_, **meta)
        rep.append(f"{v}: kc {kc}, blocks {sorted(bl)}, max |change| {np.abs(corr).max():.3e} (a_h {np.abs(corr[hh['a_h'][0]:hh['a_h'][0] + M]).max():.3e}, "
                   f"m_h {np.abs(corr[hh['m_h'][0]:hh['m_h'][0] + M]).max():.3e}); only listed blocks differ from pred: "
                   f"{bool(np.all((nh_ + nl_ == ph + pl) | np.isin(np.arange(len(ph)), [i for s, _ in bl.values() for i in range(s, s + M)])))}")
    # signed coefficients
    lines = ["| block | k | part | D 3.0160 | 3.0155 | 3.0150 | predicted 3.0145 | parabola of the three | 2 Z1 - Z2 |", "|---|---|---|---|---|---|---|---|---|"]
    st = {t: load(S[t]) for t in ("pred", "Z1", "Z2", "Z3")}
    for n, ks in (("a_h", (78, 80)), ("m_h", (79, 81)), ("node20.a", (78, 80))):
        s, par = blocks([n])[n]
        for k in ks:
            c = {t: coef(st[t][0][s:s + M] + st[t][1][s:s + M], k, par) for t in st}
            for i, part in enumerate(("cos", "sin")):
                v3, v2, v1, vp = (c[t][i] for t in ("Z3", "Z2", "Z1", "pred"))
                lines.append(f"| {n} | {k} | {part} | {v3:+.4e} | {v2:+.4e} | {v1:+.4e} | {vp:+.4e} | {3 * v1 - 3 * v2 + v3:+.4e} | {2 * v1 - v2:+.4e} |")
    open(os.path.join(OUT, "signed.md"), "w").write("\n".join(lines) + "\n")
    print("\n".join(rep), "\n", "\n".join(lines), sep="\n")


def table():
    rows = ["| state | overall max abs F | horizon block 21 | largest other block | its x range | passes 1.5e-2 |", "|---|---|---|---|---|---|"]
    nodes = json.loads(str(np.load(S["pred"], allow_pickle=True)["meta"]))["nodes"]
    for v, f in (("predicted", os.path.join(HERE, "desk/db_nh3145s_D3.0145_M320_D3.0145_M320_F.npz")), *((v, os.path.join(OUT, f"dh_{v}_D3.0145_M320_F.npz")) for v in ("H0", "H1", "H2", "H3"))):
        if not os.path.exists(f):
            rows.append(f"| {v} | missing | | | | |")
            continue
        z = np.load(f)
        F = z["Fh"] + z["Fl"]
        bm = [np.abs(F[b * 4 * M:(b + 1) * 4 * M]).max() for b in range(K + 1)]
        o = max(range(K), key=lambda b: bm[b])
        xr = f"(0, {nodes[0]:.3g}]" if o == 0 else f"[{nodes[o - 1]:.3g}, {nodes[o]:.3g}]"
        mx = max(max(bm), abs(F[-1]))
        rows.append(f"| {v} | {mx:.4e} | {bm[K]:.4e} | {bm[o]:.4e} (block {o}) | {xr} | {'yes' if mx < 1.5e-2 else 'no'} |")
    open(os.path.join(OUT, "table.md"), "w").write("\n".join(rows) + "\n")
    print("\n".join(rows))


if __name__ == "__main__":
    cmd = sys.argv[1]
    sys.exit(selftest() if cmd == "selftest" else (make() or 0) if cmd == "make" else (table() or 0))
