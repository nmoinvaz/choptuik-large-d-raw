import json, hashlib, sys
def norm(x):
    if isinstance(x, dict): return {k: norm(v) for k, v in x.items() if k not in ("sec",)}
    if isinstance(x, list): return [norm(v) for v in x]
    return x
for p in sys.argv[1:]:
    print(hashlib.sha256(json.dumps(norm(json.load(open(p))), sort_keys=True).encode()).hexdigest()[:16], p)
