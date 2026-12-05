"""Planted control in double-double (#1199 step 1): chain the dd Taylor steps (order kt) along hp's stored tilted plan from node 0.01 to node 0.02
and compare with the stored node 0.02 (both words). Bar (written before the run): 1e-20 relative per field. The stored state closes its own
plan to 3e-31 in hp's arithmetic; the bar is 1e-20 because h and h' enter as float64 values computed here with numpy's FFT, which may differ from
hp's by an ulp (a change dh of 1e-20 moves the end node by about 1e-3 dh/h ~ 1e-19 relative at most), so the chain is tested to a precision far
beyond float64 but not to hp's own 3e-31. The control --mutate=nochart must exceed the bar.
usage: chain_dd.py STATE.npz OUT.json [--mutate=m] [--K=36] [--n=2] [--ckpt=FILE] [--maxsec=1000] [--stop=N]"""
import json
import sys
import time

import numpy as np

sys.path.insert(0, "/home/sprite/out1199/scripts")
sys.path.insert(0, "/home/sprite/out1193/scripts")
import e1lib as L  # noqa: E402
import mpw as Q  # noqa: E402
import warp as W  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=") for a in sys.argv[1:] if a.startswith("--"))
path, out = args[0], args[1]
mut = opt.get("mutate", "")
K = int(opt.get("K", 36))
nparts = int(opt.get("n", 2))
bar = float(opt.get("bar", "1e-20"))
maxsec = float(opt.get("maxsec", 1000))
S = L.load(path)
Sd = Q.load_dd(path)
A = Q.Arith(nparts)
M, D = Sd["M"], Sd["D"]
segs = Sd["meta"]["segs"]
b = [i for i in range(len(Sd["nodes"]) - 1) if abs(Sd["nodes"][i]["x"] - W.XA) < 1e-12][0]
xs = segs[b]
tilt = W.make_tilt(S)
n0, n1 = Sd["nodes"][b], Sd["nodes"][b + 1]
ck = opt.get("ckpt")
i0 = 0
st = dict(x=n0["x"], p=A.pad(n0["p"]), m=A.pad(n0["m"]), a=A.pad(n0["a"]), c=A.pad(n0["c"]))
if ck:
    try:
        z = np.load(ck)
        i0 = int(z["i"])
        st = dict(x=float(z["x"]), p=z["p"], m=z["m"], a=z["a"], c=z["c"])
        print("resumed at step %d" % i0, flush=True)
    except FileNotFoundError:
        pass
stop = int(opt.get("stop", len(xs) - 1))
t0 = time.time()
Dmx = Q.dmat_mp(A, M)
print("Dm %.0fs; %d steps in the plan, from %d" % (time.time() - t0, len(xs) - 1, i0), flush=True)
t0 = time.time()
i = i0
while i < min(stop, len(xs) - 1):
    st["x"] = xs[i]
    st, P = Q.step_mp(A, D, Sd["Delta"], st, xs[i + 1], K, tilt, mut)
    i += 1
    if ck and (i % 25 == 0 or time.time() - t0 > maxsec):
        np.savez(ck, i=i, x=st["x"], p=st["p"], m=st["m"], a=st["a"], c=st["c"])
    if i % 100 == 0:
        print("step %d/%d  %.0fs" % (i, len(xs) - 1, time.time() - t0), flush=True)
    if time.time() - t0 > maxsec:
        print("time cap at step %d: checkpoint written, rerun to resume" % i, flush=True)
        sys.exit(3)
if i < len(xs) - 1:
    print("stopped at step %d (--stop)" % i)
    sys.exit(3)
err = {}
for q in "pmac":
    d = A.sub(st[q], A.pad(n1[q]))
    ref = np.max(np.abs(n1[q][0]))
    err[q] = float(np.max(np.abs(d[0] + d[1])) / ref)
worst = max(err.values())
res = dict(state=path.split("/")[-1], D=D, M=M, n=nparts, K=K, steps=len(xs) - 1, mutate=mut or "none", err=err, worst=worst, bar=bar, seconds=time.time() - t0)
json.dump(res, open(out, "w"), indent=1)
print("%s M %d dd chain, %d steps, K %d, mutate=%s: worst relative error %.2e (p %.1e m %.1e a %.1e c %.1e), bar %.0e [%.0fs]" % (
    res["state"], M, len(xs) - 1, K, mut or "none", worst, err["p"], err["m"], err["a"], err["c"], bar, time.time() - t0))
print("RESULT mutate=%s: %s" % (mut or "none", "within bar" if worst <= bar else "EXCEEDS bar"))
sys.exit(0 if worst <= bar else 1)
