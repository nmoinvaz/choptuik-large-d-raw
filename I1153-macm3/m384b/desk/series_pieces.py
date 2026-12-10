"""#1153 H5: the centre series' pieces of the M 384 seed against the M 320 state at the theta points they share (seed k = 6m <-> M 320 j = 5m).
Pieces follow hp/src/model.rs centre_series (all pointwise in theta except D p_(k-1), D m_(k-1)); recomputed in f64 from the kernel's
own series coefficients (Solver.series, scaled), and checked against them (control C0b) and against the stored residual (C0).
Usage: series_pieces.py (from I1153-macm3/m384b); no solve."""
import json, os, sys
import numpy as np

HP = os.path.expanduser("~/Source/choptuik-i1153m3b/hp")
sys.path.insert(0, HP + "/i1153")
import pilot  # noqa: E402
from hpkernel.driver import load  # noqa: E402

RAW = os.path.expanduser("~/Source/choptuik-large-d-raw-i1153")
DH = os.path.expanduser("~/Source/choptuik-large-d-raw-push") + "/I1153-dh610/"
MS, MR = 384, 320
KS, JR = np.arange(0, MS, 6), np.arange(0, MR, 5)
SH = {12: 2, 18: 3, 24: 4}  # seed idx -> position in KS
THR = 1e-13
NAMES = ["dp", "dm", "dpD", "dmD", "r3", "r4", "numP", "numM", "p", "m", "q2", "a2pre", "s", "t3", "a", "c"]
CASES = {3.028: ("lift3028/seed384_D3.0280.npz", DH + "march/mq_D3.0280_M320.npz", "lift3028/S3seed_D3.0280_M384_F.npz", "lift3028/S1src_D3.0280_M320_F.npz"),
         3.020: ("../rn/seed384_from320_D3.0200.npz", DH + "march/mqf_D3.0200_M320.npz", "diag3020/diag384w16_D3.0200_M384_F.npz", None),
         3.016: ("seeds/seed384_from320_D3.0160.npz", DH + "m317/D3.016/m317_D3.0160_M320.npz", "diag3016/diag384w4_D3.0160_M384_F.npz", "blk320_3016/blk320_D3.0160_M320_F.npz"),
         3.0155: ("seedjumps/seed384_D3.0155.npz", DH + "m317/D3.0155/m317_D3.0155_M320.npz", "seedjumps/sj_D3.0155_M384_F.npz", None)}


def load_state(path):
    zh, zl, meta, _, _ = pilot.start_state(*load(path))
    return np.asarray(zh, float), np.asarray(zl, float), meta


def solver(meta):
    M, D = int(meta["M"]), float(meta["D"])
    kf, mn = meta.get("kfreeze"), meta.get("match_node")
    return pilot.make_solver(D, M, nodes=list(meta["nodes"]), kt=int(meta.get("kt", 36)), kc=int(meta.get("kc", meta.get("kcs", 60))),
                             ks=int(meta.get("ks", 100)), threads=4, kfreeze=None if kf is None else int(kf),
                             match_node=None if mn is None else int(mn))


def series(zh, zl, meta, s=None):
    M = int(meta["M"]); s = s or solver(meta)
    h, l = s.series(np.ascontiguousarray(zh), np.ascontiguousarray(zl), 0, True)
    return np.asarray(h).reshape(-1, 4, M), np.asarray(l).reshape(-1, 4, M), s.series_scale(0)


_DM = {}


def dmat(M):
    """the kernel's folded d/dtheta for fields antiperiodic under theta -> theta + pi on the half grid theta_j = pi j / M
    (hpkernel.driver.dmat_odd, double-double hi + lo summed in f64)"""
    if M not in _DM:
        from hpkernel.driver import dmat_odd
        hi, lo = dmat_odd(M)
        _DM[M] = np.asarray(hi, float) + np.asarray(lo, float)
    return _DM[M]


def pieces(P, Mm, A, C, omega, sig, n, Dm):
    """the pieces of centre_series per order, from the final coefficient arrays (each (kc+1, M), scaled)"""
    K, M = P.shape
    out = {nm: np.zeros((K, M)) for nm in NAMES}
    nh, n1 = n / 2, n - 1
    a2 = np.zeros((K, M))
    a2[0] = 1.0
    for k in range(1, K):
        a2[k] = sum(A[i] * A[k - i] for i in range(k + 1))
    q2 = np.zeros((K, M))
    for k in range(2, K):
        q2[k] = sum(P[i] * P[k - i] + Mm[i] * Mm[k - i] for i in range(1, k))
        out["q2"][k] = q2[k]
        out["a2pre"][k] = sum(A[i] * A[k - i] for i in range(1, k))
        out["s"][k] = sum(A[i] * q2[k - i] for i in range(0, k))
        out["t3"][k] = sum(A[i] * a2[k - i] for i in range(0, k + 1)) - A[k] * a2[0] + out["a2pre"][k] * 0
        # the code's cs(aa, a2, k) runs with aa[k] = 0 and a2[k] already the pre-value: term i = 0 is a2pre_k, terms 1..k-1 final a2
        out["t3"][k] = a2[0] * out["a2pre"][k] + sum(A[i] * a2[k - i] for i in range(1, k))
        out["a"][k] = (out["s"][k] * 0.5 - out["t3"][k] * (n1 * 0.5)) / (k + n1)
        out["c"][k] = n1 / k * sum(C[i] * a2[k - i] for i in range(0, k))
        kf = float(k)
        s1p = sum((k - i) * C[i] * P[k - i] for i in range(1, k))
        s1m = sum((k - i) * C[i] * Mm[k - i] for i in range(1, k))
        xpx = P[k - 1] * (kf - 1.0) * sig - s1p
        xmx = Mm[k - 1] * (kf - 1.0) * sig + s1m
        xcxp = sum(j * C[j] * P[k - j] for j in range(1, k + 1))
        xcxm = sum(j * C[j] * Mm[k - j] for j in range(1, k + 1))
        cp = sum(C[i] * P[k - i] for i in range(1, k + 1)); cm = sum(C[i] * Mm[k - i] for i in range(1, k + 1))
        cpm = cp + cm
        mu11, mu12, mu21, mu22 = 1.0 - kf - nh, -nh, nh, kf - 1.0 + nh
        idel = 1.0 / (-((kf - 1.0) * (kf - 1.0 + n)))
        # the kernel's p_k, m_k give the numerators; the 2x2 system gives r3, r4, hence the folded D terms
        nP, nM = P[k] * C[0] / idel, Mm[k] * C[0] / idel
        det = mu22 * mu11 - mu12 * mu21
        r3 = (-nP * mu11 - mu12 * nM) / det
        r4 = (-mu22 * nM - mu21 * nP) / det
        dp = (r3 + cpm * nh - cp) + xcxp - xpx
        dm = (r4 - cpm * nh + cm) - xcxm - xmx
        out["dp"][k], out["dm"][k] = dp, dm
        if Dm is not None:
            out["dpD"][k] = omega * sig * (Dm @ P[k - 1]); out["dmD"][k] = omega * sig * (Dm @ Mm[k - 1])
        out["r3"][k], out["r4"][k] = r3, r4
        out["numP"][k] = r4 * mu12 - r3 * mu22
        out["numM"][k] = r3 * mu21 - r4 * mu11
        out["p"][k] = out["numP"][k] / C[0] * idel
        out["m"][k] = out["numM"][k] / C[0] * idel
    return out


def sums(S, x):
    v = np.zeros(S.shape[1:])
    for k in range(S.shape[0] - 1, -1, -1):
        v = v * x + S[k]
    return v


def prep(zh, zl, meta, s=None):
    M = int(meta["M"]); D = float(meta["D"])
    h, l, sig = series(zh, zl, meta, s)
    S = h + l
    omega = 2 * np.pi / float(zh[-1] + zl[-1])
    pc = pieces(S[:, 0], S[:, 1], S[:, 2], S[:, 3], omega, sig, D - 2.0, dmat(M))
    return dict(M=M, h=h, l=l, S=S, sig=sig, omega=omega, pc=pc, x0=meta["nodes"][0] / sig, c0=S[0, 3])


def control_c0b(r, tag):
    """the recomputed pieces rebuild a_k, c_k, p_k, m_k of the kernel's series"""
    S, pc = r["S"], r["pc"]
    worst = {}
    for nm, f in (("a", 2), ("c", 3), ("p", 0), ("m", 1)):
        for k in range(2, S.shape[0]):
            ref = S[k, f]; sc = np.abs(ref).max()
            if sc > 0:
                worst[nm] = max(worst.get(nm, 0.0), float(np.abs(pc[nm][k] - ref).max() / sc))
    for nm, ref in (("dp", "dpD"), ("dm", "dmD")):
        for k in range(2, min(S.shape[0], 12)):
            sc = np.abs(pc[ref][k]).max()
            if sc > 0:
                worst[nm + "_vs_denseD"] = max(worst.get(nm + "_vs_denseD", 0.0), float(np.abs(pc[nm][k] - pc[ref][k]).max() / sc))
    ok = all(v < 1e-9 for v in worst.values())
    print(f"C0b {tag}: pieces rebuild the kernel's series, max relative error " + ", ".join(f"{k} {v:.1e}" for k, v in worst.items()) + (" PASS" if ok else " FAIL"))
    return ok


def control_c0(r, zh, zl, Fnpz, tag):
    """series sum at x0 minus node 0 equals the stored residual's centre block"""
    M = r["M"]
    st = sums(r["S"], r["x0"]) - (zh[2 * M:6 * M] + zl[2 * M:6 * M]).reshape(4, M)
    z = np.load(Fnpz); F = (z["Fh"] + z["Fl"])[:4 * M].reshape(4, M)
    d = float(np.abs(st - F).max()); ok = d < 1e-12
    print(f"C0 {tag}: Horner(series) - node 0 against stored F centre block, max |diff| {d:.2e} (max |F| {np.abs(F).max():.2e}) " + ("PASS" if ok else "FAIL"))
    return ok, st


def compare(rs, rr):
    """seed vs M 320 at the shared points: per piece the first order where relative difference > THR; returns dict"""
    res = {}
    for nm in [x for x in NAMES if x not in ("dpD", "dmD")]:
        for k in range(2, rs["S"].shape[0]):
            a, b = rs["pc"][nm][k][KS], rr["pc"][nm][k][JR]
            sc = max(np.abs(b).max(), np.abs(a).max())
            if sc > 0 and np.abs(a - b).max() / sc > THR:
                res[nm] = (k, float(np.abs(a - b).max() / sc))
                break
    return res


if __name__ == "__main__":
    ok_all = True
    print("planted dmat control (kernel dmat_odd): D of sin(3 theta) is 3 cos(3 theta) to", end=" ")
    th = np.pi * np.arange(MS) / MS
    e = np.abs(dmat(MS) @ np.sin(3 * th) - 3 * np.cos(3 * th)).max(); print(f"{e:.1e}"); assert e < 1e-11
    out = {}
    for D, (sp, rp, Fs, Fr) in CASES.items():
        zs, ls, ms = load_state(sp); zr, lr, mr = load_state(rp)
        rs = prep(zs, ls, ms)
        # the seed is resampled from the hi parts only (resample_z drops lo): the M 320 reference is its hi parts, so both carry the same content
        rr = prep(zr, 0 * lr, mr)
        rs['node0'] = (zs + ls)[2 * 384:6 * 384].reshape(4, 384); rr['node0'] = zr[2 * 320:6 * 320].reshape(4, 320)
        ok_all &= control_c0b(rs, f"{D} seed") and control_c0b(rr, f"{D} M320")
        ok1, _ = control_c0(rs, zs, ls, Fs, f"{D} seed"); ok_all &= ok1
        if Fr:
            ok2, _ = control_c0(prep(zr, lr, mr), zr, lr, Fr, f"{D} M320 (full state, with its lo parts)"); ok_all &= ok2
        out[D] = (rs, rr, zs, ls, ms, zr, lr, mr)
    np.save("desk/series_pieces_ok.npy", np.array([ok_all]))
    if not ok_all:
        print("A CONTROL FAILED: stop")
        sys.exit(2)
    import pickle
    pickle.dump({D: (v[0], v[1]) for D, v in out.items()}, open("desk/series_pieces_state.pkl", "wb"))
