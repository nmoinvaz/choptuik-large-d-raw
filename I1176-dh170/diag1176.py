#!/usr/bin/env python3
"""B5 of BAR.md: is S - P a near-null direction of J at D 70, and does the planted first step lie along it?

    python3 -I diag1176.py main            (kernel venv's python; nice 10; writes diag_B5.json, prints the table)
    python3 -I diag1176.py k5b             (K5b: the planted polish on S's plan; writes diag_B5_k5b.json)
    python3 -I diag1176.py --selftest      (K2, no solver)

S = inputs/pin5_D70.1146.npz, P = states/pin5_D70.1146_full.npz, the planted start S + 8.1e-16 in Delta (the exact sum of
qd_window.py --plant). Norms are Euclidean over the state's components, the four parts summed.
"""
import json
import os
import sys
import time
from fractions import Fraction

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
from hpkernel.driver import load_q, make_solver, newton_qd, qd_axpy  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
S_PATH = os.path.join(HERE, "inputs", "pin5_D70.1146.npz")
P_PATH = os.path.join(HERE, "states", "pin5_D70.1146_full.npz")
REC = os.path.join(HERE, "rec_D70p.jsonl")
PLANT = 8.1e-16
HOLD_F, HOLD_DEG = 0.99, 1.0
T0 = time.time()


def say(*a):
    print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)


def f64(z):
    return np.asarray(z[0]) + np.asarray(z[1]) + np.asarray(z[2]) + np.asarray(z[3])


def exact(z):
    return [sum((Fraction(float(p[i])) for p in z), Fraction(0)) for i in range(len(z[0]))]


def split(vals, nparts=4):
    parts = [np.zeros(len(vals)) for _ in range(nparts)]
    for i, v in enumerate(vals):
        for k in range(nparts):
            parts[k][i] = float(v)
            v -= Fraction(float(parts[k][i]))
    return parts


def unit_s_minus_p(zs, zp):
    diff = [a - b for a, b in zip(exact(zs), exact(zp))]
    v = np.array([float(x) for x in diff])
    return v / np.linalg.norm(v), v


def planted(z, plant):
    z = [np.array(p, copy=True) for p in z]
    v = sum(Fraction(float(p[-1])) for p in z) + Fraction(plant)
    for p in z:
        p[-1] = float(v)
        v -= Fraction(float(p[-1]))
    return z


def fractions_along(d, u):
    """(f_par, f_perp): the norms of d's parts along u and across it, over |d|"""
    nd = np.linalg.norm(d)
    a = d @ u
    return abs(a) / nd, np.linalg.norm(d - a * u) / nd


def angle_deg(a, b):
    return float(np.degrees(np.arccos(min(1.0, abs(a @ b) / (np.linalg.norm(a) * np.linalg.norm(b))))))


def top(x, n=5):
    return [(int(i), float(x[i])) for i in np.argsort(-np.abs(x))[:n]]


def selftest():
    zs, _ = load_q(S_PATH)
    zp, _ = load_q(P_PATH)
    u, _ = unit_s_minus_p(zs, zp)
    rng = np.random.default_rng(3)
    w = rng.standard_normal(len(u))
    w -= (w @ u) * u
    w /= np.linalg.norm(w)
    ok = True
    fp, _ = fractions_along(-3.7e-9 * u, u)
    c1 = abs(fp - 1) <= 1e-12
    ok &= c1
    print(f"d = -c (S - P): f_par {fp:.15f}, must equal 1 to 1e-12: {'ok' if c1 else 'FAIL'}")
    for deg in (5, 10):
        r = np.radians(deg)
        fp, _ = fractions_along(np.cos(r) * u + np.sin(r) * w, u)
        c = abs(fp - np.cos(r)) <= 1e-12
        ok &= c
        print(f"u rotated {deg} deg: f_par {fp:.15f}, cos {np.cos(r):.15f}: {'ok' if c else 'FAIL'}; bar 0.99 "
              f"{'holds' if fp > HOLD_F else 'fires'}")
    fires5 = fractions_along(np.cos(np.radians(10)) * u + np.sin(np.radians(10)) * w, u)[0] <= HOLD_F
    fires_rand = fractions_along(rng.standard_normal(len(u)), u)[0] <= HOLD_F
    print(f"10 degrees fails the bar: {fires5}; a random vector fails the bar: {fires_rand}")
    return 0 if ok and fires5 and fires_rand else 1


def qmax(F):
    return float(np.abs(np.asarray(F[0]) + np.asarray(F[1])).max())


def build():
    zs, m = load_q(S_PATH)
    zp, _ = load_q(P_PATH)
    m = dict(m, kt=int(m["kt"]))
    D, M = float(m["D"]), int(m["M"])
    s = make_solver(D, M, nodes=list(m["nodes"]), kt=m["kt"], kc=m["kc"], ks=m["ks"], threads=2, kfreeze=13)
    zpl = planted(zs, PLANT)
    plan_s = s.plan(zs[0], zs[1], 1e-32, 0.05)
    plan_pl = s.plan(zpl[0], zpl[1], 1e-32, 0.05)
    return s, zs, zp, zpl, plan_s, plan_pl, D, M


def segs_arrays(s):
    return [np.asarray(g, dtype=float) for g in s.get_segs()]


def segs_diff(a, b):
    if len(a) != len(b):
        return f"{len(a)} segments against {len(b)}"
    return max((float(np.abs(x - y).max()) if x.shape == y.shape else float("inf")) for x, y in zip(a, b))


def inv_iter(s, seed, L, maxit=40, tol=1e-8):
    """inverse iteration on (J^T J)^-1 with the stored quad-double LU: (v, rho) with rho = |J^-T v|^2 for the final unit v"""
    rng = np.random.default_rng(seed)
    v = rng.standard_normal(L)
    v /= np.linalg.norm(v)
    zero = np.zeros(L)
    log = []
    for k in range(maxit):
        t0 = time.time()
        y = s.qlu_solve(np.ascontiguousarray(v), zero, zero, zero, transpose=True)
        x = s.qlu_solve(*(np.ascontiguousarray(np.asarray(p)) for p in y))
        ys = f64(y)
        rho = float(ys @ ys)
        w = f64(x)
        vn = w / np.linalg.norm(w)
        ang = float(np.arccos(min(1.0, abs(v @ vn))))
        log.append(dict(it=k, rho=rho, sigma=1 / np.sqrt(rho), step_rad=ang, sec=round(time.time() - t0, 1)))
        say(f"  seed {seed} it {k}: sigma {1 / np.sqrt(rho):.6e}, step {ang:.2e} rad, {log[-1]['sec']} s")
        v = vn if (vn @ v) > 0 else -vn
        if ang < tol:
            break
    y = s.qlu_solve(np.ascontiguousarray(v), zero, zero, zero, transpose=True)
    ys = f64(y)
    return v, float(ys @ ys), log


def fd_norm(s, zP, F0, vec, eps):
    """|J vec| from (F(P + eps vec) - F(P)) / eps"""
    zero = np.zeros(len(vec))
    zp = qd_axpy(eps, np.ascontiguousarray(vec), zero, zero, zero, *zP)
    diff = qd_axpy(-1.0, *F0, *s.residual_q(*zp))
    return float(np.linalg.norm(f64(diff) / eps)), f64(diff) / eps


def main():
    s, zs, zp, zpl, plan_s, plan_pl, D, M = build()
    L = len(zs[0])
    say(f"D {D}, M {M}, L {L}")
    u, usd = unit_s_minus_p(zs, zp)
    out = dict(L=L, D=D, plant=PLANT, S_minus_P=dict(norm2=float(np.linalg.norm(usd)), max=float(np.abs(usd).max()),
                                                    delta=float(usd[-1]), u_delta=float(u[-1]), u_top=top(u)))
    eD = np.zeros(L)
    eD[-1] = 1.0
    zero = np.zeros(L)

    # K5: the two plans
    s.set_segs(plan_s)
    sa = segs_arrays(s)
    s.set_segs(plan_pl)
    pa = segs_arrays(s)
    steps = lambda a: sum(len(g) - 1 for g in a)
    k5 = dict(steps_S=steps(sa), steps_pl=steps(pa), seg_diff=segs_diff(sa, pa))
    s.set_segs(plan_s)
    FS_planS = s.residual_q(*zs)
    s.set_segs(plan_pl)
    FS_planPl = s.residual_q(*zs)
    k5.update(F_S_on_planS=qmax(FS_planS), F_S_on_planPl=qmax(FS_planPl),
              F_S_plan_difference=float(np.abs(f64(FS_planS) - f64(FS_planPl)).max()))
    out["K5"] = k5
    say("K5 plans:", k5)

    # d_S and K4 on S, plan of S
    s.set_segs(plan_s)
    stS = s.newton_q(*zs)
    dS = f64(stS[:4])
    out["d_S"] = dict(norm2=float(np.linalg.norm(dS)), max=float(np.abs(dS).max()), delta=float(dS[-1]),
                      f_par=fractions_along(dS, u)[0], F=qmax(stS[4:6]), top=top(dS))
    say("d_S:", out["d_S"])
    F0S = s.residual_q(*zs)
    k4 = {}
    for eps in (1e-24, 1e-27):
        zq = qd_axpy(eps, eD, zero, zero, zero, *zs)
        diff = qd_axpy(-1.0, *F0S, *s.residual_q(*zq))
        g = tuple(np.ascontiguousarray(p / eps) for p in diff)
        x = f64(s.qlu_solve(*g))
        k4[f"eps{eps:g}"] = dict(norm_g=float(np.linalg.norm(f64(g))), resid_vs_eDelta=float(np.linalg.norm(x - eD)),
                                 x_delta=float(x[-1]), x_top=top(x))
    out["K4_column"] = k4
    say("K4 J(S)^-1 (dF/dDelta)_FD against e_Delta:", k4)

    # (a): the first step from the planted start, the planted run's own plan
    s.set_segs(plan_pl)
    stPl = s.newton_q(*zpl)
    d = f64(stPl[:4])
    ddelta = float(stPl[0][-1] + stPl[1][-1])
    rec = json.loads(open(REC).readline())["hist"][0]
    f_par, f_perp = fractions_along(d, u)
    k1 = dict(dDelta=ddelta, rec_dDelta=rec["dDelta"], rel_dDelta=abs(ddelta / rec["dDelta"] - 1), F=qmax(stPl[4:6]),
              rec_F=rec["F"], rel_F=abs(qmax(stPl[4:6]) / rec["F"] - 1))
    k1["pass"] = bool(k1["rel_dDelta"] <= 1e-9 and k1["rel_F"] <= 1e-9)
    out["K1"] = k1
    out["a_planted_plan"] = dict(norm2=float(np.linalg.norm(d)), max=float(np.abs(d).max()), delta=ddelta, f_par=f_par,
                                 f_perp=f_perp, angle_to_u_deg=angle_deg(d, u), top=top(d))
    say("K1:", k1)
    say("(a) on the planted run's plan:", out["a_planted_plan"])

    # the same step on S's plan (the same discrete system as S and P): reported
    s.set_segs(plan_s)
    stPlS = s.newton_q(*zpl)
    d2 = f64(stPlS[:4])
    f2, g2 = fractions_along(d2, u)
    lin = dS - PLANT * eD
    out["a_S_plan"] = dict(norm2=float(np.linalg.norm(d2)), max=float(np.abs(d2).max()), delta=float(d2[-1]), f_par=f2,
                           f_perp=g2, F=qmax(stPlS[4:6]), linear_model_misfit=float(np.linalg.norm(d2 - lin) / np.linalg.norm(d2)),
                           top=top(d2))
    say("(a) on S's plan:", out["a_S_plan"])

    # (b): J at P, S's plan
    s.set_segs(plan_s)
    stP = s.newton_q(*zp)
    out["P"] = dict(F=qmax(stP[4:6]), pivots=[float(stP[6]), float(stP[7])])
    say("P:", out["P"])
    v0, rho0, log0 = inv_iter(s, 0, L)
    v1, rho1, log1 = inv_iter(s, 1, L)
    theta = angle_deg(v0, u)
    b = dict(sigma_min=float(1 / np.sqrt(rho0)), sigma_min_seed1=float(1 / np.sqrt(rho1)), seed_angle_deg=angle_deg(v0, v1),
             theta_deg=theta, iters=[len(log0), len(log1)], v_delta=float(v0[-1]), v_top=top(v0),
             d_along_v=float(abs(d @ v0) / np.linalg.norm(d)), d2_along_v=float(abs(d2 @ v0) / np.linalg.norm(d2)))
    out["b"] = b
    out["inv_iter_log"] = dict(seed0=log0, seed1=log1)
    say("(b):", b)

    # K3: |J v| from residual differences, and for a random vector and for u
    F0P = s.residual_q(*zp)
    w = np.random.default_rng(7).standard_normal(L)
    w /= np.linalg.norm(w)
    k3 = {}
    for name, vec in (("v", v0), ("random", w), ("u", u), ("e_Delta", eD)):
        k3[name] = {f"eps{e:g}": fd_norm(s, zp, F0P, vec, e)[0] for e in (1e-24, 1e-27, 1e-30)}
    out["K3"] = k3
    say("K3 |J x| by differences:", k3)

    f_ok = f_par > HOLD_F
    t_ok = theta < HOLD_DEG
    out["verdict"] = dict(a_holds=bool(f_ok), b_holds=bool(t_ok), hypothesis_holds=bool(f_ok and t_ok))
    json.dump(out, open(os.path.join(HERE, "diag_B5.json"), "w"), indent=1)
    say("verdict:", out["verdict"])
    return 0


def block_ritz(s, L, W, seed, iters=60):
    """the W weakest right singular directions of J by block inverse iteration on (J^T J)^-1: (V, sigma), Ritz-ordered"""
    rng = np.random.default_rng(seed)
    V = np.linalg.qr(rng.standard_normal((L, W)))[0]
    zero = np.zeros(L)

    def apply(M):
        out = np.empty_like(M)
        for j in range(M.shape[1]):
            y = s.qlu_solve(np.ascontiguousarray(M[:, j]), zero, zero, zero, transpose=True)
            out[:, j] = f64(s.qlu_solve(*(np.ascontiguousarray(np.asarray(p)) for p in y)))
        return out

    for _ in range(iters):
        V = np.linalg.qr(apply(V))[0]
    H = V.T @ apply(V)
    ev, U = np.linalg.eigh((H + H.T) / 2)
    order = np.argsort(-ev)
    return V @ U[:, order], 1 / np.sqrt(np.maximum(ev[order], 1e-300))


def sigma_eff(s, L, x):
    zero = np.zeros(L)
    y = f64(s.qlu_solve(np.ascontiguousarray(x / np.linalg.norm(x)), zero, zero, zero, transpose=True))
    return float(1 / np.linalg.norm(y))


def subspace():
    s, zs, zp, zpl, plan_s, plan_pl, D, M = build()
    L = len(zs[0])
    u, _ = unit_s_minus_p(zs, zp)
    s.set_segs(plan_s)
    s.newton_q(*zp)
    s.set_segs(plan_pl)
    d = f64(s.newton_q(*zpl)[:4])
    s.set_segs(plan_s)
    s.newton_q(*zp)
    V0, sig0 = block_ritz(s, L, 32, 0)
    V1, sig1 = block_ritz(s, L, 32, 1)
    smin = float(sig0.min())
    k = int((sig0 <= 10 * smin).sum())
    k1 = int((sig1 <= 10 * smin).sum())
    ordr = np.argsort(sig0)
    ordr1 = np.argsort(sig1)
    Vk = V0[:, ordr[:k]]
    Wk = V1[:, ordr1[:k1]]
    cos = lambda V, x: float(np.linalg.norm(V.T @ x) / np.linalg.norm(x))
    ang = lambda V, x: float(np.degrees(np.arccos(min(1.0, cos(V, x)))))
    pa = np.degrees(np.arccos(np.clip(np.linalg.svd(Vk.T @ Wk, compute_uv=False), 0, 1)))
    rnd = np.linalg.qr(np.random.default_rng(9).standard_normal((L, k)))[0]
    pr = np.degrees(np.arccos(np.clip(np.linalg.svd(Vk.T @ rnd, compute_uv=False), 0, 1)))
    out = dict(sigma_ritz=[float(x) for x in sig0[ordr]], sigma_ritz_seed1=[float(x) for x in sig1[ordr1]], sigma_min=smin,
               cluster_dim=k, cluster_dim_seed1=k1, sigma_eff_u=sigma_eff(s, L, u), sigma_eff_d=sigma_eff(s, L, d),
               angle_u_to_cluster_deg=ang(Vk, u), frac_d_in_cluster=cos(Vk, d),
               angle_u_to_span_w_deg={str(w): ang(V0[:, ordr[:w]], u) for w in (1, 2, 4, 8, 16, 32)},
               K3p_max_principal_angle_seed0_vs_seed1_rad=float(np.radians(pa.max())) if len(pa) and k == k1 else None,
               K3p_max_principal_angle_vs_random_deg=float(pr.max()))
    out["verdict_bp"] = bool(out["sigma_eff_u"] <= 10 * smin and out["angle_u_to_cluster_deg"] < HOLD_DEG)
    out["K3p_pass"] = bool(out["K3p_max_principal_angle_seed0_vs_seed1_rad"] is not None
                           and out["K3p_max_principal_angle_seed0_vs_seed1_rad"] < 1e-4 and out["K3p_max_principal_angle_vs_random_deg"] > 1.0)
    json.dump(out, open(os.path.join(HERE, "diag_B5b.json"), "w"), indent=1)
    say(json.dumps({k: v for k, v in out.items() if k not in ("sigma_ritz", "sigma_ritz_seed1")}))
    say("sigma_ritz", [f"{x:.4e}" for x in out["sigma_ritz"]])
    return 0


def sing(path, kf, out):
    """the weakest singular values of J at a stored state of the system at kfreeze kf (-1: none), two seeds, and the principal
    angle between the two seeds' weak spans (K3')"""
    z, m = load_q(path)
    D, M = float(m["D"]), int(m["M"])
    s = make_solver(D, M, nodes=list(m["nodes"]), kt=int(m["kt"]), kc=m["kc"], ks=m["ks"], threads=2, kfreeze=None if kf < 0 else kf)
    L = len(z[0])
    s.set_segs(s.plan(z[0], z[1], 1e-32, 0.05))
    st = s.newton_q(*z)
    say(f"{path}: D {D}, kfreeze {kf}, |F| {qmax(st[4:6]):.3e}")
    V0, sig0 = block_ritz(s, L, 32, 0)
    V1, sig1 = block_ritz(s, L, 32, 1)
    o0, o1 = np.argsort(sig0), np.argsort(sig1)
    smin = float(sig0.min())
    k = max(1, int((sig0 <= 10 * smin).sum()))
    k1 = max(1, int((sig1 <= 10 * smin).sum()))
    pa = np.degrees(np.arccos(np.clip(np.linalg.svd(V0[:, o0[:k]].T @ V1[:, o1[:k1]], compute_uv=False), 0, 1)))
    rnd = np.linalg.qr(np.random.default_rng(9).standard_normal((L, k)))[0]
    pr = np.degrees(np.arccos(np.clip(np.linalg.svd(V0[:, o0[:k]].T @ rnd, compute_uv=False), 0, 1)))
    res = dict(state=os.path.basename(path), D=D, kfreeze=kf, F=qmax(st[4:6]), sigma_min=smin, sigma8_seed0=[float(x) for x in sig0[o0][:8]],
               sigma8_seed1=[float(x) for x in sig1[o1][:8]], sigma32_seed0=[float(x) for x in sig0[o0]],
               sigma32_seed1=[float(x) for x in sig1[o1]], cluster_dim=k, cluster_dim_seed1=k1,
               K3p_max_principal_angle_rad=float(np.radians(pa.max())) if k == k1 else None,
               K3p_max_principal_angle_vs_random_deg=float(pr.max()))
    json.dump(res, open(os.path.join(HERE, out), "w"), indent=1)
    say(json.dumps(res))
    return 0


def k5b():
    s, zs, zp, zpl, plan_s, plan_pl, D, M = build()
    s.set_segs(plan_s)
    sa = segs_arrays(s)
    s.set_segs(plan_pl)
    pa = segs_arrays(s)
    if sa and pa and segs_diff(sa, pa) == 0:
        say("the plans are equal: K5b does not apply")
        return 0
    s.set_segs(plan_s)
    zq, hist, conv = newton_qd(s, zpl, tol=1e-50, it_max=10, verbose=True)
    dP = sum(Fraction(float(p[-1])) for p in zp)
    dq = sum(Fraction(float(p[-1])) for p in zq)
    res = dict(conv=bool(conv), steps=len(hist), F=hist[-1].get("F_new", hist[-1]["F"]), polished_minus_P=float(dq - dP),
               b2b_pass=bool(conv and abs(dq - dP) <= Fraction(1, 10 ** 24)), hist=hist, plan_steps_S=sum(len(g) - 1 for g in sa),
               plan_steps_pl=sum(len(g) - 1 for g in pa))
    json.dump(res, open(os.path.join(HERE, "diag_B5_k5b.json"), "w"), indent=1)
    say("K5b:", {k: v for k, v in res.items() if k != "hist"})
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    if a[0] == "sing":
        sys.exit(sing(os.path.join(HERE, a[1]), int(a[2]), a[3]))
    sys.exit({"main": main, "k5b": k5b, "subspace": subspace}[a[0]]())
