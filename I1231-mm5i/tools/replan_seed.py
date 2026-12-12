"""Replan every segment of a tilted M-resampled seed at the seed itself and write the plan into its meta.

build_seed_tilt.py keeps the M 384 plan. The outer segments' steps are too coarse for M 512: the residual of segments 13 to 19 is
not finite on it (D 3.04335: 14336 of 45057 entries, max finite |F| 1.78e-6). pilot.py --replan replans only the valley segment.
The plan is Solver.plan(zh, zl, tol_step, hmax), the call pilot.py's Chart.replan makes, for all segments; pilot's flags 1e-30, 0.05.
Exit 1 if the residual on the new plan is not finite or |F| is not below --max_F (1e-4). --mutate=1 keeps the stored plan: exits 1.
usage: replan_seed.py IN.npz OUT.npz [--mutate=1] [--tol_step 1e-30] [--hmax 0.05] [--max_F 1e-4]
"""
import argparse, json, os, sys
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("inp"), ap.add_argument("out")
ap.add_argument("--mutate", type=int, default=0)
ap.add_argument("--tol_step", type=float, default=1e-30)
ap.add_argument("--hmax", type=float, default=0.05)
ap.add_argument("--max_F", type=float, default=1e-4)
ap.add_argument("--threads", type=int, default=6)
a = ap.parse_args()
inp, out = os.path.abspath(a.inp), os.path.abspath(a.out)
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-i1231r6/hp/i1153"))
os.chdir(os.path.expanduser("~/Source/choptuik-i1231r6/hp/i1153"))
import pilot  # noqa: E402

zh, zl, meta, segs_t, iv = pilot.start_state(*pilot.load(inp), None, None, None, None)
ch = pilot.Chart(zh, zl, meta, a.threads, 1.45e-3, 5.5, 0, a.tol_step, a.hmax, segs_t, iv, print)
ch.set(0)
old = [len(g) - 1 for g in ch.segs]
segs = [list(g) for g in ch.segs] if a.mutate else [list(g) for g in ch.s.plan(zh, zl, a.tol_step, a.hmax)]
ch.s.set_segs(segs)
fh, fl = ch.s.residual(zh, zl)
f = np.asarray(fh) + np.asarray(fl)
bad, F = int((~np.isfinite(f)).sum()), float(np.abs(f[np.isfinite(f)]).max())
print(f"steps {old} -> {[len(g) - 1 for g in segs]}")
print(f"residual on the plan: {bad} of {f.size} entries not finite, max finite |F| {F:.3e}")
ok = bad == 0 and F < a.max_F
print("ok" if ok else "FAIL")
if ok:
    m = json.loads(str(np.load(inp, allow_pickle=True)["meta"]))
    m["segs"] = [[float(x) for x in g] for g in segs]
    m["state"] = os.path.basename(out)
    np.savez(out, zh=np.asarray(zh), zl=np.asarray(zl), meta=json.dumps(m))
    print(f"seed written {out}")
sys.exit(0 if ok else 1)
