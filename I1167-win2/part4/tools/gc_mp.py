"""gamma_compare's free fit lam_inf - 2 and its standard error: float64 numpy (the old path), la.lstsq on float64 columns (the new path),
and mpmath at 60 digits on exact columns, for D >= 30 and 4 to 8 powers (and the other lower limits)"""
import os
import sys

import mpmath as mp
import numpy as np

HP = "D:/choptuik-i1167/hp"
sys.path.insert(0, HP)
sys.path.insert(0, "D:/choptuik-i1167/solver/proof")
import gamma_compare as GC
import la

mp.mp.dps = 60
os.chdir(HP)
rows = GC.load_rows(["data/gamma_dd.jsonl", "data/local/gamma_dd.jsonl"])
good = GC.good_points(rows)
D = np.array(sorted(good))
lam = np.array([good[d]["lam"] for d in D])
print(f"{'lo':>3s} {'k':>2s} {'N':>3s} {'cond2(A)':>9s} | {'lam_inf-2 numpy':>16s} {'new (dd, f64 cols)':>19s} {'mpmath':>16s} | {'err numpy':>10s} {'err new':>10s} {'err mp':>10s}")
for lo in (24, 30):
    for k in (6, 7, 8):
        m = D >= lo
        n = D[m] - 2
        n0 = n.min()
        # numpy path as before
        A = np.stack([np.ones(m.sum())] + [(n0 / n) ** p for p in range(1, k + 1)], 1)
        c, *_ = np.linalg.lstsq(A, lam[m], rcond=None)
        r = lam[m] - A @ c
        s = max(np.sqrt((r ** 2).sum() / (m.sum() - k - 1)), 3e-11)
        _, sv, Vt = np.linalg.svd(A, full_matrices=False)
        err_np = s * np.sqrt(((Vt.T / sv ** 2) @ Vt)[0, 0])
        # the new path
        f = GC.fit_lam(D, lam, lo, k)
        # mpmath, exact columns (n0 / n)^p from the float64 n0 and n
        Am = mp.matrix(int(m.sum()), k + 1)
        for i in range(int(m.sum())):
            u = mp.mpf(float(n0)) / mp.mpf(float(n[i]))
            for p in range(k + 1):
                Am[i, p] = u ** p
        bm = mp.matrix([mp.mpf(float(v)) for v in lam[m]])
        x, res = mp.qr_solve(Am, bm)
        rm = bm - Am * x
        s_mp = max(mp.sqrt(sum(v ** 2 for v in rm) / (int(m.sum()) - k - 1)), mp.mpf("3e-11"))
        cov = (Am.T * Am) ** -1
        err_mp = s_mp * mp.sqrt(cov[0, 0])
        sv_mp = mp.svd_r(Am, compute_uv=False)
        cond2 = float(sv_mp[0] / sv_mp[k])
        print(f"{lo:3d} {k:2d} {int(m.sum()):3d} {cond2:9.2e} | {c[0] - 2:16.9e} {f['c'][0] - 2:19.9e} {float(x[0] - 2):16.9e} | {err_np:10.4e} {f['err']:10.4e} {float(err_mp):10.4e}")
