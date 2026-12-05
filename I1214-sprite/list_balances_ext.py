"""balances_ext.txt from balances_ext.json (E1). No measured exponent is read."""
import collections
import json
import re

rows = json.load(open("balances_ext.json"))


def eq(strs):
    return "; ".join(re.sub(r"Eq\((.*), (.*)\)", r"\1 = \2", x) for x in strs) or "none"


out = ["E1 enumeration (balance_ext.py): %d consistent (case, balance) rows, all with delta > 0, beta > 0, Ap > 0, Am > 0." % len(rows)]
sets = collections.Counter((tuple(r["a"]), tuple(r["c"]) if r["c"] else None, tuple(r["p"]), tuple(r["m"])) for r in rows)
out.append("%d distinct dominant sets (a-eq, c-eq, p-eq, m-eq)." % len(sets))
out.append("")
out.append("By a-equation and c-equation dominant sets (rows):")
ac = collections.Counter((tuple(r["a"]), tuple(r["c"]) if r["c"] else None) for r in rows)
for k, v in sorted(ac.items(), key=lambda t: -t[1]):
    out.append("   a %-14s c %-14s %d rows" % ("{" + ",".join(k[0]) + "}", "NO balance" if k[1] is None else "{" + ",".join(k[1]) + "}", v))
out.append("")
out.append("By case of x against c (rows): " + ", ".join("%s %d" % kv for kv in collections.Counter(r["case_xc"] for r in rows).items()))
out.append("")
out.append("Distinct sets of relations on (Ap, Am, beta, rp, ra, sg), with the number of rows and the dominant a/c sets that give it:")
rel = collections.defaultdict(list)
for r in rows:
    rel[tuple(sorted(r["rel_meas"]))].append(r)
for k, v in sorted(rel.items(), key=lambda t: (len(t[0]), str(t[0]))):
    acs = sorted({("{" + ",".join(r["a"]) + "}", "none" if r["c"] is None else "{" + ",".join(r["c"]) + "}") for r in v})
    xcs = sorted({r["case_xc"] for r in v})
    out.append("   [%3d rows] %s   | a/c sets %s | x-vs-c cases %s" % (len(v), eq(k), "; ".join("a%s c%s" % t for t in acs), ",".join(xcs)))
open("balances_ext.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
