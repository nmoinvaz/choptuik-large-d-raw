#!/usr/bin/env python3
"""Merge the per-eps_x withpoint runs (wp_<w>_<ex>.json) into withpoint_<w>_C.json (the file summary.py reads).  merge_withpoint.py DIR"""
import glob, json, os, sys
d = sys.argv[1]
for w in ("0.05", "0.1"):
    parts = sorted(glob.glob(f"{d}/wp_{w}_*.json"))
    if not parts: continue
    out = None
    for f in parts:
        j = json.load(open(f))
        if out is None: out = dict(window=j["window"], errmodel=j["errmodel"], pt_err=j["pt_err"], nreal=j["nreal"], rows={})
        assert j["nreal"] == out["nreal"] and j["pt_err"] == out["pt_err"]
        out["rows"].update(j["rows"])
    json.dump(out, open(f"{d}/withpoint_{w}_C.json", "w"), indent=1)
    print(w, len(parts), "files,", len(out["rows"]), "rows, nreal", out["nreal"])
