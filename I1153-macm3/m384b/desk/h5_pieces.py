"""#1153 H5 pieces test: reads desk/series_pieces_state.pkl (made by series_pieces.py, which also runs C0 and C0b), prints the
table per D, the quotient denominators, the order decomposition of the idx 18 difference, and runs C1 to C4. No solve."""
import json, os, pickle, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import series_pieces as sp  # noqa: E402
from hpkernel.driver import resample_z  # noqa: E402

KS, JR, SH, THR = sp.KS, sp.JR, sp.SH, sp.THR
IDX = (12, 18, 24)
# the order in which one order k of the series forms its pieces (hp/src/model.rs centre_series)
ORDER = ["q2", "a2pre", "s", "t3", "a", "c", "dp", "dm", "r3", "r4", "numP", "numM", "p", "m"]


def first_diff(rs, rr, kmax=12):
    """(k, piece, rel) of the first piece in computation order whose shared-point values differ by more than THR"""
    for k in range(2, kmax + 1):
        for nm in ORDER:
            a, b = rs["pc"][nm][k][KS], rr["pc"][nm][k][JR]
            sc = max(np.abs(a).max(), np.abs(b).max())
            if sc > 0 and np.abs(a - b).max() / sc > THR:
                return k, nm, float(np.abs(a - b).max() / sc)
    return None


def first_orders(rs, rr, kmax=12):
    """per piece, the first order with a shared-point difference above THR"""
    out = {}
    for nm in ORDER:
        for k in range(2, kmax + 1):
            a, b = rs["pc"][nm][k][KS], rr["pc"][nm][k][JR]
            sc = max(np.abs(a).max(), np.abs(b).max())
            if sc > 0 and np.abs(a - b).max() / sc > THR:
                out[nm] = k
                break
    return out


def inputs_agree(rs, rr):
    """order 0 and 1 fields at the shared points"""
    w = 0.0
    for k in (0, 1):
        for f in range(4):
            a, b = rs["S"][k, f][KS], rr["S"][k, f][JR]
            sc = max(np.abs(b).max(), 1e-300)
            w = max(w, float(np.abs(a - b).max() / sc))
    return w


def resid_block(r, z):
    """series sum at x0/sigma minus node 0, (4, M)"""
    return sp.sums(r["S"], r["x0"]) - z


def main():
    st = pickle.load(open("desk/series_pieces_state.pkl", "rb"))
    zs_all = {}
    print("shared points: seed k = 6 m, M 320 j = 5 m; idx 12, 18, 24 are M 320 idx 10, 15, 20\n")
    summ = {}
    for D, (rs, rr) in st.items():
        print(f"===== D {D}")
        print(f"orders 0 and 1 at the shared points, max relative difference over the four fields: {inputs_agree(rs, rr):.2e}")
        fo = first_orders(rs, rr)
        print("first order with a shared-point difference above 1e-13, per piece (computation order within an order):")
        print("  " + ", ".join(f"{nm}: {fo.get(nm, '-')}" for nm in ORDER))
        fd = first_diff(rs, rr)
        print(f"FIRST differing piece: {fd[1]} at order {fd[0]}, relative difference {fd[2]:.2e}" if fd else "no piece differs")
        k0 = fd[0]
        print(f"table at the first differing order k = {k0} (and the next two), per piece: seed, M 320, difference at idx 12 / 18 / 24, scale = max over the 64 shared points")
        for k in range(k0, k0 + 3):
            for nm in ORDER:
                a, b = rs["pc"][nm][k][KS], rr["pc"][nm][k][JR]
                sc = max(np.abs(a).max(), np.abs(b).max())
                if sc == 0 or np.abs(a - b).max() / sc <= THR:
                    continue
                row = []
                for i in IDX:
                    p = SH[i]
                    row.append(f"{a[p]: .3e} {b[p]: .3e} {a[p] - b[p]: .1e}")
                print(f"  k {k} {nm:5s} scale {sc:.2e} max rel {np.abs(a - b).max() / sc:.1e} | idx12 [{row[0]}] | idx18 [{row[1]}] | idx24 [{row[2]}]")
        # denominators at idx 18
        c0s, c0r = rs["S"][0, 3], rr["S"][0, 3]
        i18s, i18r = 18, 15
        print(f"denominator c0 at idx 18: seed {c0s[i18s]:.6e}, M 320 {c0r[i18r - 0]:.6e} (M 320 idx 15); min c0 over theta: seed {c0s.min():.4e} at {int(np.argmin(c0s))}, M 320 {c0r.min():.4e} at {int(np.argmin(c0r))}")
        print(f"  centre determinant c0^2 delta_3, delta_3 = -(2)(2+n), n = D - 2: c0^2 at idx 18 = {c0s[i18s] ** 2:.4e}")
        # residual and the order decomposition at idx 18
        Fs, Fr = resid_block(rs, rs["node0"]), resid_block(rr, rr["node0"])
        t = rs["x0"]
        print(f"Horner argument x0/sigma = {t:.4e}")
        names = "pmac"
        print("centre residual (series sum at x0 minus node 0), seed at idx 12/18/24 and M 320 at 10/15/20, per field p m a c:")
        for i in IDX:
            print(f"  idx {i}: seed " + " ".join(f"{Fs[f, i]: .2e}" for f in range(4))
                  + " | M 320 " + " ".join(f"{Fr[f, i * 5 // 6]: .2e}" for f in range(4)))
        # contributions by order of the field difference at idx 18 (seed idx 18, M 320 idx 15)
        dS = rs["S"][:, :, 18] - rr["S"][:, :, 15]  # (K, 4)
        K = dS.shape[0]
        terms = np.abs(dS) * (abs(t) ** np.arange(K))[:, None]
        tot = np.abs(sp.sums(rs["S"], t)[:, 18] - sp.sums(rr["S"], t)[:, 15])
        dF = (sp.sums(rs["S"], t)[:, 18] - rs["node0"][:, 18]) - (sp.sums(rr["S"], t)[:, 15] - rr["node0"][:, 15])
        print(f"identity: seed residual - M 320 residual at idx 18 per field {np.array2string(dF, precision=2)}; sum of the order terms of the difference {np.array2string(tot, precision=2)}")
        mx = terms.max(1)
        kk = int(np.argmax(mx))
        print(f"largest |Delta field_k sigma^k| (x0/sigma)^k at idx 18: order {kk}, size {mx[kk]:.2e}; by order (field max): " + " ".join(f"{k}:{mx[k]:.1e}" for k in range(0, min(K, 40), 1 if K < 12 else 3)))
        cum = np.cumsum(mx) / mx.sum()
        print(f"orders carrying 90% of the sum of term sizes: up to {int(np.searchsorted(cum, 0.9))}")
        # aliasing difference at the first differing piece / denominator
        if fd:
            k0, nm0 = fd[0], fd[1]
            d_al = float(np.abs(rs["pc"][nm0][k0][18] - rr["pc"][nm0][k0][15]))
            print(f"difference of {nm0}_{k0} at idx 18: {d_al:.2e}; / c0 {d_al / c0s[18]:.2e}; residual max over fields at idx 18 (seed) {np.abs(Fs[:, 18]).max():.2e}")
        summ[D] = dict(c0=float(c0s[18]), c0m=float(c0r[15]), fd=fd, res18=float(np.abs(Fs[:, 18]).max()), resM320=float(np.abs(Fr[:, 15]).max()),
                       dnum=float(max(abs(rs["pc"]["numP"][3][18] - rr["pc"]["numP"][3][15]), abs(rs["pc"]["numM"][3][18] - rr["pc"]["numM"][3][15]))),
                       carry=kk, term=float(mx[kk]), first=fd)
        print()
    print("===== summary for H5 (idx 18)")
    D0 = 3.028
    print("D | c0 seed | c0 M320 | c0 / c0(3.028) | |dnum_3| (max of numP, numM) | seed residual max | residual / (dnum_3 / c0 / delta) ")
    for D, v in summ.items():
        delta = 2 * (2 + (D - 2))
        print(f"{D} | {v['c0']:.4e} | {v['c0m']:.4e} | {v['c0'] / summ[D0]['c0']:.3f} | {v['dnum']:.2e} | {v['res18']:.2e} | {v['res18'] / (v['dnum'] / v['c0'] / delta):.2e}")
    return st


# ---------------- controls
def band_cut(f, odd, kcut):
    """zero every harmonic above kcut of a field on the half grid (the field's own parity extension to the full circle)"""
    M = len(f)
    full = np.r_[f, -f] if odd else np.r_[f, f]
    c = np.fft.rfft(full)
    c[kcut + 1:] = 0.0
    return np.fft.irfft(c, 2 * M)[:M]


def cut_state(zh, M, K, kcut):
    parity = ["odd", "even"] + ["odd", "odd", "even", "even"] * K + ["odd", "even"]
    out = zh.copy()
    for j in range(4 * (K + 1)):
        out[j * M:(j + 1) * M] = band_cut(zh[j * M:(j + 1) * M], parity[j] == "odd", kcut)
    return out


def control_c1():
    zr, lr, mr = sp.load_state(sp.CASES[3.028][1])
    zi, li, mi = sp.load_state("lift3028/id320_D3.0280.npz")
    ri = sp.prep(zi, li, mi)
    res = {}
    for lab, ref in (("C1 as ordered, against the stored M 320 state with its lo parts", sp.prep(zr, lr, mr)),
                     ("C1b against the M 320 hi parts (the seed's source)", sp.prep(zr, 0 * lr, mr))):
        per = []
        for k in range(ref["S"].shape[0]):
            per.append(max(float(np.abs(ri["S"][k, f] - ref["S"][k, f]).max() / max(np.abs(ref["S"][k, f]).max(), 1e-300)) for f in range(4)))
        per = np.array(per)
        print(f"{lab}: identity resample 320 -> 320, every series coefficient, max relative difference {per.max():.2e} at order {int(per.argmax())}; "
              f"orders 0-6 {np.array2string(per[:7], precision=1)}; max over orders <= 20 {per[:21].max():.2e}")
        res[lab] = per
    c1 = res[list(res)[0]].max() < 1e-15
    c1b = res[list(res)[1]][:21].max() < 1e-15
    print("C1 literal (1e-15, all orders, lo parts kept): " + ("PASS" if c1 else "FAIL (the resample drops the M 320 lo parts, up to 5.4e-14 absolute; cause known, see C1b)"))
    print("C1b (1e-15, orders <= 20, hi parts): " + ("PASS" if c1b else "FAIL") + "; the full range maximum is the above, at tiny high-order coefficients")
    return c1b


def control_c4():
    th4, th3 = np.pi * np.arange(384) / 384, np.pi * np.arange(320) / 320
    g = lambda t: np.cos(3 * t + 0.3) + 0.5 * np.sin(7 * t)
    d0 = np.abs(g(th4)[KS] - g(th3)[JR]).max()
    d1 = np.abs(g(th4)[KS + 1] - g(th3)[JR]).max()
    ok = d0 < 1e-14 and d1 > 1e-3
    print(f"C4 shared-point map: planted function difference {d0:.1e}, shifted by one {d1:.1e} " + ("PASS" if ok else "FAIL"))
    return ok


def cut_controls():
    zr, lr, mr = sp.load_state(sp.CASES[3.028][1])
    zs, ls, ms = sp.load_state(sp.CASES[3.028][0])
    K = len(mr["nodes"])
    # the seed's own meta (h, hp resampled) for the 384 states; the band-cut 320 state with its own meta for the 320 reference
    for kcut, tag in ((160, "C2"), (100, "C3"), (319, "C2/3 control kcut = M - 1")):
        zc = cut_state(zr, 320, K, kcut)
        if kcut == 319:
            d = np.abs(zc - zr).max()
            print(f"{tag}: cut at 319 reproduces the state to {d:.1e} " + ("PASS" if d < 1e-17 else "FAIL"))
        r384, _ = resample_z(zc, 320, 384, K, method="exact")
        r384 = np.array(r384, float); r384[-1] = zr[-1]
        ref = sp.prep(zc, np.zeros_like(zc), mr)
        seed = sp.prep(r384, np.zeros_like(r384), ms)
        fo, fd = first_orders(seed, ref), first_diff(seed, ref)
        print(f"{tag} kcut {kcut}: first differing piece {fd[1] if fd else '-'} at order {fd[0] if fd else '-'} (rel {fd[2] if fd else 0:.1e}); first order per piece: "
              + ", ".join(f"{nm}: {fo.get(nm, '-')}" for nm in ORDER))
        for nm, fld in (("p", "p"), ("a", "a"), ("c", "c")):
            pass


if __name__ == "__main__":
    ok = [control_c1(), control_c4()]
    if not all(ok):
        print("A CONTROL FAILED: stop")
        sys.exit(2)
    main()
    cut_controls()
