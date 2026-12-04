#!/usr/bin/env python3
"""three_way.py: the outputs of the three runs of this batch, compared with each other file by file by the audit's own compare():
   main    results/ + new/                      main 983dd23b, la = flint (the default)
   old     old_4d24b2c6/                        4d24b2c6, the commit before #1159's la switch
   la_np   la_numpy_main/                       main 983dd23b with DETLA_LA=numpy
and each one's status against the stored file (from the results JSON). Writes checks/three_way.tsv.
A pair that compares `equal` has the same output up to the masks of the audit (run times, paths)."""
import csv
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_run_win as A  # noqa: E402

L = os.path.dirname(HERE)
RUNS = {"main": L, "old": os.path.join(L, "old_4d24b2c6"), "la_np": os.path.join(L, "la_numpy_main")}
spec = importlib.util.spec_from_file_location("units_w", os.path.join(HERE, "units_w.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def brief(r):
    s = r["status"]
    if s == "equal":
        return "equal"
    bits = [f"{r.get('differ', '?')}/{r.get('leaves', r.get('lines', '?'))}"]
    if r.get("max_rel") is not None:
        bits.append(f"rel {r['max_rel']:.2g}")
    if r.get("structural"):
        bits.append(f"{r['structural']} struct")
    return "differs " + " ".join(bits)


rows = []
for u in m.UNITS:
    res = {k: json.load(open(os.path.join(v, "results", u["id"] + ".json"))) for k, v in RUNS.items()}
    for o in u["outs"]:
        name, stored = (o, o) if isinstance(o, str) else (o[0], o[1] if len(o) > 1 and o[1] else o[0])
        row = {"unit": u["id"], "file": stored}
        for k in RUNS:
            row["vs_stored_" + k] = brief(res[k]["files"][stored])
        p = {k: os.path.join(v, "new", u["id"], name.replace("/", "__")) for k, v in RUNS.items()}
        for a, b in (("la_np", "old"), ("la_np", "main"), ("main", "old")):
            row[f"{a}_vs_{b}"] = brief(A.compare(p[a], p[b], {})) if os.path.exists(p[a]) and os.path.exists(p[b]) else "missing"
        rows.append(row)
cols = list(rows[0])
os.makedirs(os.path.join(L, "checks"), exist_ok=True)
with open(os.path.join(L, "checks", "three_way.tsv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, cols, delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print(r["file"])
    print("    vs stored: main {vs_stored_main:32s} old {vs_stored_old:32s} la_np {vs_stored_la_np}".format(**r))
    print("    pairwise : la_np~old {la_np_vs_old:28s} la_np~main {la_np_vs_main:28s} main~old {main_vs_old}".format(**r))
