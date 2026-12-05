import sys, numpy as np
a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
mut = len(sys.argv) > 3 and sys.argv[3] == "mutate"
ka, kb = sorted(a.files), sorted(b.files)
bad = 0
if ka != kb:
    print("KEYS DIFFER", ka, kb); bad += 1
for k in ka:
    x, y = a[k], b[k]
    if mut and x.dtype.kind == "f" and x.size:
        x = x.copy(); x.flat[0] = np.nextafter(x.flat[0], np.inf)   # one ulp
        mut = False
    same = x.shape == y.shape and (x.tobytes() == y.tobytes() if x.dtype.kind != "U" else (x == y).all())
    if not same:
        bad += 1
        print("DIFF", k, x.dtype, x.shape)
print("files:", len(ka), "arrays;", "bit-identical" if not bad else f"{bad} differ")
sys.exit(1 if bad else 0)
