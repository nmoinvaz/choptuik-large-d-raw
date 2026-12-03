"""Rerun box JSON (new hash) against the stored one (old hash): list every leaf that differs, hash and timing aside.
usage: cmp_boxes.py <stored.json> <rerun.json>; exit 0 if only hash/timing keys differ."""
import json, sys
OLD, NEW = "589e5a810bc50289", "2db81976f88a795c"
TIMING = {"sec", "time", "seconds", "wall", "elapsed", "date", "when", "host", "versions"}

def leaves(x, path=""):
    if isinstance(x, dict):
        for k in sorted(x):
            yield from leaves(x[k], f"{path}/{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, f"{path}[{i}]")
    else:
        yield path, x

a = dict(leaves(json.load(open(sys.argv[1]))))
b = dict(leaves(json.load(open(sys.argv[2]))))
diff, hashonly = [], []
for k in sorted(set(a) | set(b)):
    va, vb = a.get(k, "<absent>"), b.get(k, "<absent>")
    if va == vb:
        continue
    if isinstance(va, str) and isinstance(vb, str) and va.replace(OLD, NEW) == vb:
        hashonly.append(k); continue
    if k.split("/")[1] in TIMING or k.split("/")[-1] in TIMING:
        hashonly.append(k + " (timing)"); continue
    diff.append((k, va, vb))
print(f"{len(a)} leaves in stored, {len(b)} in rerun; hash/timing-only differences: {hashonly}")
for k, va, vb in diff[:20]:
    print("DIFF", k, str(va)[:80], "|", str(vb)[:80])
print("IDENTICAL BESIDES HASH/TIMING" if not diff else f"{len(diff)} DIFFERENCES")
sys.exit(1 if diff else 0)
