# export_items.py ROOT OUT.json: every item (label, computed, quoted, unit) of every check of check_numbers.py, by check (the table of step 4 is built from it)
import json, math, os, sys, importlib.util
root, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, root)
os.chdir(root)
spec = importlib.util.spec_from_file_location("check_numbers", os.path.join(root, "check_numbers.py"))
cn = importlib.util.module_from_spec(spec)
sys.modules["check_numbers"] = cn
spec.loader.exec_module(cn)
rows = []
for fn in cn.CHECKS:
    for label, val, q, unit, txt in fn():
        rows.append(dict(check=fn.__name__, label=str(label), computed=float(val) if isinstance(val, (int, float)) and math.isfinite(float(val)) else None, quoted=float(q), unit=float(unit)))
json.dump(rows, open(out, "w", encoding="utf-8"), indent=0)
print(len(rows), "items of", len(cn.CHECKS), "checks")
