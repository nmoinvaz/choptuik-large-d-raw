"""compare_o28.py OURS STORED [--mutate]: every entry of two box pilot records is equal, apart from the timings.
--mutate raises the stored centre_q by 1 part in 1e12 first; the comparison must then fail (exit 1)."""
import json
import sys


def strip(v):
    if isinstance(v, dict):
        return {k: strip(x) for k, x in v.items() if k not in ("sec", "sec_per_step")}
    return [strip(x) for x in v] if isinstance(v, list) else v


a, b = (strip(json.load(open(f))) for f in sys.argv[1:3])
if "--mutate" in sys.argv:
    b["centre_q"] *= 1 + 1e-12
diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
print(f"{len(a)} entries compared; differing: {diff if diff else 'none'}")
print("PASS" if not diff else "FAIL")
sys.exit(1 if diff else 0)
