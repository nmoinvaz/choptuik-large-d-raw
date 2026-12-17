#!/usr/bin/env python3
"""c5_line (t5 m482, option A): call 5's step rebuilt from state 4 with everything recorded.

    cd ~/Source/choptuik-m384/hp && PYTHONPATH=$HOME/Source/scratch1153/overlay_floor \
        ~/Source/venv-1153/bin/python3 -u <this folder>/probe_full.py [--selftest]

pilot.py's own main resumes from a copy of B384's state-4 checkpoint (same plan and flags as call 5; the probe stops
unless its state equals the checkpoint bit for bit). junk_call is replaced by rec_call, which runs junk_call's own
sequence (newton_step, junk_subspace, the step with the junk directions projected out) and then records, instead of
the Armijo search: the steps, the exact linear model F + J dz, |F|_2 and max|F| along both steps for t = 2^-k, and the
removed directions' coefficients. --selftest swaps the Jacobian and the junk subspace for a synthetic step and
subspace (everything after them runs on the real solver) and writes to _self/.
"""
import json
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.dirname(HERE)
SELF = "--selftest" in sys.argv
OUT = os.path.join(HERE, "_self") if SELF else HERE
HPW = os.path.expanduser("~/Source/choptuik-m384/hp")
sys.path.insert(0, os.path.join(HPW, "i1153"))
import pilot  # noqa: E402
import numpy as np  # noqa: E402
from hpkernel.driver import dd_add, dd_norm, junk_subspace, newton_step, rnorm  # noqa: E402

BASE = "k384bw56_D3.009156_M384"
KS = (0, 6, 12) if SELF else tuple(range(13))
T0 = time.time()


def js(o):
    return o.item() if hasattr(o, "item") else str(o)


def emit(rec, name="c5_full.jsonl"):
    with open(os.path.join(OUT, name), "a") as f:
        f.write(json.dumps(rec, default=js) + "\n")
    print(json.dumps(rec, default=js), flush=True)


def vec(h, l=None):
    v = np.asarray(h) if l is None else np.asarray(h) + np.asarray(l)
    return dict(max=float(np.abs(v).max()), two=float(np.sqrt(np.sum(v * v))), Delta=float(v[-1]))


def rec_call(s, zh, zl, tol, w, delta_max, keep=False, max_halvings=10, jac="f64", edge=0, sigma_floor=0.0):
    ck = np.load(os.path.join(B, BASE + "_ckpt.npz"), allow_pickle=True)    # the original run's file, not the copy
    if not (np.array_equal(np.asarray(zh), ck["zh"]) and np.array_equal(np.asarray(zl), ck["zl"])):
        raise SystemExit("rec_call: the state the pilot resumed is not B384's checkpoint")
    zh, zl = np.asarray(zh), np.asarray(zl)
    L = zh.size
    if os.path.exists(os.path.join(OUT, "c5_full.jsonl")):
        raise SystemExit("rec_call: c5_full.jsonl exists; move it away first")
    emit(dict(what="start", selftest=SELF, N=L, state_is_ckpt_of_B384=True, ks=list(KS)))
    t1 = time.time()
    if SELF:
        rng = np.random.default_rng(1)
        Fh, Fl = s.residual(zh, zl)
        dh, dl = rng.standard_normal(L) * 1e-7, np.zeros(L)
        dh[-1] = 3e-12
        V = np.linalg.qr(rng.standard_normal((L, w // 2)))[0]
        sk, sd, info = np.linspace(2e-7, 2.6e-6, V.shape[1]), np.array([]), {}
        ek = ed = []
    else:
        dh, dl, Fh, Fl, pmin, pmax, info = newton_step(s, zh, zl, jac)         # junk_call's own sequence
        V, sk, sd = junk_subspace(s, w, delta_max, sigma_floor=sigma_floor)
        _, ek, ed = junk_subspace(s, w + edge, delta_max, sigma_floor=sigma_floor)
    emit(dict(what="step_built", s=round(time.time() - t1, 1), info=info, piv=None if SELF else [pmin, pmax], junk=int(V.shape[1]),
              wall_s=round(time.time() - T0, 1)))
    dh, dl, Fh, Fl = np.asarray(dh), np.asarray(dl), np.asarray(Fh), np.asarray(Fl)
    n0, m0 = rnorm(Fh, Fl), dd_norm(Fh, Fl)
    full = dd_norm(dh, dl)
    d = dh + dl
    c = V.T @ d                                                  # coefficients of the removed directions in the full step
    sh = d - V @ c
    sl = np.zeros(L)
    # the reproduction check: the log line junk_call's caller printed for call 5, rebuilt from this step
    j = dict(junk=int(V.shape[1]), junk_sigma=[float(x) for x in sk], weak_kept_sigma=[float(x) for x in sd], dz_full=full,
             junk_edge_sigma=sorted(float(x) for x in list(ek) + list(ed)))
    line = (f"junk-frozen step: {j['junk']} directions removed (sigma " + ", ".join(f"{x:.1e}" for x in j["junk_sigma"])
            + "), weak ones with Delta content solved (" + ", ".join(f"{x:.1e}" for x in j["weak_kept_sigma"])
            + f"); max|dz| {j['dz_full']:.3e} " + "" + "" + "; edge window (" + ", ".join(f"{x:.2e}" for x in j["junk_edge_sigma"]) + ")")
    old = [ln[9:].rstrip("\n") for ln in open(os.path.join(B, BASE + ".log")) if "junk-frozen step" in ln][-1]
    emit(dict(what="reproduces_call5_log_line", same=(line == old), selftest_expected_false=SELF, line=line[:200], old=old[:200]))
    np.savez(os.path.join(OUT, "c5_steps.npz"), zh=zh, zl=zl, dz_full_h=dh, dz_full_l=dl, dz_kept=sh, V=V, junk_sigma=np.asarray(sk),
             weak_kept_sigma=np.asarray(sd), Fh=Fh, Fl=Fl)
    # 1. the steps
    gram = float(np.abs(V.T @ V - np.eye(V.shape[1])).max())
    emit(dict(what="steps", full=vec(dh, dl), kept=vec(sh), removed=vec(V @ c), F_state4=dict(two=n0, max=m0),
              V_orthonormal_err=gram, delta_removed_sum=float(sum(c * V[-1, :])), delta_full_minus_kept=float(d[-1] - sh[-1])))
    # 4. the removed directions
    emit(dict(what="directions", sigma=[float(x) for x in sk], coef=[float(x) for x in c], delta_row=[float(x) for x in V[-1, :]],
              delta_part=[float(x) for x in c * V[-1, :]], max_part=[float(np.abs(c[i] * V[:, i]).max()) for i in range(V.shape[1])]))

    def lin(uh, ul):
        t2 = time.time()
        jh, jl = s.jvp(zh, zl, uh, ul, cut=True)[:2]
        jh, jl = np.asarray(jh), np.asarray(jl)
        rh, rl = dd_add(Fh, Fl, jh, jl)
        return jh, jl, dict(F_plus_Jdz_2=rnorm(rh, rl), F_plus_Jdz_max=dd_norm(rh, rl), Jdz_2=rnorm(jh, jl), Jdz_max=dd_norm(jh, jl),
                            s=round(time.time() - t2, 1))

    # 2. the linear model, with the exact Jacobian product
    jkh, jkl, lk = lin(sh, sl)
    emit(dict(what="linear_model_kept", **lk, ratio_2=lk["F_plus_Jdz_2"] / n0, ratio_max=lk["F_plus_Jdz_max"] / m0))
    jfh, jfl, lf = lin(dh, dl)
    emit(dict(what="linear_model_full", **lf, ratio_2=lf["F_plus_Jdz_2"] / n0, ratio_max=lf["F_plus_Jdz_max"] / m0))
    rh, rl = dd_add(jfh, jfl, -jkh, -jkl)
    emit(dict(what="J_of_removed_part", two=rnorm(rh, rl), max=dd_norm(rh, rl)))
    # 3. |F| along both steps, t = 0 twice
    T0h, T0l = s.residual(zh, zl)
    emit(dict(what="t0_a", F2=rnorm(T0h, T0l), Fmax=dd_norm(T0h, T0l), same_bits_as_newton_step_F=bool(np.array_equal(T0h, Fh) and np.array_equal(T0l, Fl))))
    T0h, T0l = s.residual(zh, zl)
    emit(dict(what="t0_b", F2=rnorm(T0h, T0l), Fmax=dd_norm(T0h, T0l)))
    fd = {}
    for name, (uh, ul) in (("kept", (sh, sl)), ("full", (dh, dl))):
        for k in KS:
            t = 2.0 ** -k
            t2 = time.time()
            th, tl = dd_add(zh, zl, uh * t, ul * t)
            Th, Tl = s.residual(th, tl)
            n1 = rnorm(Th, Tl)
            emit(dict(what="trial", step=name, k=k, t=t, F2=n1, Fmax=dd_norm(Th, Tl), F2_over_F2_0=n1 / n0,
                      armijo=bool(np.isfinite(n1) and n1 <= (1 - 1e-4 * t) * n0), s=round(time.time() - t2, 1)))
            if k == KS[-1]:
                fd[name] = dd_add(Th, Tl, -Fh, -Fl)
    # the product against the residual's own difference at the smallest t, and the control with the other step's product
    t = 2.0 ** -KS[-1]
    for name, (jh, jl), (xh, xl) in (("kept", (jkh, jkl), (jfh, jfl)), ("full", (jfh, jfl), (jkh, jkl))):
        dFh, dFl = fd[name]
        rt = np.sqrt(np.sum((np.asarray(dFh) + np.asarray(dFl) - t * (jh + jl)) ** 2)) / np.sqrt(np.sum((t * (jh + jl)) ** 2))
        rw = np.sqrt(np.sum((np.asarray(dFh) + np.asarray(dFl) - t * (xh + xl)) ** 2)) / np.sqrt(np.sum((t * (xh + xl)) ** 2))
        emit(dict(what="jvp_vs_difference", step=name, t=t, rel_diff_own_product=float(rt), rel_diff_other_steps_product=float(rw),
                  control_fires=bool(rw > 10 * rt)))
    # beyond the order: where F sits relative to the removed directions' image (J v_i, one product each)
    cols, nrm = [], []
    for i in range(min(V.shape[1], 3 if SELF else 99)):
        if time.time() - T0 > 12600:
            emit(dict(what="Jv_skipped", i=i, why="elapsed above 12600 s of the 14400 s cap"))
            break
        t2 = time.time()
        vh, vl = s.jvp(zh, zl, V[:, i].copy(), np.zeros(L), cut=True)[:2]
        v = np.asarray(vh) + np.asarray(vl)
        cols.append(v)
        nrm.append(float(np.linalg.norm(v)))
        emit(dict(what="Jv", i=i, sigma_ritz=float(sk[i]), norm_Jv=nrm[-1], F_dot_unit_Jv=float(np.dot(np.asarray(Fh) + np.asarray(Fl), v) / nrm[-1]),
                  s=round(time.time() - t2, 1)))
    if not cols:
        emit(dict(what="end", wall_s=round(time.time() - T0, 1)))
        return zh, zl, [dict(it=0, F=m0, failed="recorded", Delta=float(zh[-1]), t=round(time.time() - T0, 1))]
    Q = np.linalg.qr(np.array(cols).T / np.array(nrm))[0]
    Fv = np.asarray(Fh) + np.asarray(Fl)
    emit(dict(what="F_in_image_of_removed", proj_two=float(np.linalg.norm(Q.T @ Fv)), F_two=n0, frac=float(np.linalg.norm(Q.T @ Fv) / n0),
              cond_of_normalized_Jv=float(np.linalg.cond(np.array(cols).T / np.array(nrm)))))
    emit(dict(what="end", wall_s=round(time.time() - T0, 1)))
    return zh, zl, [dict(it=0, F=m0, failed="recorded", Delta=float(zh[-1]), t=round(time.time() - T0, 1))]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for ext in ("_ckpt.npz", ".jsonl"):
        shutil.copy(os.path.join(B, BASE + ext), os.path.join(OUT, BASE + ext))
    pilot.junk_call = rec_call
    sys.argv = ["pilot.py", os.path.join(B, "start", "k384bw56s_M384.npz"), OUT, "--tag", "k384bw56", "--threads", "10",
                "--tol", "1e-26", "--min_cut", "0", "--gate_calls", "3", "--gate_F", "1e-3", "--it_max", "8",
                "--junk", "24", "--junk_edge", "8", "--junk_sigma_floor", "1e-12"]
    pilot.main()
