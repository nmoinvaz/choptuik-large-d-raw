"""Independent check of ci_review.py's coverage parser (#1135).

Part 1. Lean's own list of the theorems that each MustFail file declares (an #eval appended to a copy of the file,
`run_indep.sh`) against the names that `ci_review.break_targets` reads from the source. Pass: the two sets agree for
every file.

Part 2. For each break, its statement (from Lean's line number) against its target's (from Theorems.lean's line),
by difflib's ratio, with the declared names removed. Pass: for each of the 21 breaks that coverage.txt maps by a target
line, the target is the closest statement among the theorems of its module that are not controls. Controls are left out
of the candidates because no break may target one (ci_review fails a control listed or broken as a target), and a
control restates its break's mutated statement under a negation, so it is closer than the true theorem by construction:
the first run, with controls among the candidates, failed wrongCentre and wrongRowGp on centre_rows_control and
hasDerivAt_rowGp_control (compare_v1.log). This changes the candidate set, not a threshold. A break that Lean did not
add (a statement that fails to elaborate, or a proof the kernel rejects) is reported in part 1 and left out of part 2.
Over all breaks the same is counted and reported, not judged. Control (--mutate=shift): every mapped break is given
the target of the next one in the list that differs; then each must fail.

Shared with the code under test: the MustFail files, Theorems.lean's list and coverage.txt's target lines. Not shared:
part 1 takes the names from Lean, not from a parser; part 2 does not use the wrong_ rule for the 21 mapped breaks.
"""
import difflib
import glob
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, "review")
import ci_review as C  # noqa: E402

D = "scratch1135/cov/indep"
mutate = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), None)


def statement(path, line):
    """The signature after a declaration's name, up to its first `:=`, whitespace collapsed."""
    src = open(path, encoding="utf-8").read().splitlines()[line - 1:line + 80]
    text = " ".join(src)
    m = re.search(r"\b(?:theorem|lemma)\s+\S+(.*?):=", text)
    return " ".join(m.group(1).split()) if m else None


theorems, where = {}, {}
for l in open("scratch1135/cov/theorems.out", encoding="utf-8"):
    k, n, mod, line = l.split()
    theorems[n] = k
    where[n] = (mod, int(line))
bymod = defaultdict(list)
for n, (mod, _) in where.items():
    bymod[mod].append(n)
cov, bad = C.load_coverage("review/coverage.txt")
assert not bad, bad
files = sorted(glob.glob("review/MustFail*.lean"))
breaks = C.break_targets(files, cov["target"])

fails = 0
print("part 1: Lean's declared theorems against the parser's")
lean, absent = {}, []
for f in files:
    b = os.path.basename(f)[:-5]
    out = open("%s/%s.out" % (D, b), encoding="utf-8").read()
    lean[f] = {m.group(1): int(m.group(2)) for m in re.finditer(r"^DECL (\S+) (\d+)$", out, re.M)}
    parsed = {d for g, d, _ in breaks if g == f}
    if set(lean[f]) - parsed:
        fails += 1
        print("  FAIL %s: declared by Lean, missed by the parser: %s" % (f, sorted(set(lean[f]) - parsed)))
    for d in sorted(parsed - set(lean[f])):
        absent.append((f, d))
        print("  absent %s %s: parsed, not added by Lean (reported, judged by hand)" % (f, d))
print("  %d files, %d theorems by Lean, %d by the parser, %d files with a name the parser missed, %d absent" %
      (len(files), sum(len(v) for v in lean.values()), len(breaks), fails, len(absent)))

print("part 2: each break's statement against its target's module")
breaks = [(f, d, t) for f, d, t in breaks if d in lean[f]]
mapped = [(f, d, t) for f, d, t in breaks if d in cov["target"]]
if mutate == "shift":
    ts = [t for _, _, t in mapped]
    mapped = [(f, d, next(u for u in ts[i + 1:] + ts[:i + 1] if u != t)) for i, (f, d, t) in enumerate(mapped)]
cache = {}


def stmt_of(n):
    if n not in cache:
        mod, line = where[n]
        cache[n] = statement(mod.replace(".", "/") + ".lean", line)
    return cache[n]


def is_control(n):
    return bool(C.CONTROL.search(n.rsplit(".", 1)[-1])) and n not in cov["notcontrol"]


def best(f, d, t):
    s = statement(f, lean[f][d])
    mod = where[t][0]
    scores = sorted(((difflib.SequenceMatcher(None, s, stmt_of(n) or "", autojunk=False).ratio(), n)
                     for n in bymod[mod] if n == t or not is_control(n)), reverse=True)
    rt = next(r for r, n in scores if n == t)
    return scores[0], rt


mfail = 0
for f, d, t in mapped:
    (r0, n0), rt = best(f, d, t)
    ok = n0 == t or rt == r0
    mfail += not ok
    print("  %s %s -> %s: ratio %.3f%s" % ("ok  " if ok else "FAIL", d, t, rt,
                                          "" if ok else ", closest %s at %.3f" % (n0, r0)))
print("  %d of %d mapped breaks have their target as the closest statement" % (len(mapped) - mfail, len(mapped)))
fails += mfail
if mutate is None:
    rest = [(f, d, t) for f, d, t in breaks if d not in cov["target"]]
    hit, miss = 0, []
    for f, d, t in rest:
        (r0, n0), rt = best(f, d, t)
        if n0 == t or rt == r0:
            hit += 1
        else:
            miss.append((d, t, rt, n0, r0))
    print("  by the wrong_ rule (reported, not judged): %d of %d have their target as the closest" % (hit, len(rest)))
    for d, t, rt, n0, r0 in sorted(miss, key=lambda x: x[2])[:15]:
        print("    %s -> %s %.3f; closest %s %.3f" % (d, t, rt, n0, r0))
    open(D + "/wrong_rule_misses.txt", "w").write("".join("%s %s %.3f %s %.3f\n" % m for m in miss))
print("PASS" if not fails else "FAIL (%d)" % fails)
sys.exit(1 if fails else 0)
