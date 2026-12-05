#!/usr/bin/env python3
"""Run every check of a tree's check_numbers.py on its own (as hp/checks_partial.py does) and dump each item
(check, label, value, quoted, unit) to JSON.  python3 items_dump.py ROOT OUT.json"""
import importlib, json, os, sys, time
root = os.path.abspath(sys.argv[1]); out = os.path.abspath(sys.argv[2])
sys.path.insert(0, root); os.chdir(root)
C = importlib.import_module("check_numbers")
assert os.path.samefile(os.path.dirname(os.path.abspath(C.__file__)), root), C.__file__
res = {}
for fn in C.CHECKS:
    t0 = time.time()
    try:
        items = fn()
    except ImportError as e:
        res[fn.__name__] = dict(status="unavailable", why=f"{type(e).__name__}: {str(e)[:80]}", items=[]); print(fn.__name__, "unavailable", flush=True); continue
    except Exception as e:                                         # noqa: BLE001
        res[fn.__name__] = dict(status="error", why=f"{type(e).__name__}: {str(e)[:120]}", items=[]); print(fn.__name__, "ERROR", str(e)[:100], flush=True); continue
    its = []
    for label, val, q, unit, txt in items:
        try: v = float(val)
        except Exception: v = None
        its.append(dict(label=label, val=v, val_repr=repr(val)[:60] if v is None else None, quoted=q if isinstance(q, (int, float)) else str(q), unit=unit))
    bad = C.evaluate(items)
    res[fn.__name__] = dict(status="ok", n=len(items), n_bad=len(bad), items=its, seconds=round(time.time() - t0, 1))
    print(f"{fn.__name__:28s} {len(items) - len(bad)} of {len(items)} pass ({time.time() - t0:.1f} s)", flush=True)
json.dump(res, open(out, "w"), indent=0)
