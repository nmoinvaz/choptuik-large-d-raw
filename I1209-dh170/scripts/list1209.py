"""#1209: the stored states of criteria.md, from file names and meta only (no c0 is read). Writes states.txt and states.json.

role: chain (the #1204 chains HX, LX and their added D), pair (same-D M pairs), xchart, variant (replanned copy of a chain state; used for a plan
difference only), nonconverged (name with fail or ckpt, D 3.0300; read into a separate table, never fitted).
"""
import glob
import json
import os
import sys

import numpy as np

RAW = os.environ.get("RAW1204", os.path.expanduser("~/Source/choptuik-large-d-raw-push"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "I1204-dh170", "scripts"))
os.environ.setdefault("CODE1204", os.path.expanduser("~/Source/choptuik-1204"))
import files1204 as F  # noqa: E402
import files3 as F3  # noqa: E402

PIL = RAW + "/I1153-dh610/pilot/"
Q384 = RAW + "/I1153-macm3/m384/"


def meta(path):
    z = np.load(path, allow_pickle=False)
    return json.loads(str(z["meta"]))


rows = []


def add(role, D, path):
    if not os.path.exists(path):
        rows.append(dict(role=role, D=D, path=path, M=None, missing=True))
        return
    m = meta(path)
    rows.append(dict(role=role, D=m["D"], D_listed=D, M=m["M"], x0=m["nodes"][0], path=path.replace(RAW, "$RAW").replace(os.path.expanduser("~"), "~"),
                     missing=False))


for D, p in F3.chain("H") + F3.chain("L"):
    add("chain", D, p)
for D, p in F3.XCHART:
    add("xchart", D, p)
for D, a, b in F3.SAME_D:
    add("pair", D, a)
    add("pair", D, b)
for D, a, b in F3.PLAN_PAIRS:
    add("variant", D, b)
for name in ("p5xr_D3.0325_M320", "p5xr_D3.0350_M320"):
    add("variant", float(name.split("_D")[1].split("_")[0]), PIL + name + ".npz")
for name in ("q384p_D3.0330_M384", "q384p_D3.0360_M384"):
    add("variant", float(name.split("_D")[1].split("_")[0]), Q384 + name + ".npz")
for p in sorted(glob.glob(PIL + "*D3.0300_M320*.npz") + glob.glob(Q384 + "*D3.0300_M384*.npz")):
    if "/diag/" in p:
        continue
    if "fail" in os.path.basename(p) or "ckpt" in os.path.basename(p):
        add("nonconverged", 3.03, p)

seen, out = set(), []
for r in rows:
    k = (r["role"], r["path"])
    if k not in seen:
        seen.add(k)
        out.append(r)
bad = [r for r in out if r.get("missing")]
mism = [r for r in out if not r.get("missing") and abs(r["D"] - r["D_listed"]) > 1e-9]
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "states.json"), "w"), indent=1)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "states.txt"), "w") as f:
    f.write("# role D M x0 path (file names and meta only; no c0 read)\n")
    for r in sorted(out, key=lambda r: (r["role"], r["D"] if r["D"] else 0, r["M"] or 0)):
        f.write("%-12s %-9s %-4s %-9s %s\n" % (r["role"], r["D"], r["M"], r.get("x0"), r["path"]))
print(len(out), "states;", len(bad), "missing;", len(mism), "D in the file differs from the listed D")
for r in bad + mism:
    print("  ", r)
