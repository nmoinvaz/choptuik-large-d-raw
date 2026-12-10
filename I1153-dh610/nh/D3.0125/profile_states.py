import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-1153-nh/hp/i1153")
import numpy as np
import pilot
from hpkernel.driver import load
R = "/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/nh/"
out = {}
for tag, p in [("3.0150r","D3.015/nh3150r_D3.0150_M320.npz"),("3.0145hr","D3.0145h/nh3145hr_D3.0145_M320.npz"),("3.0140r","D3.0140/nh3140r_D3.0140_M320.npz"),("3.0135r","D3.0135/nh3135r_D3.0135_M320.npz"),("3.0130r","D3.0130/nh3130r_D3.0130_M320.npz")]:
    zh, zl, meta, segs_t, iv = pilot.start_state(*load(R + p))
    ch = pilot.Chart(zh, zl, meta, 2, 1.45e-3, 5.5, 0, 1e-30, 0.05, segs_t, iv, lambda m: None)
    pr = ch.profile(zh, zl)
    out[tag] = {k: pr[k] for k in ("steps", "margin_min", "margin_xi", "margin_theta_index", "gap_min", "gap_xi", "gap_theta_index", "mean_min", "mean_xi", "end_rel")}
    print(tag, json.dumps(out[tag]), flush=True)
json.dump(out, open(R + "D3.0125/profile_converged.json", "w"), indent=1)
