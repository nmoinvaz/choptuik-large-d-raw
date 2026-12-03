"""Survey: which user-written DSS theorems are printed by an Axioms file and broken by a MustFail file."""
import glob, re, sys, collections
rows = [l.split() for l in open("scratch1135/cov/enum.out") if l.startswith("DSS")]
thm = {r[1]: r[0] for r in rows if r[2] == "thm" and r[3] == "true" and r[4] == "false" and r[6] == "false"}
alln = {r[1] for r in rows}
def decls(path):
    """(declared name, line) of every theorem/lemma, with the namespace stack applied."""
    stack, out = [], []
    for i, l in enumerate(open(path, encoding="utf-8"), 1):
        m = re.match(r"\s*namespace\s+(\S+)", l)
        if m: stack.append(("ns", m.group(1))); continue
        m = re.match(r"\s*(noncomputable\s+)?section\b\s*(\S*)", l)
        if m: stack.append(("sec", m.group(2))); continue
        m = re.match(r"\s*end\b\s*(\S*)", l)
        if m and stack: stack.pop(); continue
        m = re.match(r"\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)?(theorem|lemma)\s+(\S+)", l)
        if m:
            ns = ".".join(v for k, v in stack if k == "ns")
            out.append(((ns + "." if ns else "") + m.group(2), i))
    return out
printed, unres_ax = collections.defaultdict(list), []
for f in sorted(glob.glob("review/Axioms*.lean")):
    for i, l in enumerate(open(f, encoding="utf-8"), 1):
        m = re.match(r"#print axioms\s+(\S+)", l)
        if m:
            n = m.group(1)
            if n in thm: printed[n].append(f)
            elif n not in alln: unres_ax.append((f, i, n))
broken, unres_mf, other_mf = collections.defaultdict(list), [], []
for f in sorted(glob.glob("review/MustFail*.lean")):
    for n, i in decls(f):
        parts = n.split(".")
        k = [j for j, p in enumerate(parts) if p.startswith("wrong_")]
        if not k: other_mf.append((f, i, n)); continue
        parts[k[-1]] = parts[k[-1]][len("wrong_"):]
        t = ".".join(parts)
        if t in thm: broken[t].append(f)
        else: unres_mf.append((f, i, n, t))
ctl = {n for n in thm if "control" in n.split(".")[-1]}
print("theorems", len(thm), "controls(name)", len(ctl))
print("printed", len(printed), "not printed", len(set(thm) - set(printed)))
print("broken", len(broken), "non-control not broken", len(set(thm) - set(broken) - ctl), "controls broken", len(ctl & set(broken)))
print("unresolved #print axioms", len(unres_ax), unres_ax[:5])
print("unresolved wrong_", len(unres_mf)); [print("  ", x) for x in unres_mf[:30]]
print("MustFail decls without wrong_", len(other_mf)); [print("  ", x) for x in other_mf[:30]]
mods = collections.Counter(thm[n] for n in set(thm) - set(printed))
print("not printed by module:", dict(mods))
mods = collections.Counter(thm[n] for n in set(thm) - set(broken) - ctl)
print("non-control not broken by module:", dict(mods))
open("scratch1135/cov/notbroken.txt", "w").write("\n".join(sorted("%s %s" % (thm[n], n) for n in set(thm) - set(broken) - ctl)) + "\n")
open("scratch1135/cov/notprinted.txt", "w").write("\n".join(sorted("%s %s" % (thm[n], n) for n in set(thm) - set(printed))) + "\n")
