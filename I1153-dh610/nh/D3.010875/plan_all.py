#!/usr/bin/env python3
"""#1153: a pilot state with every segment's plan replaced by the kernel's own plan at the state (F539: a plan stored for a lower M is
not the kernel's at this M), the valley segment's on the true chart.

    python3 -I plan_all.py IN.npz OUT.npz [--threads 4] [--tol_step 1e-30] [--hmax 0.05] [--A 1.45e-3] [--kappa 5.5]
    python3 -I plan_all.py IN.npz OUT.npz --mutate=stored|valley   (controls)

pilot.Chart sets the tilt and the stored plan and replans the valley segment on the true chart, keeping the others' stored plans. Here
the solver's own `plan(zh, zl, tol_step, hmax)` is then taken for every segment (valley: the tilted one) and written to OUT's meta['segs'];
arrays and the other meta keys are IN's. Checks, each exit 1 on failure: (1) OUT's segs equal a fresh kernel plan made from OUT (a fixed
point); (2) the arrays are IN's bit for bit; (3) the residual |F| on the new plan is finite. Printed: the steps per segment, stored
against new, and |F| on both plans. The controls run on the real input: --mutate=stored keeps IN's segs (check 1 must fail
when they differ from the kernel's), --mutate=valley takes the valley segment from the untilted plan (check 1 fails).
"""
import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.expanduser("~/Source/choptuik-1153-nh/hp/i1153")))
import pilot  # noqa: E402
from hpkernel.driver import dd_norm, load  # noqa: E402


def same(a, b):
    return len(a) == len(b) and all(len(x) == len(y) and np.array_equal(np.asarray(x, float), np.asarray(y, float)) for x, y in zip(a, b))


def make(path, out, threads, tol_step, hmax, A, kappa, mutate=""):
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(path))
    ch = pilot.Chart(zh, zl, meta, threads, A, kappa, 0, tol_step, hmax, segs_t, iv, print)
    s = ch.s
    old = [list(g) for g in meta["segs"]]
    Fh, Fl = s.residual(zh, zl)
    F_old = float(dd_norm(Fh, Fl))
    if mutate == "valley":
        ch.set(1)                          # the plan on the untilted field
    plan = [list(map(float, g)) for g in s.plan(zh, zl, tol_step, hmax)]
    if mutate == "valley":
        ch.set(0)
    if mutate == "stored":
        plan = old
    s.set_segs(plan)
    Fh, Fl = s.residual(zh, zl)
    F_new = float(dd_norm(Fh, Fl))
    # fixed point: the kernel's plan made at the state on its own plan
    again = [list(map(float, g)) for g in s.plan(zh, zl, tol_step, hmax)]
    ok = same(plan, again) and np.isfinite(F_new)
    z = np.load(path, allow_pickle=True)
    m = json.loads(str(z["meta"]))
    m["segs"] = plan
    m["plan_all"] = dict(tol_step=tol_step, hmax=hmax, A=A, kappa=kappa, steps_old=[len(g) - 1 for g in old], steps_new=[len(g) - 1 for g in plan])
    d = {k: z[k] for k in z.files}
    d["meta"] = np.array(json.dumps(m))
    np.savez(out, **d)
    w = np.load(out, allow_pickle=True)
    ok &= all(np.array_equal(z[k], w[k]) for k in z.files if k != "meta")
    print(f"steps per segment, stored: {[len(g) - 1 for g in old]}\n                   kernel: {[len(g) - 1 for g in plan]}")
    print(f"|F| on the stored plan {F_old:.4e}, on the kernel's {F_new:.4e}; fixed point {same(plan, again)}; plan changed {not same(old, plan)}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--tol_step", type=float, default=1e-30)
    ap.add_argument("--hmax", type=float, default=0.05)
    ap.add_argument("--A", type=float, default=1.45e-3)
    ap.add_argument("--kappa", type=float, default=5.5)
    ap.add_argument("--mutate", default="")
    a = ap.parse_args()
    ok = make(a.paths[0], a.paths[1], a.threads, a.tol_step, a.hmax, a.A, a.kappa, a.mutate)
    print("plan_all", "ok" if ok else "FAILED", f"(mutate {a.mutate or 'none'})")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
