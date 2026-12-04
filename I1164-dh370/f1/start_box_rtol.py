#!/usr/bin/env python3
"""Radius of the pilot's start box at xi1 = 0.3 against the flow's rtol, at the centre of the stored p-hat pilot.

    python3 start_box_rtol.py PROOF_DIR RTOL [RTOL ...]

PROOF_DIR is solver/proof. The start box is the hull of y+ and sigma(y+) inflated by 1e-10 (lemma6_jump_M.start_box), as in
`lemma6_jump_M.py --M=3 --pilot=1e-10 --xi1=0.3 --rho=0.2 --x=<the json's x>`; only the rtol that pilot_start hands to det_ivp.path changes.
RTOL 1e-13 is the pilot's own and must print the radius of lemma6a_pilot_M3_xi0.3_phat.log (4.29e-09).
"""
import sys

proof = sys.argv[1]
sys.path.insert(0, proof)
import lemma6_jump_M as L  # noqa: E402
import det_ivp  # noqa: E402
import fixed_point_M as FPM  # noqa: E402
import validated_int as VI  # noqa: E402
from flint import acb, arb, ctx  # noqa: E402

# the centre the stored pilot ran at: the "x" of lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.json
import json  # noqa: E402
P3 = ",".join(json.load(open(f"{proof}/lemmas_M_runs/lemma6a_pilot_M3_xi0.3_phat.json"))["x"])
FPM.ZEROS[3] = P3.split(",")
real_path = det_ivp.path


def radius(rtol):
    global RT
    RT = rtol
    det_ivp.path = lambda M, w, Y0, segs, rtol=None, atol=1e-16, stats=None: real_path(M, w, Y0, segs, rtol=RT, atol=atol, stats=stats)
    ctx.prec = 320
    y = L.pilot_state(3, 0.3, 0.2, 1e-10)
    ctx.prec = VI.PREC
    H = L.start_box(3, y, arb(1), arb(1))
    return max(VI.rad_of(z) for z in H[:len(y)])


for r in sys.argv[2:]:
    print(f"rtol {r}: start box radius {float(radius(float(r))):.3e}", flush=True)
