"""#1230 step 1: V, the 24 near-null right singular vectors of #1129's K at D 1000, and their harmonic content.

  ~/venv-i1157/bin/python -I v_basis.py --planted=DIR --nmax=24 --ritz_k=28 --out=V_D1000.json

Same computation as freeze.py's chord runs (kmats, ritz, frozen with bar 1.144e-25) on s2/K_D1000.npz. Saves sigma (the
ritz_k smallest), V (n vectors of 289 entries, 150 digits), w = V[:, Delta], and for each vector the squared share of
each block (p1, c0, p, m, c, m_h, Delta) and, within a block, of each harmonic (null_harm.basis, the half grid
theta_j = pi j / M). Checks (the numbers of #1129's n 24 run): n 24, sigma_24 5.2229e-28, sigma_25 2.5053e-23,
|V^T e_D|^2 1.445e-9, gain_P 2.334e20; V orthonormal to 1e-60; K V small (|K v_i| = sigma_i to 1e-3 relative).
"""
import json
import os
import sys
import time

import numpy as np


def arg(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


PLANTED = os.path.abspath(arg("planted", ""))
sys.path.insert(0, PLANTED)
import flint  # noqa: E402
from flint import ctx  # noqa: E402
from mpmath import mp, mpf  # noqa: E402
import planted_s2 as q  # noqa: E402
import freeze as fz  # noqa: E402
import null_harm as nh  # noqa: E402

BAR = float(arg("bar", "1.144e-25"))
M = 48
L = 6 * M + 1
BLOCKS = (("p1", nh.ODD), ("c0", nh.EVEN), ("p", nh.ODD), ("m", nh.ODD), ("c", nh.EVEN), ("mh", nh.ODD))


def main():
    t0 = time.time()
    kpath = os.path.join(PLANTED, "s2", "K_D1000.npz")
    print(f"v_basis start {q.utc()} UTC; python-flint {flint.__version__}; K {kpath}; kernel {q.kernel_report()}", flush=True)
    K, Ki, gain = fz.kmats(np.load(kpath), L)
    sv = fz.ritz(Ki, L, k=fz.RITZ_K)
    print("ritz: sigma " + ", ".join(f"{float(s):.4e}" for s, _ in sv) + f"; {time.time() - t0:.0f} s", flush=True)
    Va, Ua, w, info = fz.frozen(K, Ki, L, sv, BAR)
    n = info["n"]
    print(f"frozen: {info}", flush=True)
    bad = []
    ok = (n == 24 and abs(info["sigma_n"] / 5.2229e-28 - 1) < 1e-4 and abs(info["sigma_n1"] / 2.5053e-23 - 1) < 1e-4
          and abs(info["vDelta2"] / 1.445e-9 - 1) < 1e-3 and abs(info["gainP"] / 2.334e20 - 1) < 1e-3)
    if not ok:
        bad.append("n/sigma/vDelta2/gainP differ from #1129's n 24 run")
    mp.dps = 150
    V = [[fz.mpm(Va[i, c]) for i in range(L)] for c in range(n)]
    G = max(abs(float(mp.fsum(x * y for x, y in zip(V[a], V[c])) - (1 if a == c else 0))) for a in range(n) for c in range(n))
    print(f"V orthonormality max|V^T V - I| {G:.2e}", flush=True)
    if G > 1e-60:
        bad.append("V not orthonormal to 1e-60")
    KV = K * Va
    rel = [float(mp.sqrt(mp.fsum(fz.mpm(KV[i, c]) ** 2 for i in range(L)))) / float(sv[c][0]) for c in range(n)]
    print(f"|K v_i| / sigma_i: min {min(rel):.4f} max {max(rel):.4f}", flush=True)
    if not all(abs(r - 1) < 1e-3 for r in rel):
        bad.append("|K v_i| != sigma_i")
    Vf = np.array([[float(x) for x in v] for v in V])  # (n, L) doubles, for the shares only
    tr = {nm: nh.basis(M, par) for nm, par in BLOCKS}
    shares = []
    for c in range(n):
        v = Vf[c]
        tot = float(v @ v)
        row = {"block": {}, "harm": {}}
        for b_i, (nm, par) in enumerate(BLOCKS):
            seg = v[b_i * M:(b_i + 1) * M]
            row["block"][nm] = float(seg @ seg) / tot
            Q, ks = tr[nm]
            c2 = (Q.T @ seg) ** 2
            row["harm"][nm] = {int(k): float(c2[ks == k].sum()) / tot for k in np.unique(ks)}
        row["block"]["Delta"] = float(v[L - 1] ** 2) / tot
        shares.append(row)
    for c in range(n):
        top = sorted(((s, nm, k) for nm in row["harm"] for k, s in shares[c]["harm"][nm].items()), reverse=True)[:3]
        print(f"  v{c:02d} sigma {float(sv[c][0]):.3e} w {float(w[c]):+.3e} blocks " +
              " ".join(f"{nm} {shares[c]['block'][nm]:.2e}" for nm in ('p1', 'c0', 'p', 'm', 'c', 'mh', 'Delta')) +
              "; top " + ", ".join(f"{nm} k{k} {s:.2e}" for s, nm, k in top), flush=True)
    out = {"utc": q.utc(), "n": n, "bar": BAR, "info": info,
           "sigma": [mp.nstr(s, 12) for s, _ in sv],
           "V": [[mp.nstr(x, 150) for x in v] for v in V],
           "w": [mp.nstr(mpf(x), 30) for x in w], "shares": shares, "checks_failed": bad,
           "python_flint": flint.__version__}
    json.dump(out, open(arg("out", "V_D1000.json"), "w"))
    print(f"wrote {arg('out', 'V_D1000.json')}; {time.time() - t0:.0f} s; checks failed: {bad or 'none'}", flush=True)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
