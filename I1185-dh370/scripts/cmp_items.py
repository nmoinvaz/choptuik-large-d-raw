import sys, json, importlib.util
def load(root):
    sys.path.insert(0, root)
    import os; os.chdir(root)
    spec = importlib.util.spec_from_file_location("cn_" + str(abs(hash(root))), root + "/check_numbers.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    sys.path.pop(0)
    return m
mode = sys.argv[1]; root = sys.argv[2]
C = load(root)
out = {}
for name in ("k20_stages", "k22_stages", "k19_stages", "k21_stages"):
    try:
        items = getattr(C, name)()
    except Exception as e:
        out[name] = "ERR " + repr(e); continue
    bad = C.evaluate(items)
    shifted = C.evaluate(items, shift=True)
    out[name] = {"n": len(items), "bad": len(bad), "shift_caught": len(shifted),
                 "items": [[it[0], float(it[1]), float(it[2]), float(it[3])] for it in items]}
json.dump(out, open(mode, "w"))
for k, v in out.items():
    print(k, v if isinstance(v, str) else (v["n"], v["bad"], v["shift_caught"]))
