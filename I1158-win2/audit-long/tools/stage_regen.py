#!/usr/bin/env python3
"""stage_regen.py RUN PROOF [--skip=file,file] [--dry]: copies the regenerated files of a run of units_w.py to their stored paths under PROOF
(a solver/proof of a worktree), for every file that the run compared as not equal. Line ends are LF (a Windows run writes CRLF; the
stored files are LF, apart from two older Windows logs). Prints the staged files by family, in the order of the commits."""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN, PROOF = sys.argv[1], sys.argv[2]
SKIP = set()
DRY = "--dry" in sys.argv
for a in sys.argv[3:]:
    if a.startswith("--skip="):
        SKIP |= set(a[7:].split(","))
spec = importlib.util.spec_from_file_location("units_w", os.path.join(HERE, "units_w.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

FAMILY = [
    ("hull", lambda f: f.startswith("lemma6b1_runs_M3/") or (f.startswith("lemmas_M_runs/cover_M3_row11") and "cert" not in f)),
    ("cover_cert", lambda f: f.startswith("lemmas_M_runs/cover_M3_cert_")),
    ("A_M_box", lambda f: f.startswith("logs/A_M_box_M5_")),
    ("A_M2_mut", lambda f: f.startswith("logs/A_M2_") and "_mut_" in f),
    ("pilots", lambda f: f.startswith("lemmas_M_runs/lemma6a_pilot_")),
    ("trunc", lambda f: f.startswith("trunc_hier_M5")),
]
staged = {}
for u in m.UNITS:
    res = json.load(open(os.path.join(RUN, "results", u["id"] + ".json")))
    for o in u["outs"]:
        name, stored = (o, o) if isinstance(o, str) else (o[0], o[1] if len(o) > 1 and o[1] else o[0])
        if res["files"][stored]["status"] == "equal" or stored in SKIP:
            continue
        src = os.path.join(RUN, "new", u["id"], name.replace("/", "__"))
        data = open(src, "rb").read().replace(b"\r\n", b"\n")
        fam = next(n for n, t in FAMILY if t(stored))
        staged.setdefault(fam, []).append(stored)
        if not DRY:
            open(os.path.join(PROOF, stored), "wb").write(data)
for fam, _ in FAMILY:
    print(f"{fam}: {len(staged.get(fam, []))}")
    for f in sorted(staged.get(fam, [])):
        print("   ", f)
print("total", sum(len(v) for v in staged.values()), "(dry run: nothing written)" if DRY else "written")
