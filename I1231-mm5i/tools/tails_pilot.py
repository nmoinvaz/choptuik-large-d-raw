"""Series tails (lowD_dd.tails, as i1231/fail_tails.py) of a state saved by hp/i1153/pilot.py, on its own tilted chart built by
pilot.Chart from the state's meta (plan, iv, A, kappa), and |F| recomputed on that chart. The control reads the same state with a
much smaller ks (--ks_ctl); its horizon tail must exceed 1e-12.
    python tails_pilot.py STATE.npz OUT.json [--threads N] [--ks_ctl 40]
exit 1 if the recomputed |F| differs from the state's stored value by more than a factor 2, or the control's tail_h <= 1e-12."""
import json
import os
import sys

HP = os.path.expanduser("~/Source/choptuik-i1231r6/hp")
sys.path[:0] = [HP, os.path.join(HP, "i1153")]
import numpy as np  # noqa: E402
import lowD_dd  # noqa: E402
import pilot  # noqa: E402
from hpkernel.driver import load  # noqa: E402

a = sys.argv
state, out = a[1], a[2]
threads = int(a[a.index("--threads") + 1]) if "--threads" in a else 2
ks_ctl = int(a[a.index("--ks_ctl") + 1]) if "--ks_ctl" in a else 40
zh, zl, meta, segs_t, iv = pilot.start_state(*load(state))
M = int(meta["M"])


def read(ks):
    m = dict(meta, ks=ks)
    ch = pilot.Chart(zh, zl, m, threads, float(meta["A"]), float(meta["kappa"]), 0, 1e-30, 0.05, segs_t, iv, print)
    tc, th = lowD_dd.tails(ch.s, zh, zl, ch.nodes, M)
    return ch.F(zh, zl), tc, th, ch.kc, ch.ks


F, tc, th, kc, ks = read(int(meta["ks"]))
Fc, tcc, thc, _, ksc = read(ks_ctl)
rec = json.load(open(os.path.splitext(state)[0] + ".json")) if os.path.exists(os.path.splitext(state)[0] + ".json") else None
res = dict(state=os.path.basename(state), D=float(meta["D"]), M=M, tail_c=tc, tail_h=th, F=F, ks=ks, kc=kc, iv=iv,
           control=dict(ks=ksc, tail_c=tcc, tail_h=thc, F=Fc), tool=os.path.abspath(__file__), threads=threads,
           pilot_rev=pilot.git_rev(), note="tails: max over the last 3 orders of the scaled series terms (lowD_dd.tails)")
Fs = float(rec["F"]) if rec and "F" in rec else None
res.update(has_h_x="h_x" in meta and "hp_x" in meta, F_bit_equal=(Fs is not None and F == Fs))
ok = thc > 1e-12 and (Fs is None or 0.5 * Fs <= F <= 2 * Fs)
res.update(F_stored=Fs, ok=bool(ok))
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res, indent=1))
sys.exit(0 if ok else 1)
