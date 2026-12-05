import sys, os, hashlib
tree, policy = sys.argv[1], sys.argv[2]
os.environ["EXACT_D_POLICY"] = policy
sys.path.insert(0, os.path.join(tree, "hp")); os.chdir(os.path.join(tree, "hp"))
sys.argv = ["track_c.py", "real"]
import track_c as T
import dd_parts, mpmath as mp
rows = T.table_rows()
n = 0; ks = {}
for r in rows:
    if not dd_parts.in_series(r, T.DMAX + 1e-9): continue
    D = float(r["D"]) if policy == "base" else None
    n += 1
print("rows in series:", n)
# replicate load_real up to cleaning
out = {}; dd = {}
for r in rows:
    if not dd_parts.in_series(r, T.DMAX + 1e-9): continue
    if hasattr(T, "key"): D = T.key(r["D"], r["kind"])
    else: D = round(float(r["D"]), 6)
    v = dd_parts.total(r); s = max(float(r["err"]), 1e-16)
    (dd if r["kind"] == "dd" else out)[D] = (v, s, r["kind"])
print("dd", len(dd), "other", len(out))
h = hashlib.sha1("".join(f"{float(d)!r}|{mp.nstr(v[0],40)}|{v[1]!r}\n" for d, v in sorted(list(dd.items()) + list(out.items()))).encode()).hexdigest()
print("hash of (float(D), Delta, sigma) over all rows:", h)
dx = [d for d in list(dd) + list(out) if type(d).__name__ == "DX"]
print("DX keys:", len(dx), "kinds:", sorted({v[2] for d, v in out.items() if type(d).__name__ == "DX"}))
