"""#1230 step 1: the 24 frozen coordinates c = V^T z of a one-node state (join_start.py's output), in mpmath.

  python3 coords.py V_D1000.json START.npz [START.npz ...] --out=coords.json [--mutate=resample]
  python3 coords.py V_D1000.json --selftest

A start has 6M + 1 unknowns: p1 [0:M], c0 [M:2M], node p, m, c [2M:5M], m_h [5M:6M], Delta (join_start.py's layout). An
M 32 start is resampled to M 48 by resolution_check.py's interpolation (every block of the half grid, odd or even about
theta = pi: the DFT of the 2M-point extension, harmonics 0..min(M_old, M_new), weight 1 at k = 0 and k = M_old, else 2),
in mpmath at 150 digits, V's layout. Each block is checked by M 32 -> 48 -> 32 returning the start to 1e-60.
c_k is the sum over the 289 entries at 150 digits; the eight parts of z are summed exactly. Output: c as 40-digit strings.
--mutate=resample takes weight 1 at every harmonic: the round trip must FAIL (exit 1).
--selftest: the resampling of a known band-limited function reproduces it at the new grid (error <= 1e-100) and the
mutation changes it.
"""
import json
import os
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 150
M48 = 48
# parity of each block of the one-node layout
PAR = ("odd", "even", "odd", "odd", "even", "odd")


def arg(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


MUT = arg("mutate", "")


def block_resample(f, M_old, M_new, par):
    """the interpolant of one block (values at theta_j = pi j / M_old) at theta_j = pi j / M_new"""
    full = list(f) + ([-x for x in f] if par == "odd" else list(f))
    N = 2 * M_old
    kmax = min(M_old, M_new)
    coef = []
    for k in range(kmax + 1):
        c = mp.mpc(0)
        for n, x in enumerate(full):
            c += x * mp.expjpi(-mp.mpf(2 * n * k) / N)
        coef.append(c / N)
    out = []
    for n in range(M_new):
        th = mp.mpf(n) / M_new  # theta / pi
        s = mp.mpf(0)
        for k, c in enumerate(coef):
            w = 1 if (k == 0 or k == M_old or MUT == "resample") else 2
            s += w * (c * mp.expjpi(k * th)).real
        out.append(s)
    return out


def resample(z, M_old, M_new):
    out = []
    for b, par in enumerate(PAR):
        out += block_resample(z[b * M_old:(b + 1) * M_old], M_old, M_new, par)
    return out + [z[6 * M_old]]


def read_state(path):
    d = np.load(path)
    meta = json.loads(str(d["meta"]))
    parts = [np.asarray(d[k], dtype=float) for k in ("zh", "zl", "z2", "z3", "z4", "z5", "z6", "z7") if k in d]
    z = [mp.fsum(mp.mpf(float(p[i])) for p in parts) for i in range(len(parts[0]))]
    return z, meta


def coords(V, z):
    return [mp.fsum(v * x for v, x in zip(row, z)) for row in V]


def selftest():
    M0, M1 = 32, 48
    bad = []
    for par, ks in (("odd", (1, 3, 9, 31)), ("even", (0, 2, 10, 32))):
        th0 = [mp.pi * j / M0 for j in range(M0)]
        th1 = [mp.pi * j / M1 for j in range(M1)]
        f = lambda t: mp.fsum(mp.cos(k * t + mp.mpf(k) / 7) / (1 + k) for k in ks)
        out = block_resample([f(t) for t in th0], M0, M1, par)
        err = max(abs(a - f(t)) for a, t in zip(out, th1))
        # k = M0 (cos only on the grid) is represented as its cosine: compare with a cosine
        if 32 in ks:
            g = lambda t: mp.fsum(mp.cos(k * t) / (1 + k) for k in ks)
            out = block_resample([g(t) for t in th0], M0, M1, par)
            err = max(abs(a - g(t)) for a, t in zip(out, th1))
        print(f"selftest {par} ks {ks}: max error {mp.nstr(err, 3)} (mutate '{MUT or '-'}')", flush=True)
        if err > mp.mpf(10) ** -100:
            bad.append((par, float(err)))
    sys.exit(1 if bad else 0)


def main():
    pos = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--selftest" in sys.argv:
        selftest()
    Vj = json.load(open(pos[0]))
    V = [[mp.mpf(s) for s in row] for row in Vj["V"]]
    out, bad = {}, []
    for p in pos[1:]:
        z, meta = read_state(p)
        M = int(meta["M"])
        assert len(z) == 6 * M + 1, (p, len(z), M)
        rt = None
        if M != M48:
            z48 = resample(z, M, M48)
            back = resample(z48, M48, M)
            rt = float(max(abs(a - b) for a, b in zip(back, z)) / max(abs(x) for x in z))
            if rt > 1e-60:
                bad.append((p, "round trip", rt))
            z = z48
        c = coords(V, z)
        out[p] = {"D": meta["D_str"], "M": M, "nodes": meta["nodes"], "kfreeze": meta.get("kfreeze"),
                  "held": meta.get("held"), "round_trip": rt, "c": [mp.nstr(x, 40) for x in c],
                  "Delta": mp.nstr(z[-1], 40)}
        print(f"{os.path.basename(p)}: D {meta['D_str']} M {M} round trip {rt}; c[0:4] " +
              " ".join(mp.nstr(x, 12) for x in c[:4]), flush=True)
    json.dump(out, open(arg("out", "coords.json"), "w"), indent=1)
    print(f"failed: {bad or 'none'}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
