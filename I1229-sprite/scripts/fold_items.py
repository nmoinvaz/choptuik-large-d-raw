"""fold_items.py: the items of check_numbers.track_c_fold evaluated on three json files: the stored hp/data/track_c_fold.json and the
two full runs (unpatched, patched). Prints label, quoted, and the value of each with pass/fail (check_numbers.evaluate's numeric rule)."""
import importlib
import os
import subprocess
import sys

OUT = os.path.expanduser("~/out1229")
PY = os.path.expanduser("~/venv/bin/python")
srcs = [("stored", f"{OUT}/tree_base/hp/data/track_c_fold.json"), ("unpatched run", f"{OUT}/runs/fold_base_all.json"),
        ("patched run", f"{OUT}/runs/fold_fix_all.json")]
res = {}
for name, js in srcs:
    tree = f"{OUT}/trees/fold_{name.split()[0]}"
    if not os.path.exists(tree):
        subprocess.run([PY, f"{OUT}/scripts/mktree.py", f"{OUT}/tree_base", tree, js, "track_c_fold.json"], check=True)
    code = ("import importlib,os,sys,json;t=sys.argv[1];sys.path.insert(0,t);os.chdir(t);C=importlib.import_module('check_numbers');"
            "print(json.dumps([[l,v,q,u] for l,v,q,u,_ in C.track_c_fold()]))")
    r = subprocess.run([PY, "-c", code, tree], capture_output=True, text=True, check=True)
    import json
    res[name] = json.loads(r.stdout.strip().splitlines()[-1])
labels = [x[0] for x in res["stored"]]
print("| item | quoted | unit | stored json | unpatched run | patched run |")
print("|---|---|---|---|---|---|")
for i, lab in enumerate(labels):
    q, u = res["stored"][i][2], res["stored"][i][3]
    cells = []
    for name, _ in srcs:
        v = res[name][i][1]
        ok = abs(v - q) <= u / 2 * (1 + 1e-9)
        cells.append(f"{v:.4g} {'ok' if ok else '**FAIL**'}")
    print(f"| {lab} | {q:.4g} | {u:.2g} | " + " | ".join(cells) + " |")
