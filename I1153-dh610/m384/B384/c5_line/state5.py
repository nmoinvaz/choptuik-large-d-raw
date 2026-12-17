#!/usr/bin/env python3
"""c5_line (t5 m483): state 5 = B384's state 4 + dz_full of call 5's step, one residual, no Jacobian.

    cd ~/Source/choptuik-m384/hp && PYTHONPATH=$HOME/Source/scratch1153/overlay_floor \
        ~/Source/venv-1153/bin/python3 -u <this folder>/state5.py [--selftest]

pilot.py's own main resumes from a copy of state 4's checkpoint (in s5_pilot/, as probe_t0 and probe_full did), and its
junk_call is replaced by the formation of state 5 from c5_steps.npz (dd_add on the stored double-double step), one
s.residual, and the files. The bar was fixed by t5 before the run: max|F| <= 1e-15 and |Delta(5) - Delta(4)| <= 1e-12 confirm
that state 4 had converged. --selftest runs the bars and the formation check on planted numbers, without the solver.
Output: B384/state5_k384bw56_D3.009156_M384.{npz,json} (beside state 4, which is unchanged) and state5.json here.
"""
import json
import os
import shutil
import sys
import time
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.dirname(HERE)
OUT = os.path.join(HERE, "s5_pilot")
HPW = os.path.expanduser("~/Source/choptuik-m384/hp")
sys.path.insert(0, os.path.join(HPW, "i1153"))
import numpy as np  # noqa: E402

BASE = "k384bw56_D3.009156_M384"
M320 = os.path.expanduser("~/Source/raw-m384/I1153-mm5/frontier/h22/W56/nh30915625h22w_D3.009156_M320.json")
BAR_F, BAR_DELTA, BAR_FORM = Decimal("1e-15"), Decimal("1e-12"), 1e-30   # t5's bars; the formation check, relative to max|z|


def bars(Fmax, dDelta, form_err_rel):
    """(name, passed) for each bar; dDelta is Delta(5) - Delta(4) as a Decimal"""
    return [("max|F| <= 1e-15", Decimal(Fmax) <= BAR_F), ("|Delta(5) - Delta(4)| <= 1e-12", abs(dDelta) <= BAR_DELTA),
            ("formation: state 5 - state 4 equals dz_full", form_err_rel <= BAR_FORM)]


def selftest():
    cases = [("state 4's own numbers (the F bar must fail)", 2.2249508322830444e-12, Decimal(0), 0.0, [False, True, True]),
             ("planted dDelta 2e-12 (the Delta bar must fail)", 1e-17, Decimal("2e-12"), 0.0, [True, False, True]),
             ("planted formation error (its check must fail)", 1e-17, Decimal("1e-14"), 1e-20, [True, True, False]),
             ("the forecast numbers (all pass)", 2.18e-17, Decimal("-1.51e-14"), 1e-33, [True, True, True])]
    bad = 0
    for name, F, dd, fe, want in cases:
        got = [p for _, p in bars(F, dd, fe)]
        ok = got == want
        print(("ok    " if ok else "WRONG ") + f"{name}: {got}")
        bad += not ok
    return 1 if bad else 0


def state5(s, zh, zl, tol, w, delta_max, keep=False, max_halvings=10, jac="f64", edge=0, sigma_floor=0.0):
    from hpkernel.driver import dd_add, dd_norm, rnorm, save
    ck = np.load(os.path.join(B, BASE + "_ckpt.npz"), allow_pickle=True)    # the original run's file, not the copy
    zh, zl = np.asarray(zh), np.asarray(zl)
    if not (np.array_equal(zh, ck["zh"]) and np.array_equal(zl, ck["zl"])):
        raise SystemExit("state5: the state the pilot resumed is not B384's checkpoint")
    st = np.load(os.path.join(HERE, "c5_steps.npz"))
    if not (np.array_equal(st["zh"], zh) and np.array_equal(st["zl"], zl)):
        raise SystemExit("state5: c5_steps.npz does not hold B384's state 4")
    dh, dl = st["dz_full_h"], st["dz_full_l"]
    th, tl = dd_add(zh, zl, dh, dl)                              # as probe_full's t = 1 trial: uh * 1.0 is uh
    bh, bl = dd_add(th, tl, -zh, -zl)
    form = float(np.abs((bh - dh) + (bl - dl)).max() / np.abs(zh).max())
    nudge = np.zeros_like(zh)
    nudge[7] = 1e-20                                             # a planted nudge, below an ulp of th: the check must see it
    nh, nl = dd_add(th, tl, nudge, 0 * nudge)
    nbh, nbl = dd_add(nh, nl, -zh, -zl)
    control = float(np.abs((nbh - dh) + (nbl - dl)).max() / np.abs(zh).max())
    t1 = time.time()
    Fh, Fl = s.residual(th, tl)                                  # the one residual
    wall = time.time() - t1
    F2, Fmax = float(rnorm(Fh, Fl)), float(dd_norm(Fh, Fl))
    dec = lambda hi, lo: Decimal(float(hi)) + Decimal(float(lo))
    D4, D5, D320 = dec(zh[-1], zl[-1]), dec(th[-1], tl[-1]), Decimal(json.load(open(M320))["Delta_str"])
    res = dict(F2=F2, Fmax=Fmax, Delta5=str(D5), Delta4=str(D4), Delta320=str(D320), Delta5_minus_Delta4=str(D5 - D4),
               Delta384_minus_Delta320=str(D5 - D320), Delta4_minus_Delta320=str(D4 - D320), formation_err_rel=form,
               formation_control_err_rel=control, residual_s=round(wall, 1), N=int(zh.size))
    res["bars"] = {name: bool(p) for name, p in bars(Fmax, D5 - D4, form)}
    res["control_formation_fails"] = not bars(Fmax, D5 - D4, control)[2][1]
    res["bars_met"] = all(res["bars"].values())
    t_full = [json.loads(ln) for ln in open(os.path.join(HERE, "c5_full.jsonl"))]
    t_full = next(r for r in t_full if r.get("what") == "trial" and r["step"] == "full" and r["k"] == 0)
    res["same_as_c5_full_t1"] = dict(F2=F2 == t_full["F2"], Fmax=Fmax == t_full["Fmax"], F2_rec=t_full["F2"], Fmax_rec=t_full["Fmax"])
    npz = os.path.join(B, "state5_" + BASE + ".npz")
    if os.path.exists(npz):
        raise SystemExit("state5: " + npz + " exists; move it away first")
    save(npz, th, tl, dict(what="B384 state 4 + dz_full of call 5 (t5 m483); not a pilot state", F=Fmax, F2=F2, Delta_str=str(D5)))
    json.dump(res, open(os.path.join(B, "state5_" + BASE + ".json"), "w"), indent=1)
    json.dump(res, open(os.path.join(HERE, "state5.json"), "w"), indent=1)
    print(json.dumps(res, indent=1), flush=True)
    return zh, zl, [dict(it=0, F=Fmax, failed="state5", Delta=float(zh[-1]), t=0.0)]


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    import pilot  # noqa: E402
    os.makedirs(OUT, exist_ok=True)
    for ext in ("_ckpt.npz", ".jsonl"):
        shutil.copy(os.path.join(B, BASE + ext), os.path.join(OUT, BASE + ext))
    pilot.junk_call = state5
    sys.argv = ["pilot.py", os.path.join(B, "start", "k384bw56s_M384.npz"), OUT, "--tag", "k384bw56", "--threads", "10",
                "--tol", "1e-26", "--min_cut", "0", "--gate_calls", "3", "--gate_F", "1e-3", "--it_max", "8",
                "--junk", "24", "--junk_edge", "8", "--junk_sigma_floor", "1e-12"]
    pilot.main()
