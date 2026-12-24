"""7's M 32 state at D 66 (seven/7_D66.npz, from I1326-ladder) on M 48 with hmob 0, its tail tied by 6's M 48 own ratios,
interpolated in D between states/own63 and states/own74 (the ties.json files). Writes seven/start_7_66.npz."""
import json
import sys
sys.path.insert(0, "D:/choptuik-ladder8/hp")
import numpy as np
from form_s import resample_s
from ladder_reduce import C, with_tail
from octo_corrector import load_o, save_o

z, m = load_o("seven/7_D66.npz")
z = [np.asarray(p) for p in z[:4]]
up = resample_s(load_o("seven/7_D66.npz")[0], int(m["M"]), 48, len(m["nodes"]))
a, b = (json.load(open(f"states/{d}/ties.json"))["ties"] for d in ("own63b", "own74"))
t = (66 - 63) / (74 - 63)
q = {n: [(1 - t) * float(a[n][i]) + t * float(b[n][i]) for i in (0, 1)] for n in a}
up, _ = with_tail([C(np.asarray(p)) for p in up[:4]], 48, 5, 23, ratios=q)
meta = dict(m, M=48, hmob=0.0, kfreeze=5)
save_o("seven/start_7_66.npz", [np.asarray(p) for p in up] + [np.zeros(len(up[0]))] * 4, meta)
print("start_7_66.npz written, nodes", list(m["nodes"]), "Delta", float(sum(np.asarray(p)[-1] for p in up[::-1])))
