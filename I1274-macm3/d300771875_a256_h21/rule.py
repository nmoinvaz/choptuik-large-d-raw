import re, sys
# checks.log -> "go ..." or "stop: ..."; as I1274-dh370/d300915625_a256_h22/rule.py: stored at most 1e-14, control above 1e-10;
# plain is information
v, cur = {}, None
for ln in open(sys.argv[1]).read().split("\n"):
    m = re.match(r"(plain|control|stored) start", ln)
    if m: cur = m.group(1)
    m = re.search(r"\|F\| ([0-9.e+-]+)", ln)
    if m and cur: v[cur] = float(m.group(1))
bad = []
if not (v.get("stored", 1) <= 1e-14): bad.append("stored %s above 1e-14" % v.get("stored"))
if not (v.get("control", 0) > 1e-10): bad.append("control %s does not fire (not above 1e-10)" % v.get("control"))
print("stop: " + "; ".join(bad) if bad else "go stored %s control %s plain %s (information)" % (v["stored"], v["control"], v.get("plain")))
