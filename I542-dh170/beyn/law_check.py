#!/usr/bin/env python3
"""#542: the noise law floor ~ eps * (max |S^-1 b|)^2 against the planted runs (final/*.json), and the eps it requires.

The law is a scale, not a fit. It applies where rounding sets the floor: the clean run's floor is the trapezoid's aliasing.

    python3 -I law_check.py final
"""
import json
import os
import sys

EPS_DD, EPS_OD, BUILD = 1e-32, 1e-64, 2.280e-20   # BUILD: scaled Frobenius build noise per matrix, noise_est_M48.log
rows = {k: json.load(open(os.path.join(sys.argv[1], f"beyn_planted_{k}.json")))["rows"][0] for k in ("clean", "ladder", "real")}
print("kind    max|S^-1 b|   eps_dd*zmax^2   measured floor   floor / law")
for k in ("ladder", "real"):
    r = rows[k]
    law = EPS_DD * r["zmax"] ** 2
    print(f"{k:7s} {r['zmax']:.3e}     {law:.3e}       {r['norm_floor']:.3e}        {r['norm_floor'] / law:.2f}")
print(f"clean   {rows['clean']['zmax']:.3e}     law not applicable: floor {rows['clean']['norm_floor']:.2e} is the trapezoid's aliasing")
z = rows["real"]["zmax"]
sig = rows["clean"]["norm_signal"]
print(f"real, signal {sig:.3f}: floor <= signal needs eps <= {1 / z ** 2:.2e}; floor <= 1e-3 signal needs eps <= {1e-3 * sig / z ** 2:.2e}")
print(f"real, od eps {EPS_OD:.0e}: floor {EPS_OD * z * z:.2e}; it reaches 1 at |S^-1 b| = {EPS_OD ** -0.5:.1e}, {EPS_OD ** -0.5 / z:.1e} times the measured one")
print(f"real, matrix build noise {BUILD:.2e} (scaled, dd): first-order effect build * zmax^2 = {BUILD * z * z:.2e}; "
      f"it needs build noise <= {1 / z ** 2:.2e} for an effect <= 1 (an estimate, the noise is in 14% of the entries and not shown to align with the junk)")
import math  # noqa: E402
tol = 1e-3 * sig
n_min = math.ceil(math.log(z / tol) / math.log(3))
print(f"nodes: the trapezoid term (rho/R)^N |S^-1 b| <= 1e-3 signal with rho/R = 1/3 (the planted runs') needs N >= {n_min}; "
      f"R of the real contours is unmeasured, N = 8 was used")
