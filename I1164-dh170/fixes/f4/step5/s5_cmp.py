"""python3 s5_cmp.py FLINT_RAW NUMPY_RAW TREE: for every file a step 5 run copied out, whether the flint-mode output
equals the numpy-mode output and the file of the same path in TREE (normalized as la_chain_hashes: timings dropped, JSON by
leaves). Prints one line per file and a count; JSON files that differ also give the leaf count and largest relative move."""
import glob, json, os, sys
sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1164/solver/proof"))
import la_chain_hashes as H

A, B, T = sys.argv[1:4]
SKIP = ("step_logs", "exits.tsv", "README.md")


def rel_files(root):
    out = []
    for dp, dn, fn in os.walk(root):
        for f in fn:
            p = os.path.join(dp, f)
            r = os.path.relpath(p, root)
            if not r.split(os.sep)[0] in SKIP and r not in SKIP:
                out.append(r)
    return sorted(out)


def jd(a, b):
    def strip(x):
        if isinstance(x, dict):
            return {k: strip(v) for k, v in x.items() if not any(t in k.lower() for t in ("time", "sec", "wall", "elapsed"))}
        if isinstance(x, list):
            return [strip(v) for v in x]
        return x
    try:
        a, b = strip(json.load(open(a))), strip(json.load(open(b)))
    except Exception as e:
        return f"json error {e}"
    st = [0, 0, 0.0]
    def walk(x, y):
        if type(x) != type(y) or (isinstance(x, (list, dict)) and len(x) != len(y)):
            st[1] += 1; return
        if isinstance(x, dict):
            for k in x:
                if k in y: walk(x[k], y[k])
                else: st[1] += 1
        elif isinstance(x, list):
            for u, v in zip(x, y): walk(u, v)
        else:
            st[0] += 1
            if x != y:
                st[1] += 1
                try:
                    r = abs(float(x) - float(y)) / max(abs(float(x)), 1e-300)
                    st[2] = max(st[2], r)
                except Exception:
                    pass
    walk(a, b)
    return f"{st[0]} leaves, {st[1]} differ, max rel {st[2]:.2e}"


def same(p, q):
    return H.digest(p) == H.digest(q)


n = nn = nt = 0
for r in rel_files(A):
    pa, pb, pt = (os.path.join(d, r) for d in (A, B, T))
    mode = "=" if os.path.exists(pb) and same(pa, pb) else ("missing" if not os.path.exists(pb) else "DIFF")
    tree = "=" if os.path.exists(pt) and same(pa, pt) else ("not in tree" if not os.path.exists(pt) else "DIFF")
    n += 1
    nn += mode == "DIFF"
    nt += tree == "DIFF"
    extra = ""
    if r.endswith(".json"):
        if mode == "DIFF": extra += f"  vs numpy: {jd(pa, pb)}"
        if tree == "DIFF": extra += f"  vs tree: {jd(pa, pt)}"
    if mode != "=" or tree != "=":
        print(f"{r}: numpy {mode}, tree {tree}{extra}")
print(f"{n} files; {nn} differ from numpy mode; {nt} differ from the tree's stored file")
