import re, sys
# rii.py log -> "ok ..." or "stop: ..."; the last of the K Newton steps (K = --newton, default 2) ending above 1e-26 stops
# the run before the factor, which is formed at that state. Earlier steps are not gated.
K = int(sys.argv[2]) if len(sys.argv) > 2 else 2
steps = []
for ln in open(sys.argv[1]).read().split("\n"):
    m = re.search(r"newton (\d+): \|F\| ([0-9.e+-]+) -> ([0-9.e+-]+)", ln)
    if m: steps.append((int(m.group(1)), float(m.group(3))))
bad = ["newton %d ends at %.3e, above 1e-26" % (n, f) for n, f in steps if n == K and not (f <= 1e-26)]
print("stop: " + "; ".join(bad) if bad else "ok after %d newton step(s)%s" % (len(steps), "".join(", %d: %.3e" % s for s in steps)))
