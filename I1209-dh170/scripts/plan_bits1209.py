"""#1209: are the seven plan-variant files' p1, c0 and Delta bit-equal to their chain files'? (real1209.json 'plan' rows, 'rows')"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib1209 as L  # noqa: E402

RAW = os.path.expanduser("~/Source/choptuik-large-d-raw-push")
r = json.load(open(os.path.join(HERE, "real1209.json")))


def path(x):
    return os.path.expanduser(x["path"].replace("$RAW", RAW))


bad = 0
for p in r["plan"]:
    v = [x for x in r["rows"] if x["file"] == p["file"]][0]
    c = [x for x in r["rows"] if x["role"] == "chain" and x["M"] == v["M"] and abs(x["D"] - v["D"]) < 1e-9][0]
    Sv, Sc = L.read_state(path(v)), L.read_state(path(c))
    eq = [bool(np.array_equal(Sv["c0"], Sc["c0"])), bool(np.array_equal(Sv["p1"], Sc["p1"])), Sv["Delta"] == Sc["Delta"]]
    bad += not all(eq)
    print("%s vs %s: D %g M %d  c0 equal %s, p1 equal %s, Delta equal %s, plan rel %.1e" % (p["file"], c["file"], v["D"], v["M"], *eq, p["rel"]))
print("variant files not bit-equal to their chain file:", bad)
sys.exit(1 if bad else 0)
