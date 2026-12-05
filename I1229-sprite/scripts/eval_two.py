"""eval_two.py TREE [--json=F]: the 14 items of proposed_readme (8 series items) and series_rows (6), pass or fail, as check_numbers.evaluate
(numbers only: the quoted text is the repository's). Prints label, computed, quoted, unit, ok."""
import importlib
import json
import os
import sys

tree = os.path.abspath(sys.argv[1])
js = [os.path.abspath(a[7:]) for a in sys.argv[2:] if a.startswith("--json=")]
sys.path.insert(0, tree)
os.chdir(tree)
C = importlib.import_module("check_numbers")
assert C.ROOT == tree, (C.ROOT, tree)
out = []
for name in ("proposed_readme", "series_rows"):
    items = getattr(C, name)()
    for label, val, q, unit, txt in items:
        if not (label.startswith("the series") or label.startswith("its E") or label.startswith("the limit's E")):
            continue
        ok = abs(val - q) <= unit / 2 * (1 + 1e-9)
        out.append(dict(check=name, label=label, computed=val, quoted=q, unit=unit, ok=ok))
for o in out:
    print(f"{o['check']:16s} {o['label']:32s} computed {o['computed']!r:24} quoted {o['quoted']!r:24} unit {o['unit']:g}  {'pass' if o['ok'] else 'FAIL'}")
print(f"{sum(o['ok'] for o in out)} of {len(out)} pass")
for p_ in js:
    json.dump(out, open(p_, "w"), indent=1)
