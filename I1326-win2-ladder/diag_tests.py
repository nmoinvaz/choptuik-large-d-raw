"""Tests of hp/ladder_8up_double.py's rule. Each exits 1 if its expectation fails.

  planted SIZE STATE RATIOS.json STEPS.npz [--mutate=smooth]  move the converged STATE by SIZE along the slow direction (dh3 of STEPS):
      plain Newton must gain a factor of 4 a step for 6 steps, the rule must converge in under half the steps plain Newton needs
  stall STATE RATIOS.json        from the converged STATE step t as stage() does, run plain Newton until it fails, then the rule from there
  roots STATE RATIOS.json        from STATE solve to both roots and compare Delta, |F| and the top harmonic of m at the last node
  sign STATE RATIOS.json STEPS.npz ROOT_P.npz ROOT_M.npz SIZE [--mutate=flip]   from each root moved by SIZE, with the sign of that
      root kept, the rule must come back to it, not to the other
  same STATE KF SHIFT [--mutate=two]   the rule must cost no more steps than plain Newton, from STATE resampled to M 48 (SHIFT 0) or as
      it is with t = SHIFT
"""
import json
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import mpmath as mp
import numpy as np
import ladder_reduce
from ladder_reduce import C, Reduced, approach, move, resample_s, with_tail
from ladder_solve import setup
from ladder_8up_same import own_tail
from ladder_8up_double import at
from octo_corrector import load_o, save_o

mp.mp.dps = 60
mode, args, mutate = sys.argv[1], [a for a in sys.argv[2:] if not a.startswith("--")], \
    next((a.split("=")[1] for a in sys.argv[2:] if a.startswith("--mutate=")), "none")
Reduced.at = at
KF, K6 = 5, 6


def build(path, ratios=None, M=48, kf=KF):
    """the tied system at the state of path, and its state"""
    z8, meta = load_o(path)
    if M != int(meta["M"]):
        z8, meta = resample_s(z8, int(meta["M"]), M, len(meta["nodes"])), dict(meta, M=M, hmob=0.0)
    z = [C(np.array(p)) for p in z8[:4]]
    if ratios:
        z, q = with_tail(z, M, 5, 23, json.load(open(ratios))[f"{float(meta['D']):g}"], None)
    else:
        z, q = own_tail(z, M, kf, 23)
    c = setup(meta, meta["D_str"], kf, 500, 1, z[0])
    c.tie_tail({n: v for n, v in q.items() if n > kf})
    return c, z, meta


def tol(r):
    return min(1e-31, 1e-13 / float(r.gv.max()))


def top(z, M):
    """the harmonic M - 1 of m at the last node"""
    i, th = 2 * M + 3 * M * 5 + M, np.pi * np.arange(M) / M
    v = sum(np.asarray(z[q])[i:i + M] for q in range(3, -1, -1))
    return complex(2 / M * np.sum(v * np.exp(1j * (M - 1) * th)))


def slow(c, path):
    v = np.zeros(c.L)
    v[:c.L - 1] = np.load(path)["dh3"]
    return v


if mode == "planted":
    size, state, ratios, steps = float(args[0]), args[1], args[2], args[3]
    c, z, meta = build(state, ratios)
    r = Reduced(c, z, None, K6)
    v = slow(c, steps)
    if mutate == "smooth":                          # harmonic 2 of c0: no part along the slow direction
        v = np.zeros(c.L)
        v[48:96] = np.cos(2 * np.pi * np.arange(48) / 48)
    v /= np.abs(r.w * v).max()
    start = move(z, size * v, np.zeros(c.L))
    s, t = (np.zeros(K6), np.zeros(K6)), np.zeros(K6)
    seen = []
    keep = r.F

    def watch(z_, s_):
        f = keep(z_, s_)
        seen.append(float(np.abs(np.asarray(f[0])).max()))
        return f

    print(f"plain Newton from {size:g} along the slow direction, {mutate}", flush=True)
    r.rule, r.F = False, watch
    r.at(start, s, t, tol(r), it_max=6, show=True)
    ratios4 = [b / a for a, b in zip(seen[1:6], seen[2:7])]
    print("the rule from the same state", flush=True)
    r.rule = True
    seen.clear()
    got = r.at(start, s, t, tol(r), it_max=45, show=True)
    need = np.log2(size / 5e-22)
    ok_plain = len(ratios4) == 5 and all(abs(q - 0.25) <= 0.01 for q in ratios4)
    ok_rule = got is not None and got[3] < need
    print(f"planted {size:g}, {mutate}: plain Newton's |F| ratios " + " ".join(f"{q:.3f}" for q in ratios4)
          + f"; the rule {'converged in ' + str(got[3]) + ' steps, |F| ' + f'{got[4]:.1e}' if got else 'did not converge'}; "
          f"plain needs over {need:.0f}: {'ok' if ok_plain and ok_rule else 'FAIL'}", flush=True)
    sys.exit(0 if ok_plain and ok_rule else 1)
if mode == "stall":
    state, ratios = args
    c, z, meta = build(state, ratios)
    if mutate == "fromstart":                       # plain Newton all the way from the resampled state, as the run that stalled
        Reduced.rule = False
        z, nF, ok = approach(c, z, None, K6, 1e-10, False)
    r = Reduced(c, z, None, K6)
    s, t = (np.zeros(K6), np.zeros(K6)), np.zeros(K6)
    z, s, S, it, nF = r.at(z, s, t, tol(r), show=True)
    rough = True
    while rough:                                    # stage() takes the directions again until the first gain settles
        c.plan(z[0], 1e-38)
        old, r = r.gv[0], Reduced(c, z, None, K6)
        rough, s = r.gv[0] > 10.0 * old, (np.zeros(K6), np.zeros(K6))
        z, s, S, it, nF = r.at(z, s, t, tol(r), show=True)
    dt = -np.linalg.solve(S / np.abs(S).max(axis=1)[:, None], s[0] / np.abs(S).max(axis=1))
    print(f"full step {np.abs(dt).max():.2e}, taken capped at 0.05 as stage() does", flush=True)
    dt = dt * min(1.0, 0.05 / np.abs(dt).max())
    print(f"point at t = 0 in {it} steps, |F| {nF:.1e}, |s| {np.abs(s[0]).max():.1e}; next step {np.abs(dt).max():.2e}", flush=True)
    zp = move(z, (r.V @ dt) / r.w, np.zeros(c.L))
    save_o("D:/choptuik-ladder8-out/grid/before_stall_7.npz", [np.asarray(p) for p in z] + [np.zeros(c.L)] * 4, meta)
    np.savez("D:/choptuik-ladder8-out/grid/before_stall_7_dt.npz", dt=dt, s=s[0], s1=s[1])
    r.rule, r.stalled = False, None
    got = r.at(zp, s, dt, tol(r), show=True)
    if got is not None:
        print(f"plain Newton converged at t = the next step, {got[3]} steps, |F| {got[4]:.1e}: no stall to test", flush=True)
        sys.exit(1)
    if r.stalled is None:
        print("plain Newton ran out of steps with no stall", flush=True)
        sys.exit(1)
    zs, ss = r.stalled
    save_o("D:/choptuik-ladder8-out/grid/stalled_7.npz", [np.asarray(p) for p in zs] + [np.zeros(c.L)] * 4, meta)
    print(f"plain Newton stalled at |F| {np.abs(np.asarray(r.F(zs, ss)[0])).max():.1e}; the rule from that state:", flush=True)
    r.rule = True
    got = r.at(zs, ss, dt, tol(r), show=True)
    print(f"the rule {'left the stall: ' + str(got[3]) + ' steps, |F| ' + f'{got[4]:.1e}' if got else 'did not leave the stall'}", flush=True)
    sys.exit(0 if got else 1)
if mode == "roots":
    state, ratios = args
    c, z, meta = build(state, ratios)
    z, nF, ok = approach(c, z, None, K6, 1e-10, False)
    r = Reduced(c, z, None, K6)
    out = {}
    for side in (1, -1):
        r.side = side
        print(f"side {side}", flush=True)
        got = r.at(z, (np.zeros(K6), np.zeros(K6)), np.zeros(K6), tol(r), show=True)
        if got is None:
            print(f"side {side}: no point", flush=True)
            sys.exit(1)
        out[side] = got
        save_o(f"D:/choptuik-ladder8-out/grid/root_7_{'p' if side > 0 else 'm'}.npz",
               [np.asarray(p) for p in got[0]] + [np.zeros(c.L)] * 4, meta)
    delta = lambda zz: mp.fsum(mp.mpf(float(np.asarray(zz[q])[-1])) for q in range(4))                # noqa: E731
    for side, g in out.items():
        print(f"side {side}: Delta {mp.nstr(delta(g[0]), 34)}, |F| {g[4]:.1e}, top harmonic {abs(top(g[0], 48)):.15e}", flush=True)
    d = sum((np.asarray(out[1][0][q]) - np.asarray(out[-1][0][q])) for q in range(3, -1, -1))
    dD = delta(out[1][0]) - delta(out[-1][0])
    print(f"difference: Delta {mp.nstr(dD, 3)}, largest weighted entry of the state {np.abs(r.w * d).max():.1e}, "
          f"top harmonic {abs(top(out[1][0], 48) - top(out[-1][0], 48)):.1e}: {'the choice does not matter' if abs(dD) < 1e-18 else 'IT MATTERS'}",
          flush=True)
    sys.exit(0 if abs(dD) < 1e-18 else 1)
if mode == "sign":
    from ladder_8up_double import KEPT
    state, ratios, steps, size = args[0], args[1], args[2], float(args[5])
    c, z, meta = build(state, ratios)
    r = Reduced(c, z, None, K6)
    full = lambda p: [np.asarray(q) for q in load_o(p)[0][:4]]                                                   # noqa: E731
    roots = [full(args[3]), full(args[4])]
    diff = sum(roots[0][q] - roots[1][q] for q in range(3, -1, -1))
    v = slow(c, steps)
    v /= np.abs(r.w * v).max()
    u = r.w * v[:c.L]
    u /= np.linalg.norm(u)
    apart = float(np.abs(r.w * diff).max())
    print(f"the two roots differ by {apart:.2e} (largest weighted entry), {float(r.w * diff @ u) / np.linalg.norm(r.w * diff):.4f} along "
          f"the slow direction", flush=True)
    ok = apart > 0
    for i, name in enumerate(("root p", "root m")):
        side = np.sign(float((r.w * diff) @ u)) * (1 if i == 0 else -1)      # of this root, from the point midway
        KEPT.clear()
        KEPT.append((u, -side if mutate == "flip" else side))
        r.z0 = [C(np.array(q)) for q in roots[i]]
        start = move(r.z0, size * v, np.zeros(c.L))
        got = r.at(start, (np.zeros(K6), np.zeros(K6)), np.zeros(K6), tol(r), show=True)
        if got is None:
            print(f"{name}: no point: FAIL", flush=True)
            sys.exit(1)
        d = [float(np.abs(r.w * sum(np.asarray(got[0][q]) - roots[j][q] for q in range(3, -1, -1))).max()) for j in (i, 1 - i)]
        ok = ok and d[0] < 0.1 * d[1]
        print(f"{name}: {got[3]} steps, |F| {got[4]:.1e}, from the kept root {d[0]:.1e}, from the other {d[1]:.1e}", flush=True)
    print(f"sign kept, {mutate}: {'ok' if ok else 'FAIL'}", flush=True)
    sys.exit(0 if ok else 1)
if mode == "same":
    state, kf, shift = args[0], int(args[1]), float(args[2])
    meta = load_o(state)[1]
    c, z, meta = build(state, None, 48 if shift == 0 else int(meta["M"]), kf)
    z, nF, ok = approach(c, z, None, kf + 1, 1e-10, False)
    r = Reduced(c, z, None, kf + 1)
    s, t = (np.zeros(kf + 1), np.zeros(kf + 1)), np.full(kf + 1, shift)
    start = move(z, (r.V @ t) / r.w, np.zeros(c.L))
    res = {}
    for name, rule in (("plain", False), ("rule", True)):
        r.rule = rule
        r.factor0 = 2.0 if (rule and mutate == "two") else 1.0
        print(name, flush=True)
        res[name] = r.at(start, s, t, tol(r), show=True)
    n = {k_: (g[3] if g else None) for k_, g in res.items()}
    ok = n["rule"] is not None and (n["plain"] is None or n["rule"] <= n["plain"])
    print(f"M {c.M}, shift {shift:g}: plain Newton {n['plain']} steps, the rule {n['rule']}: {'ok' if ok else 'FAIL'}", flush=True)
    sys.exit(0 if ok else 1)
raise SystemExit("unknown mode " + mode)
