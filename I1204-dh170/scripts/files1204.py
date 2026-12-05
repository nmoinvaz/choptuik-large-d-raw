"""stored states of criteria.md (data table and node-set check)"""
import os

import lib1204 as L

LD = os.path.join(L.CODE, "hp", "data", "lowD_states")
T82 = os.environ.get("RAW1204", os.path.expanduser("~/Source/choptuik-large-d-raw-push")) + "/T82-win/states"

# D -> (tag, chain H M, chain L M)
TABLE = [
    (3.2, "x0.000625-0.9", 192, 160),
    (3.15, "x0.000625-0.9", 256, 192),
    (3.1, "x0.000313-0.95", 320, 256),
    (3.075, "x0.000313-0.95", 320, 256),
    (3.05, "x0.000157-0.975", 384, 320),
    (3.045, "x0.000157-0.975", 384, 320),
]
NODESET = [("x0.000313-0.95", ""), ("x0.000313-0.95_p1", ""), ("x0.000313-0.975", "_rn")]


def path(D, tag, M, suffix=""):
    name = "lowDhm_%s_D%.4f_M%d%s.npz" % (tag, D, M, suffix)
    return os.path.join(T82 if abs(D - 3.045) < 1e-9 else LD, name)


def chain(which):
    return [(D, path(D, tag, MH if which == "H" else ML)) for D, tag, MH, ML in TABLE]


def nodeset():
    return [(tag + sfx, path(3.1, tag, 320, sfx)) for tag, sfx in NODESET]
