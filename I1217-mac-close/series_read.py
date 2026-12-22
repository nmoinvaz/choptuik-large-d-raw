"""The centre series' terms at hp's own order (criteria.md, second reading).  python series_read.py HP_REPO IN OUT.json [--mutate]"""
import json, os, sys
repo, src, out = [s for s in sys.argv[1:] if not s.startswith("--")]
mutate = "--mutate" in sys.argv
sys.path.insert(0, os.path.join(repo, "hp", "i1153"))
import numpy as np
import pilot
from hpkernel.driver import load
P = "I1153-dh610/pilot/"
STATES = [("3.0425", "pilot_D3.0425_M320.npz"), ("3.0325", "p5x_D3.0325_M320.npz"), ("3.0310", "p5x_D3.0310_M320.npz"),
          ("3.0300 stopped", "p5x_D3.0300_M320_fail.npz"), ("3.0300 converged", "p5y_D3.0300_M320.npz")]
res = {}
for lab, f in STATES:
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(os.path.join(src, P + f)))
    ch = pilot.Chart(zh, zl, meta, 2, 0.00145, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
    s, M, x = ch.s, int(meta["M"]), float(meta["nodes"][0])
    h, l = s.series(zh, zl, 0, True)
    c = np.abs((np.asarray(h) + np.asarray(l)).reshape(-1, 4, M)).max(axis=(1, 2))
    k = np.arange(len(c))
    T = c * ((4 * x if mutate else x) / s.series_scale(0)) ** k
    r = [float(T[j + 8] / T[j]) for j in range(40, len(T) - 8)]
    # the series sums to the stored first node: the terms are those of the state's own layout
    res[lab] = dict(D=float(meta["D"]), M=M, orders=len(T) - 1, kc=int(meta["kc"]), x=x, T={str(j): float(T[j]) for j in (1, 8, 16, 24, 32, 40, 60, 80, len(T) - 1)},
                    worst_ratio=max(r))
    print(f"D {lab}: orders 0-{len(T) - 1}, T_24 {T[24]:.1e}, T_40 {T[40]:.1e}, T_{len(T) - 1} {T[-1]:.1e}, largest T_(k+8)/T_k on k 40-{len(T) - 9} {max(r):.1e}", flush=True)
four = [res[a] for a, _ in STATES[:4]]
last = [list(v["T"].values())[-1] for v in four]
out_ = "ruled out" if max(last) < 1e-15 and max(v["worst_ratio"] for v in four) < 0.5 else "supported" if last[3] >= 1e-10 and last[3] >= 10 * last[1] else "undecided"
print("hypothesis 1 at hp's order:", out_)
json.dump(dict(states=res, reading=out_, mutate=mutate), open(out, "w"), indent=1)
sys.exit(0 if out_ == "ruled out" else 1)
