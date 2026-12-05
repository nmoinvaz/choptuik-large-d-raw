#!/usr/bin/env python3
"""#1203 follow-on: re-converge a mapped state by Newton on its matched plan, then read the matched residual and the
outward one on the new state's own plans.

    ~/venv-i1157/bin/python -u newton_matched.py STATE.npz OUT_DIR [--threads=6] [--hmax=0.05] [--ncalls=4]
                                                [--stored_fm=3.1368892117998206e-27] [--mutate=skip|tamper]

Writes OUT_DIR/newton.jsonl (one row per call, then a verdict row) and OUT_DIR/states/<name>_matchednewton.npz. The
design and the stop rules are in criteria_followon.md (the Newton test). Exit 0 when every check holds, 1 otherwise.

Checks (each of which can fail):
  A  the stored state's F_m on its own matched plan reproduces --stored_fm to 1e-6 relative
  B  F_m of the new state on its own matched plan is below 1e-27 (win2's bar)
  C  F_out of the new state on its own outward plan is below 1e-27 (the amended acceptance's check 4)
Controls: --mutate=skip takes no Newton step (B must fail); --mutate=tamper adds 1e-12 to the state's Delta before
anything is read (A must fail).
The floor rule: a call that cuts max|F_m| by less than 10x ends the run; at most --ncalls calls; tolerance 1e-28."""
import json
import os
import sys
import time

HP = os.path.expanduser("~/Source/choptuik-i1203/hp")
sys.path.insert(0, HP)
import numpy as np  # noqa: E402

import mode_matched as MM  # noqa: E402
import tau_map_gain as T  # noqa: E402
from raw_out import require_raw  # noqa: E402

args, o = MM.opts_args(sys.argv[1:])
STATE, OUT = args[0], args[1]
mut = o.get("mutate")
ncalls = int(o.get("ncalls", 4))
stored_fm = float(o.get("stored_fm", 3.1368892117998206e-27))
TOL = 1e-28
BAR = 1e-27
os.makedirs(os.path.join(OUT, "states"), exist_ok=True)
JL = os.path.join(OUT, "newton.jsonl")
require_raw(JL, os.path.join(OUT, "states", "x.npz"))
t_start = time.time()


def emit(row):
    with open(JL, "a") as fh:
        fh.write(json.dumps(row) + "\n")


def say(msg):
    print(f"{time.strftime('%H:%M:%S', time.gmtime())} {msg}", flush=True)


bad = []


def check(name, ok, text):
    say(f"{'ok  ' if ok else 'FAIL'} {name}: {text}")
    emit(dict(kind="check", name=name, ok=bool(ok), text=text))
    if not ok:
        bad.append(name)


case = MM.Case(STATE, o, log=say)
zh, zl, meta = case.zh, case.zl, case.meta
if mut == "tamper":
    zh = np.array(zh)
    zh[-1] += 1e-12
    case.mat.set_segs(case.segs_m)
    case.F_m = MM.residual_max(case.mat, zh, zl)
    say(f"mutate=tamper: Delta + 1e-12, F_m now {case.F_m:.3e}")
F_m0, F_out0 = case.F_m, case.F_out
emit(dict(kind="start", state=os.path.basename(STATE), D=meta["D"], M=case.M, F_m=F_m0, F_out=F_out0, m=case.m,
          steps_m=sum(len(g) - 1 for g in case.segs_m), mutate=mut))
check("A stored F_m reproduced", abs(F_m0 - stored_fm) <= 1e-6 * stored_fm, f"F_m {F_m0!r} against stored {stored_fm!r}")

s = case.mat
s.set_segs(case.segs_m)
z0h, z0l = np.array(zh), np.array(zl)
F_prev = F_m0
n_done = 0
for k in range(ncalls if mut != "skip" else 0):
    hist = []
    zh, zl, ok = T.newton_f64(s, zh, zl, TOL, 1, hist)
    F_now = MM.residual_max(s, zh, zl)
    h = hist[-1] if hist else {}
    n_done += 1
    emit(dict(kind="call", it=k, F_before=F_prev, F_after=F_now, dz=h.get("dz"), lam=h.get("lam"), converged=bool(ok),
              failed=h.get("failed"), t_step=h.get("t_step"), wall=round(time.time() - t_start, 1)))
    say(f"call {k}: max|F_m| {F_prev:.3e} -> {F_now:.3e} (|dz| {h.get('dz')}, step {h.get('lam')}, failed {h.get('failed')}), "
        f"wall {time.time() - t_start:.0f} s")
    if h.get("failed"):
        break
    cut = F_prev / F_now if F_now > 0 else float("inf")
    F_prev = F_now
    if ok or F_now < TOL:
        break
    if cut < 10:
        say(f"floor: the call cut F_m by {cut:.2f}x (below 10x): stop")
        break

dz = np.abs((zh - z0h) + (zl - z0l))                  # difference the parts first: an f64 sum zh + zl drops the low part
new = os.path.join(OUT, "states", os.path.splitext(os.path.basename(STATE))[0] + "_matchednewton.npz")
segs_out = MM.planned(case.out, zh, zl, case.hmax)
T.save_state(new, zh, zl, meta, case.M, tuple(meta["map"]) if meta.get("map") else None, segs_out)
say(f"saved {new}; max|dz| {dz.max():.3e}, Delta {zh[-1]!r} (stored {z0h[-1]!r}, change {float(zh[-1] - z0h[-1]) + float(zl[-1] - z0l[-1]):+.3e})")
case2 = MM.Case(new, o, log=say)
check("B F_m of the new state on its own matched plan", case2.F_m < BAR, f"F_m {case2.F_m:.3e} (bar {BAR:.0e}), was {F_m0:.3e}, {n_done} call(s)")
check("C F_out of the new state on its own outward plan", case2.F_out < BAR, f"F_out {case2.F_out:.3e} (bar {BAR:.0e}), was {F_out0:.3e}")
emit(dict(kind="verdict", new_state=new, F_m_before=F_m0, F_m_after=case2.F_m, F_out_before=F_out0, F_out_after=case2.F_out,
          max_dz=float(dz.max()), dDelta=float(zh[-1] - z0h[-1]) + float(zl[-1] - z0l[-1]), calls=n_done, mutate=mut,
          ok=not bad, seconds=round(time.time() - t_start, 1)))
say(f"newton_matched{' --mutate=' + mut if mut else ''}: {'PASS' if not bad else 'FAIL'} in {time.time() - t_start:.0f} s")
sys.exit(1 if bad else 0)
