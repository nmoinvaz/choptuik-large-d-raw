"""Dev run of ci_review's coverage functions, with printed names from the Axioms sources (a proxy for their output)."""
import glob, re, sys, collections
sys.path.insert(0, "review")
import ci_review as C
theorems = {m.group(2): m.group(1) for m in re.finditer(r"^(theorem|private) (\S+) \S+ \d+$",
            open("scratch1135/cov/theorems.out").read(), re.M)}
printed = set()
for f in sorted(glob.glob("review/Axioms*.lean")):
    printed |= {m.group(1) for m in re.finditer(r"^#print axioms\s+(\S+)", open(f).read(), re.M)}
cov, bad = C.load_coverage(sys.argv[1]) if len(sys.argv) > 1 else ({k: {} for k in C.KINDS}, [])
print("bad", bad)
mf = sorted(glob.glob("review/MustFail*.lean"))
breaks = C.break_targets(mf, cov["target"])
print("breaks", len(breaks), "no target", sum(t is None for _, _, t in breaks))
errs = C.coverage(theorems, printed, breaks, cov)
print("errors", len(errs))
c = collections.Counter(w.split(":")[-1].strip() if w.startswith("review/") else w for _, w in errs)
for w, k in c.most_common(): print(k, w)
open("scratch1135/cov/dev_errs.txt", "w").write("".join("%s\t%s\n" % e for e in errs))
for name, caught in C.coverage_controls(theorems, printed, breaks, cov): print("control", name, caught)
