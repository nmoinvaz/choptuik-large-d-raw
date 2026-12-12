"""|F| of a pilot.py state on its own tilted chart, the same way on every kernel.
    [PYTHONPATH=SITE] python eval_F.py HPDIR STATE.npz OUT.json [--threads N]
HPDIR is the worktree's hp/ (its pilot.py and lowD_dd.py); SITE (PYTHONPATH) holds the hpkernel under test, none means
the venv's. Reads |F| with pilot.start_state and pilot.Chart on the state's stored plan, as hp/i1153/pilot.py does."""
import json
import os
import sys

HPD = os.path.abspath(sys.argv[1])
sys.path[:0] = [HPD, os.path.join(HPD, "i1153")]
import hpkernel  # noqa: E402
import pilot  # noqa: E402
from hpkernel.driver import load  # noqa: E402
import multidouble  # noqa: E402

a = sys.argv
state, out = a[2], a[3]
threads = int(a[a.index("--threads") + 1]) if "--threads" in a else 4
if hasattr(pilot, "start_state"):
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(state))
else:  # a rev before start_state: its main() hands the saved plan and valley index to Chart the same way
    zh, zl, meta = load(state)
    segs_t, iv = [list(g) for g in meta["segs"]], int(meta["iv"])
ch = pilot.Chart(zh, zl, meta, threads, float(meta["A"]), float(meta["kappa"]), 0, 1e-30, 0.05, segs_t, iv, print)
F = float(ch.F(zh, zl))
rec = os.path.splitext(state)[0] + ".json"
Fs = json.load(open(rec)).get("F") if os.path.exists(rec) else None
res = dict(state=os.path.basename(state), D=float(meta["D"]), M=int(meta["M"]), F=F, F_stored=Fs, hpdir=HPD,
           pilot_rev=pilot.git_rev(), hpkernel=os.path.dirname(hpkernel.__file__), multidouble=os.path.dirname(multidouble.__file__),
           isa=hpkernel.isa(), threads=threads)
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res, indent=1))
