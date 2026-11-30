"""#1129: the null-vector diagnostic of t5's hypothesis (horizon regularity left unimposed). Criteria, written before
the runs: ../README.md, "The null-vector diagnostic".
    null_harm.py run STATE.npz OUT.npz [--k=64] [--it=4] [--kfreeze=K] [--json=OUT.json]
    null_harm.py read SUB.npz STATE.npz [--json=OUT.json]        (a sub.py output at STATE)
    null_harm.py compare A.npz B.npz                             (two outputs of run or read: principal angles)
    null_harm.py planted [--mutate=shift]
run: sub.py's computation (newton_s's octo-double LU at STATE, block power iteration on J^-1 from k random columns,
seed 1129, --it iterations; solves keep the leading double of each part), with --kfreeze the Jacobian of the same
state with that freeze instead of the state's. Then the analysis below; saves sigma, V, U, d, M, kfreeze to OUT.npz.
Analysis: unknowns p1 [0:M], c0, node p, m, c, m_h [5M:6M], Delta [6M]; rows cp, cm, cc, hp, hm, hc, phase [6M].
Each block is split by harmonic on the half grid theta_j = pi j / M by an orthonormal transform (odd blocks p1, p,
m, m_h: k = 1, 3, ..., M - 1, cos and sin; even blocks c0, c: k = 0, 2, ..., M), checked orthonormal to 1e-12.
d: the number of sigma below the largest ratio sigma_{i+1}/sigma_i, if that ratio is >= 1e6 (else undefined).
(a): d = 2 * (number of odd k <= kfreeze) - 1 (phase row) + 1 (Delta).
(b): on the d - 1 vectors other than the largest |v_Delta|: (b1) m_h has the largest squared norm of p1, c0,
node (p, m, c) and m_h; (b2) one m_h harmonic carries >= 1/2 of m_h's squared norm. (b) holds if (b1) and (b2) hold
in >= 3/4 of them and m_h has the largest share of the subspace's squared Frobenius norm among the four.
planted: a synthetic basis with 31 m_h-harmonic vectors (0.1 admixture), one Delta vector, the rest random; sigma
1e-58..1e-54 then 1e-42. Must give d 32, (b1) and (b2) in all 31 with the planted harmonic on top. --mutate=shift
reads the blocks one block (M) off (m_h at c's slice): (b) must FAIL and the planted check with it. Exit 1 if the
planted check fails; run and read exit 0 with the verdict printed."""
import json
import sys
import time

import numpy as np

ODD, EVEN = "odd", "even"
BLOCKS = (("p1", ODD), ("c0", EVEN), ("p", ODD), ("m", ODD), ("c", EVEN), ("mh", ODD))
ROWS = ("cp", "cm", "cc", "hp", "hm", "hc")


def opt(name, dflt):
    return next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{name}=")), dflt)


def basis(M, par):
    """orthonormal columns on theta_j = pi j / M and the harmonic of each column"""
    th = np.pi * np.arange(M) / M
    cols, ks = [], []
    for k in range(M + 1):
        if (k % 2 == 1) != (par == ODD):
            continue
        if k in (0, M):
            cols.append(np.cos(k * th) / np.sqrt(M))
            ks.append(k)
        else:
            cols += [np.cos(k * th) * np.sqrt(2 / M), np.sin(k * th) * np.sqrt(2 / M)]
            ks += [k, k]
    Q = np.array(cols).T
    err = float(np.abs(Q.T @ Q - np.eye(Q.shape[1])).max())
    if Q.shape != (M, M) or err > 1e-12:
        raise SystemExit(f"half-grid transform ({par}) not orthonormal: shape {Q.shape}, error {err:.1e}")
    return Q, np.array(ks)


def harm(f, Q, ks):
    """squared share per harmonic (dict k -> share of |f|^2)"""
    c2 = (Q.T @ f) ** 2
    return {int(k): float(c2[ks == k].sum()) for k in np.unique(ks)}


def gap(sig):
    r = sig[1:] / sig[:-1]
    i = int(np.argmax(r))
    return (i + 1 if r[i] >= 1e6 else None), float(r[i]), i


def analyze(sig, V, U, M, kf, mutate="", out=None):
    Qs = {ODD: basis(M, ODD), EVEN: basis(M, EVEN)}
    k = len(sig)
    d, rmax, ig = gap(sig)
    nfree = len([q for q in range(1, kf + 1, 2)])
    dpred = 2 * nfree - 1 + 1
    print(f"M {M}, kfreeze {kf}: {nfree} free odd harmonics of p1 (k <= {kf}), d_pred = 2*{nfree} - 1 + 1 = {dpred}")
    print(f"sigma_1 {sig[0]:.3e}; largest ratio sigma_{ig + 2}/sigma_{ig + 1} = {sig[ig + 1]:.3e}/{sig[ig]:.3e} = "
          f"{rmax:.2e}; d = {d}; sigma_{k} {sig[-1]:.3e} (floor ~1e16 sigma_1 = {sig[0] * 1e16:.1e})")
    ok_a = d == dpred
    print(f"(a) d {d} against d_pred {dpred}: {'HOLDS' if ok_a else 'FAILS'}")
    res = dict(M=M, kfreeze=kf, sigma=[float(s) for s in sig], d=d, ratio=rmax, d_pred=dpred, a=ok_a, vectors=[])
    if d is None:
        print("(b) not read: no gap")
        res.update(b=False)
        if out is not None:
            out.update(res)
        return res
    if mutate == "shift":
        V = V.copy()
        V[:6 * M] = np.roll(V[:6 * M], M, axis=0)
    sl = {name: slice(j * M, (j + 1) * M) for j, (name, _) in enumerate(BLOCKS)}
    rsl = {name: slice(j * M, (j + 1) * M) for j, name in enumerate(ROWS)}
    iD = int(np.argmax(np.abs(V[-1, :d])))
    print(f"Delta vector: index {iD} (sigma {sig[iD]:.3e}, v_Delta {V[-1, iD]:+.4f})")
    print("  i  sigma      v_Delta  |v|^2: p1     c0     node   mh     | top: p1 (k, share of block, <=kf share) "
          "| mh (k, share) | node p m c | rows cp cm cc hp hm hc ph  (b1 b2)")
    nb1 = nb2 = nboth = 0
    fro = dict(p1=0.0, c0=0.0, node=0.0, mh=0.0)
    for i in range(d):
        v, u = V[:, i], U[:, i]
        b = {n: float(v[sl[n]] @ v[sl[n]]) for n, _ in BLOCKS}
        four = dict(p1=b["p1"], c0=b["c0"], node=b["p"] + b["m"] + b["c"], mh=b["mh"])
        hp1 = harm(v[sl["p1"]], *Qs[ODD])
        hmh = harm(v[sl["mh"]], *Qs[ODD])
        kp1 = max(hp1, key=hp1.get)
        kmh = max(hmh, key=hmh.get)
        sp1 = hp1[kp1] / max(b["p1"], 1e-300)
        smh = hmh[kmh] / max(b["mh"], 1e-300)
        low = sum(s for q, s in hp1.items() if q <= kf) / max(b["p1"], 1e-300)
        ub = [float(u[rsl[n]] @ u[rsl[n]]) for n in ROWS] + [float(u[6 * M] ** 2)]
        rec = dict(i=i, sigma=float(sig[i]), v_Delta=float(v[-1]), blocks=b, four=four, p1_top=[kp1, sp1],
                   p1_low_share=low, mh_top=[kmh, smh], rows=dict(zip(ROWS + ("phase",), ub)),
                   mh_harm=hmh, p1_harm=hp1)
        if i != iD:
            b1 = four["mh"] >= max(four.values())
            b2 = smh >= 0.5
            rec.update(b1=b1, b2=b2)
            nb1 += b1
            nb2 += b2
            nboth += b1 and b2
            for n in fro:
                fro[n] += four[n]
        res["vectors"].append(rec)
        flag = "  (Delta)" if i == iD else f"  ({'Y' if rec['b1'] else 'n'} {'Y' if rec['b2'] else 'n'})"
        print(f"  {i:2d} {sig[i]:.3e} {v[-1]:+.2e}  {four['p1']:.3f} {four['c0']:.3f} {four['node']:.3f} "
              f"{four['mh']:.3f} | k {kp1:2d} {sp1:.2f} {low:.3f} | k {kmh:2d} {smh:.2f} | {b['p']:.3f} {b['m']:.3f} "
              f"{b['c']:.3f} | " + " ".join(f"{x:.2f}" for x in ub) + flag)
    n = d - 1
    tot = sum(fro.values())
    share = {q: fro[q] / tot for q in fro}
    ok_b = nboth >= 0.75 * n and share["mh"] >= max(share.values())
    print(f"(b) over {n} vectors: (b1) in {nb1}, (b2) in {nb2}, both in {nboth} (needed >= {0.75 * n:.2f}); subspace "
          f"Frobenius shares p1 {share['p1']:.3f}, c0 {share['c0']:.3f}, node {share['node']:.3f}, m_h "
          f"{share['mh']:.3f}: {'HOLDS' if ok_b else 'FAILS'}")
    # the subspace as a whole: its squared Frobenius norm per p1 harmonic and per m_h harmonic
    idx = [i for i in range(d) if i != iD]
    for name in ("p1", "mh"):
        Q, ks = Qs[ODD]
        C2 = ((Q.T @ V[sl[name]][:, idx]) ** 2).sum(1)
        per = {int(q): float(C2[ks == q].sum()) for q in np.unique(ks)}
        print(f"  subspace in {name} by harmonic (squared Frobenius, of {n}): " +
              " ".join(f"{q}:{per[q]:.2f}" for q in sorted(per)))
        res[f"subspace_{name}_harm"] = per
    res.update(b=ok_b, b_counts=dict(b1=nb1, b2=nb2, both=nboth, n=n), subspace_share=share, iDelta=iD)
    if out is not None:
        out.update(res)
    return res


def compare(a, b):
    za, zb = np.load(a, allow_pickle=True), np.load(b, allow_pickle=True)
    M = int(za["M"])
    da, db = int(za["d"]), int(zb["d"])
    idx = np.r_[0:2 * M, 5 * M:6 * M + 1]  # p1, c0, m_h, Delta: the join-independent unknowns
    Qa = np.linalg.qr(za["V"][idx, :da])[0]
    Qb = np.linalg.qr(zb["V"][idx, :db])[0]
    c = np.linalg.svd(Qa.T @ Qb, compute_uv=False)
    print(f"{a.split('/')[-1]} (d {da}) against {b.split('/')[-1]} (d {db}), restricted to p1, c0, m_h, Delta: cosines "
          f"of the principal angles, largest to smallest: " + " ".join(f"{x:.4f}" for x in c))
    print(f"  {int((c > 0.99).sum())} above 0.99, {int((c > 0.9).sum())} above 0.9, smallest {c.min():.3e}")


def planted(mutate):
    M, L, k = 48, 6 * 48 + 1, 64
    rng = np.random.default_rng(31)
    Q, ks = basis(M, ODD)
    cols, want = [], []
    dofs = rng.choice(M, 31, replace=False)
    for j in dofs:
        v = np.zeros(L)
        v[5 * M:6 * M] = Q[:, j]
        r = rng.standard_normal(L)
        r[5 * M:] = 0
        v += 0.1 * r / np.linalg.norm(r)
        cols.append(v)
        want.append(int(ks[j]))
    v = np.zeros(L)
    v[-1] = 1
    r = rng.standard_normal(L)
    r[-1] = 0
    cols.append(v + 0.1 * r / np.linalg.norm(r))
    cols += list(rng.standard_normal((k - 32, L)))
    V = np.linalg.qr(np.array(cols).T)[0]
    V *= np.sign(np.einsum("ij,ij->j", V, np.array(cols).T))
    U = np.linalg.qr(rng.standard_normal((L, k)))[0]
    sig = np.r_[np.logspace(-58, -54, 32), np.full(k - 32, 1e-42) * (1 + 1e-3 * np.arange(k - 32))]
    out = {}
    r = analyze(sig, V, U, M, 31, mutate, out)
    tops = [rec["mh_top"][0] for rec in r["vectors"][:31]] if r["d"] else []
    okt = tops == want
    ok = r["d"] == 32 and r["a"] and r["b"] and r["b_counts"]["both"] == 31 and okt
    print(f"planted: d {r['d']}, both (b1, b2) in {r.get('b_counts', {}).get('both')}/31, planted harmonic on top in "
          f"{sum(a == b for a, b in zip(tops, want))}/31: {'PASS' if ok else 'FAIL'} (mutate '{mutate}')")
    return ok


def run(state, outp, kf_over):
    sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
    import mpmath as mp
    import form_s
    from factored_check import kernel_report
    from octo_corrector import load_o, o8
    print("kernel", kernel_report(), flush=True)
    z8, mt = load_o(state)
    k, nit = int(opt("k", "64")), int(opt("it", "4"))
    M = int(mt["M"])
    kf = int(kf_over) if kf_over else int(mt["kfreeze"])
    with mp.workdps(60):
        D = mp.mpf(mt["D_str"])
    print(f"state {state}: D {mt['D_str']} nodes {mt['nodes']} kc {mt['kc']} ks {mt['ks']} hmob {mt['hmob']} kfreeze "
          f"{mt['kfreeze']} (Jacobian at kfreeze {kf}) freeze_m {mt['freeze_m']} two_pi {mt['two_pi']}", flush=True)
    s = form_s.make_solver_s(D, M, mt["nodes"], kt=int(mt.get("kt", 36)), kc=int(mt["kc"]), ks=int(mt["ks"]),
                             threads=2, kfreeze=kf, segs=None, mob=float(mt["hmob"]))
    s.set_two_pi(int(mt["two_pi"]))
    s.set_freeze_m(int(mt["freeze_m"]))
    z = [np.ascontiguousarray(p) for p in o8(z8)]
    L = len(z[0])
    Z7 = [np.zeros(L)] * 7

    def sol(B, tr):
        return np.array([np.asarray(s.olu_solve([np.ascontiguousarray(b)] + Z7, tr)[0]) for b in B.T]).T

    t0 = time.time()
    _, F, pmin, pmax = s.newton_s(list(z), 0)
    nF = float(np.abs(np.asarray(F[0]) + np.asarray(F[1])).max())
    print(f"L {L}: max |F| {nF:.3e}; pivots {pmin:.3e} .. {pmax:.3e}; newton_s {time.time() - t0:.0f} s; k {k}, "
          f"iterations {nit}", flush=True)
    rng = np.random.default_rng(1129)
    V = np.linalg.qr(rng.standard_normal((L, k)))[0]
    prev = None
    t0 = time.time()
    for it in range(nit):
        W = np.linalg.qr(sol(V, True))[0]
        Zm = sol(W, False)
        Ul, sv, Vt = np.linalg.svd(Zm, full_matrices=False)
        V = Ul
        sig = 1.0 / sv
        ch = np.abs(np.log10(sig / prev)) if prev is not None else None
        d, _, _ = gap(sig)
        chs = (f"max change in log10 sigma over the first {d}: {ch[:d].max():.2e}" if ch is not None and d
               else "")
        print(f"  it {it}: sigma_1 {sig[0]:.3e}, sigma_32 {sig[31]:.3e}, sigma_33 {sig[32]:.3e}, sigma_{k} "
              f"{sig[-1]:.3e}; {chs} ({time.time() - t0:.0f} s)", flush=True)
        prev = sig
    U = W @ Vt.T
    out = dict(state=state, nF=nF, pmin=pmin, pmax=pmax)
    analyze(sig, V, U, M, kf, "", out)
    np.savez(outp, sigma=sig, V=V, U=U, d=-1 if out["d"] is None else out["d"], M=M, kfreeze=kf)
    return out


def main():
    mode = sys.argv[1]
    pos = [x for x in sys.argv[2:] if not x.startswith("--")]
    if mode == "planted":
        sys.exit(0 if planted(opt("mutate", "")) else 1)
    if mode == "compare":
        compare(pos[0], pos[1])
        return
    if mode == "run":
        out = run(pos[0], pos[1], opt("kfreeze", ""))
    elif mode == "read":
        sys.path.insert(0, "/Users/nathan/Source/choptuik-1129/hp")
        from octo_corrector import load_o
        _, mt = load_o(pos[1])
        zs = np.load(pos[0])
        M, kf = int(mt["M"]), int(mt["kfreeze"])
        print(f"read {pos[0]} at state {pos[1]} (nodes {mt['nodes']}, kc {mt['kc']}, ks {mt['ks']}, hmob "
              f"{mt['hmob']})")
        out = dict(sub=pos[0], state=pos[1])
        analyze(zs["sigma"], zs["V"], zs["U"], M, kf, "", out)
        o = pos[0].replace(".npz", "_harm.npz")
        np.savez(o, sigma=zs["sigma"], V=zs["V"], U=zs["U"], d=-1 if out["d"] is None else out["d"], M=M, kfreeze=kf)
        print(f"saved {o}")
    else:
        raise SystemExit("mode: run, read, compare or planted")
    jo = opt("json", "")
    if jo:
        with open(jo, "w") as fh:
            json.dump(out, fh, indent=1, default=float)


if __name__ == "__main__":
    main()
