import re, sys
# checks.log -> "go ..." or "stop: ...". stored at most 1e-14, control above 1e-10 (the order of the d31090625 run), and plain
# and stored within a factor 10 of each other (t5's m455: stop and report otherwise)
v, cur = {}, None
for ln in open(sys.argv[1]).read().split("\n"):
    m = re.match(r"(plain|control|stored) start", ln)
    if m: cur = m.group(1)
    m = re.search(r"\|F\| ([0-9.e+-]+)", ln)
    if m and cur: v[cur] = float(m.group(1))
bad = []
if not (v.get("stored", 1) <= 1e-14): bad.append("stored %s above 1e-14" % v.get("stored"))
if not (v.get("control", 0) > 1e-10): bad.append("control %s does not fire (not above 1e-10)" % v.get("control"))
p, s = v.get("plain"), v.get("stored")
if p is None or s is None or not (0.1 <= p / s <= 10): bad.append("plain %s and stored %s differ by more than 10x" % (p, s))
print("stop: " + "; ".join(bad) if bad else "go stored %s control %s plain %s ratio %.2f" % (v["stored"], v["control"], v["plain"], p / s))
