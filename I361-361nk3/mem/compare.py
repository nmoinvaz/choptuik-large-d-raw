"""compare.py OLD.json NEW.json [--mutate=bit]: every number of two records except seconds and peak_GB must be equal.  Exit 0 if so."""
import json, math, sys

a, b = (json.load(open(p)) for p in sys.argv[1:3])
if "--mutate=bit" in sys.argv: b["Y0"] = math.nextafter(b["Y0"], math.inf)
count = 0


def walk(x, y, at):
    global count
    if isinstance(x, dict):
        assert set(x) == set(y), f"keys differ at {at}"
        return [d for k in x if k not in ("seconds", "peak_GB") for d in walk(x[k], y[k], f"{at}.{k}")]
    if isinstance(x, list):
        assert len(x) == len(y), f"lengths differ at {at}"
        return [d for i, (u, v) in enumerate(zip(x, y)) for d in walk(u, v, f"{at}[{i}]")]
    count += 1
    return [] if x == y or (x != x and y != y) else [f"{at}: {x!r} != {y!r}"]


bad = walk(a, b, "record")
print(f"{count} values compared, {len(bad)} differ" + (": " + "; ".join(bad[:5]) if bad else ""))
sys.exit(1 if bad else 0)
