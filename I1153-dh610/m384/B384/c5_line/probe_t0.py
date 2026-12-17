#!/usr/bin/env python3
"""c5_line (t5 m479): |F| at B384's state 4 on call 5's plan and settings, evaluated twice, and once with Delta nudged.

    cd ~/Source/choptuik-m384/hp && PYTHONPATH=$HOME/Source/scratch1153/overlay_floor \
        ~/Source/venv-1153/bin/python3 -u <this folder>/probe_t0.py

pilot.py's own main runs on B384's start with the kit's flags, resuming from a copy of state 4's checkpoint in this
folder (its start fingerprint covers the plan and the flags: a mismatch makes it start from state 0 and the probe's
state check fails). Its junk_call is replaced by this probe, which does what the real call does first (residual at the
state, |F|_2 by rnorm) and does not build the Jacobian. Nothing of the kit is edited.
"""
import json
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.dirname(HERE)
HPW = os.path.expanduser("~/Source/choptuik-m384/hp")
sys.path.insert(0, os.path.join(HPW, "i1153"))
import pilot  # noqa: E402
import numpy as np  # noqa: E402
from hpkernel.driver import dd_add, dd_norm, rnorm  # noqa: E402

BASE = "k384bw56_D3.009156_M384"
CALL4 = {"F": 2.2249508322830444e-12, "F2": 2.2577139022208957e-11}   # B384 jsonl row 4: max|F|, and trial 1's |F|_2


def probe(s, zh, zl, tol, w, delta_max, keep=False, max_halvings=10, jac="f64", edge=0, sigma_floor=0.0):
    ck = np.load(os.path.join(B, BASE + "_ckpt.npz"), allow_pickle=True)    # the original run's file, not the copy
    ok = np.array_equal(np.asarray(zh), ck["zh"]) and np.array_equal(np.asarray(zl), ck["zl"])
    out = dict(state_is_ckpt_of_B384=bool(ok), N=int(np.asarray(zh).size), call4=CALL4, evals=[])
    if not ok:
        raise SystemExit("probe: the state the pilot resumed is not B384's checkpoint")
    zh0, zl0 = np.asarray(zh), np.asarray(zl)
    nudge = np.zeros_like(zh0)
    nudge[-1] = 1e-12                                            # Delta, the last unknown
    for name, (ah, al) in (("t0_a", (zh0, zl0)), ("t0_b", (zh0, zl0)), ("control_Delta+1e-12", dd_add(zh0, zl0, nudge, 0 * nudge))):
        t1 = time.time()
        Fh, Fl = s.residual(ah, al)
        e = dict(name=name, F2=float(rnorm(Fh, Fl)), Fmax=float(dd_norm(Fh, Fl)), s=round(time.time() - t1, 1))
        out["evals"].append(e)
        print(json.dumps(e), flush=True)
    a, b, c = out["evals"]
    out["t0_repeat_identical"] = a["F2"] == b["F2"] and a["Fmax"] == b["Fmax"]
    out["t0_matches_call4_record"] = dict(F2_rel=a["F2"] / CALL4["F2"] - 1, Fmax_rel=a["Fmax"] / CALL4["F"] - 1)
    out["control_changes_F2"] = c["F2"] != a["F2"]
    json.dump(out, open(os.path.join(HERE, "probe_t0.json"), "w"), indent=1)
    return zh, zl, [dict(it=0, F=a["Fmax"], failed="probe", Delta=float(zh0[-1]), t=0.0)]


if __name__ == "__main__":
    for ext in ("_ckpt.npz", ".jsonl"):
        shutil.copy(os.path.join(B, BASE + ext), os.path.join(HERE, BASE + ext))
    pilot.junk_call = probe
    sys.argv = ["pilot.py", os.path.join(B, "start", "k384bw56s_M384.npz"), HERE, "--tag", "k384bw56", "--threads", "10",
                "--tol", "1e-26", "--min_cut", "0", "--gate_calls", "3", "--gate_F", "1e-3", "--it_max", "8",
                "--junk", "24", "--junk_edge", "8", "--junk_sigma_floor", "1e-12"]
    pilot.main()
