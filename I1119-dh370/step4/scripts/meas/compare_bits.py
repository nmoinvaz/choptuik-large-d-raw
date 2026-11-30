"""#1119 step 3: compare two ks_bits.py outputs entry by entry; exit 0 when every hash is equal, 1 otherwise.

    python3 compare_bits.py REF.json NEW.json
"""
import json
import sys

a, b = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
bad = 0
for ra, rb in zip(a, b):
    for key in ("F", "J", "JC"):
        if key not in ra and key not in rb:
            continue
        same = ra.get(key) == rb.get(key)
        n = sum(x == y for x, y in zip(ra.get(key, []), rb.get(key, [])))
        print(f"{ra['state']} ks {ra['ks']} threads {ra['threads']}/{rb['threads']} mutate {ra['mutate']}/{rb['mutate']} "
              f"{key}: {n} of {len(ra.get(key, []))} parts equal: {'SAME' if same else 'DIFFER'}")
        bad += not same
print("all equal" if not bad and len(a) == len(b) else f"{bad} differ")
sys.exit(1 if bad or len(a) != len(b) else 0)
