"""Check an axioms log: every #print axioms line names only propext, Classical.choice and Quot.sound (or none), and
the count matches the file's #print lines. One line per name, so primed names (`mk_coeff'`) count.
python3 axcheck.py AXFILE LOG"""
import re
import sys
n = sum(1 for l in open(sys.argv[1], encoding="utf-8") if l.startswith("#print axioms"))
log = open(sys.argv[2], encoding="utf-8").read()
ok = {"propext", "Classical.choice", "Quot.sound"}
dep = re.findall(r"^'(.+)' depends on axioms: \[([^\]]*)\]$", log, re.M)
none = re.findall(r"^'(.+)' does not depend on any axioms$", log, re.M)
bad = [(t, a) for t, a in dep if not set(x.strip() for x in a.split(",")) <= ok]
err = len(re.findall(r": error", log))
print("%d #print lines; %d with axioms, %d with none; outside the three: %s; errors: %d" % (n, len(dep), len(none), bad, err))
sys.exit(0 if len(dep) + len(none) == n and not bad and not err else 1)
