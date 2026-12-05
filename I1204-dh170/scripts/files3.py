"""stored states of criteria.md Stage 3 (the added D of chains HX and LX, the plan variants, the x-chart states for R2)"""
import os

import files1204 as F

RAW = os.environ.get("RAW1204", os.path.expanduser("~/Source/choptuik-large-d-raw-push"))
PIL = RAW + "/I1153-dh610/pilot/"
Q384 = RAW + "/I1153-macm3/m384/"

HX_ADDED = [(3.0425, PIL + "pilot_D3.0425_M384.npz"), (3.038, Q384 + "q384_D3.0380_M384.npz"),
            (3.036, Q384 + "q384_D3.0360_M384.npz"), (3.033, Q384 + "q384_D3.0330_M384.npz")]
LX_ADDED = [(3.0425, PIL + "pilot_D3.0425_M320.npz"), (3.040, PIL + "p5s_D3.0400_M320.npz"), (3.03875, PIL + "p5x_D3.038750_M320.npz"),
            (3.035, PIL + "p5x_D3.0350_M320.npz"), (3.0325, PIL + "p5x_D3.0325_M320.npz"), (3.031, PIL + "p5x_D3.0310_M320.npz")]
PLAN_PAIRS = [(3.0425, PIL + "pilot_D3.0425_M384.npz", PIL + "replan_D3.0425_M384.npz"),
              (3.0425, PIL + "pilot_D3.0425_M320.npz", PIL + "replan_D3.0425_M320.npz"),
              (3.040, PIL + "p5s_D3.0400_M320.npz", PIL + "p5sr_D3.0400_M320.npz")]
XCHART = [(3.0475, F.T82 + "/lowDhm_x0.000157-0.975_D3.0475_M384.npz"), (3.045, F.path(3.045, "x0.000157-0.975", 384))]
# secondary same-D comparison, not chain members
SAME_D = [(3.04315, PIL + "pilot_D3.043150_M384.npz", PIL + "pilot_D3.043150_M320.npz"),
          (3.0430, PIL + "pilot_D3.0430_M384.npz", PIL + "pilot_D3.0430_M320.npz")]


def chain(which):
    """extended chain: the primary six, then the added D (descending D)"""
    return F.chain(which) + (HX_ADDED if which == "H" else LX_ADDED)
