#!/usr/bin/env python3
"""Recompare every unit's saved new/<id>/ files with the stored files, with the current comparators of audit_run.py.

    recompare.py UNITS_PY...      rewrites results/<id>.json's "files" in place (a copy goes to results_old/)
"""
import importlib.util
import json
import os
import shutil
import sys

SCR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCR)
import audit_run as ar  # noqa: E402


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.UNITS


for path in sys.argv[1:]:
    for u in load(os.path.join(SCR, path)):
        rp = os.path.join(SCR, "results", u["id"] + ".json")
        if not os.path.exists(rp):
            continue
        res = json.load(open(rp))
        os.makedirs(os.path.join(SCR, "results_old"), exist_ok=True)
        if not os.path.exists(os.path.join(SCR, "results_old", u["id"] + ".json")):
            shutil.copy(rp, os.path.join(SCR, "results_old", u["id"] + ".json"))
        files = {}
        for o in u["outs"]:
            name, stored, opts = (o, o, {}) if isinstance(o, str) else (o[0], o[1] if len(o) > 1 and o[1] else o[0],
                                                                       o[2] if len(o) > 2 else {})
            newp = os.path.join(SCR, "new", u["id"], name.replace("/", "__"))
            files[stored] = ar.compare(newp, os.path.join(ar.CHECKOUT, stored), opts)
        res["files"] = files
        json.dump(res, open(rp, "w"), indent=1)
