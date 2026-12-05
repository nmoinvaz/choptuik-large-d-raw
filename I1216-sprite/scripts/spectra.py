#!/usr/bin/env python3
"""Envelope of the tau spectrum of stored hp states (read-only data; run with python -I).
usage: spectra.py OUT.csv STATE.npz [STATE.npz ...]
Layout: z = [p1 (M), c0 (M), 21 nodes x [p m a c] (4M each), m_h a_h (2M), Delta], fields on theta_j = pi j / M;
p, m, p1 odd (antiperiodic over pi), a, c, c0 even. Long-double DFT of zh + zl."""
import sys, json, csv
import numpy as np

NODES_USED = [0.02, 0.05, 0.1, 0.16, 0.23]

def dft_ld(f, odd):
    M = f.size
    j = np.arange(M, dtype=np.longdouble)
    k = np.arange(M, dtype=np.longdouble)
    tw = np.exp(-1j * np.pi * j / M) if odd else np.ones(M, dtype=np.clongdouble)
    g = f.astype(np.longdouble) * tw
    W = np.exp(-2j * np.pi * np.outer(k, j) / M)
    return W @ g / M

def load(path):
    d = np.load(path, allow_pickle=False)
    meta = json.loads(str(d['meta']))
    z = d['zh'].astype(np.longdouble) + d['zl'].astype(np.longdouble)
    return meta, z

def envelope(meta, z, nodes_used=NODES_USED):
    M = meta['M']; nodes = meta['nodes']
    series = []
    for x in nodes_used:
        b = min(range(len(nodes)), key=lambda i: abs(nodes[i] - x))
        base = 2 * M + 4 * M * b
        for fi, (name, odd) in enumerate([('p', True), ('m', True), ('a', False), ('c', False)]):
            f = z[base + fi * M: base + (fi + 1) * M]
            series.append((f"{name}@{nodes[b]}", f, odd))
    out = np.zeros(M // 2, dtype=np.longdouble)
    for name, f, odd in series:
        # plain DFT of the antiperiodic series after the twist gives modes k; its negative-frequency half mirrors for real data
        c = np.abs(dft_ld(f - (f.mean() if not odd else 0), odd))
        c = c[:M // 2]
        # a and c carry a constant offset that is not part of the decay
        c = c / c[1:].max()
        out = np.maximum(out, c)
    return out

def fit_rate(E, lo=1e-3, hi=1e-15, kmin=8):
    k = np.arange(E.size)
    ok = (E > hi) & (E < lo) & (k >= kmin)
    if ok.sum() < 8:
        return None
    A = np.vstack([np.ones(ok.sum()), k[ok]]).T
    y = np.log(E[ok].astype(float))
    coef, *_ = np.linalg.lstsq(A, y, rcond=None)
    res = y - A @ coef
    return float(-coef[1]), float(coef[0]), int(ok.sum()), float(res.std())

if __name__ == '__main__':
    outp, *paths = sys.argv[1:]
    rows = []
    for p in paths:
        meta, z = load(p)
        E = envelope(meta, z)
        r = fit_rate(E)
        rows.append(dict(file=p.split('/')[-1], D=meta['D'], M=meta['M'], rate=r[0] if r else None,
                         ln_amp=r[1] if r else None, npts=r[2] if r else None, resid=r[3] if r else None,
                         E40=float(E[40]), E80=float(E[80]), E120=float(E[120]) if E.size > 120 else None,
                         E160=float(E[160]) if E.size > 160 else None, Emin=float(E.min())))
        print(rows[-1])
    with open(outp, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
