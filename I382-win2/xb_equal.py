import json, sys
a, b = (json.load(open(p)) for p in sys.argv[1:3])
ok = True
for k in ("X", "B"):
    eq = k in a and k in b and a[k] == b[k]
    print(f"{k}: {'equal' if eq else 'DIFFERENT'} (fields present: {k in a}, {k in b})")
    ok &= eq
if not ok:
    for k in ("X", "B"):
        if k in a and k in b and a[k] != b[k]:
            n = sum(1 for x, y in zip(a[k], b[k]) if x != y) if isinstance(a[k], list) else "n/a"
            print(f"{k}: first-file length {len(a[k])}, second {len(b[k])}, differing entries {n}")
print("keys:", sorted(a.keys()), sorted(b.keys()))
sys.exit(0 if ok else 1)
