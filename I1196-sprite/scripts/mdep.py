"""R of the disc at fixed D and x_a for the stored states at several M (is R a property of the solution or of the tau truncation?)
usage: mdep.py OUT.json   -- runs a fixed list of states"""
import json
import re
import sys

import numpy as np

sys.path.insert(0, "/home/sprite/out1196/scripts")
import analysis as An  # noqa: E402
import states as St  # noqa: E402
L = St.L
W = St.W
LIST = [  # (label, file, [x_a])
    ("D4 M48", W + "lowD_D4.0000_M48.npz", [0.02]), ("D4 M96", W + "d4hm_p1_D4.0000_M96.npz", [0.02]), ("D4 M128", W + "d4hm_p1_D4.0000_M128.npz", [0.02]),
    ("D3.7 M80", W + "highm15_D3.7000_M80.npz", [0.01, 0.02]), ("D3.7 M96", W + "highm15_D3.7000_M96.npz", [0.01, 0.02]),
    ("D3.7 M128", W + "highm15_D3.7000_M128.npz", [0.01, 0.02]), ("D3.7 M160", W + "highm15_D3.7000_M160.npz", [0.01, 0.02]),
    ("D3.7 M192", W + "highm15_D3.7000_M192.npz", [0.01, 0.02]), ("D3.7 M256", W + "highm15_D3.7000_M256.npz", [0.01, 0.02]),
    ("D3.1 M256", W + "lowDhm_x0.000313-0.95_D3.1000_M256.npz", [0.005, 0.01, 0.02]) if False else None,
    ("D3.05 M256", W + "lowDhm_x0.000157-0.975_D3.0500_M256.npz", [0.005, 0.01, 0.02]),
    ("D3.05 M320", W + "lowDhm_x0.000157-0.975_D3.0500_M320.npz", [0.005, 0.01, 0.02]),
    ("D3.05 M384", W + "lowDhm_x0.000157-0.975_D3.0500_M384.npz", [0.005, 0.01, 0.02]),
    ("D3.045 M320", "/home/sprite/out1193/data/raw_T82/lowDhm_x0.000157-0.975_D3.0450_M320.npz", [0.005, 0.01, 0.02]),
    ("D3.045 M384", "/home/sprite/out1193/data/raw_T82/lowDhm_x0.000157-0.975_D3.0450_M384.npz", [0.005, 0.01, 0.02]),
]
rows = []
for item in LIST:
    if item is None:
        continue
    lab, f, xs = item
    try:
        S = L.load(f)
    except FileNotFoundError:
        print(lab, "missing", flush=True)
        continue
    S["key"] = lab
    S["mr"] = St.Marcher(S["D"], S["M"], S["Delta"])
    segs = S["meta"].get("segs")
    segs = json.loads(segs) if isinstance(segs, str) else (segs or [])
    # steps of hp's plan in the segment ending at 0.02 (the band 0.01 -> 0.02) and at 0.01
    nodes = [n["x"] for n in S["nodes"]]
    nsteps = {}
    for sg in segs:
        for xx in (0.005, 0.01, 0.02):
            if abs(sg[-1] - xx) < 1e-12:
                nsteps[xx] = len(sg) - 1
    for x in xs:
        nd = St.node_at(S, x)
        if nd is None:
            continue
        r, P = An.analyze(S, nd, K=300)
        h = r["head"]
        rows.append(dict(label=lab, D=S["D"], M=S["M"], x=x, R=h["R"], phi=h["phi"], g=r["g"], kappa_R=r["R_omega_over_g"], flag_x0=r["flag_x0"], beta_p=r["beta_p"],
                         plan_steps_into_x=nsteps.get(x), est_spread=r["estimator_spread"], ds=r["fields"]["all"]["ds_half"]))
        print("%-12s M %3d x_a %.3f R %.4e phi %.3f g %.3e R*om/g %.4f flag_x0 %s | hp plan steps in the segment ending here: %s | beta_p %.3f" % (
            lab, S["M"], x, h["R"], h["phi"], r["g"], r["R_omega_over_g"], r["flag_x0"], nsteps.get(x), r["beta_p"]), flush=True)
json.dump(rows, open(sys.argv[1], "w"), indent=1, default=float)
