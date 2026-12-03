"""Map each error of a MustFail log to the break (docstring through proof) that holds its line. Breaks are keyed by
their line, with the enclosing `namespace` (Dec, Ser) in their names, since `Dec.wrong_bin` and `Ser.wrong_bin` share
a short name. Run from lean/: python3 perbreak.py zt LOG [FILE], FILE defaulting to review/MustFail1135<suf>.lean"""
import re
import sys
suf = sys.argv[1]
log = open(sys.argv[2], encoding="utf-8").read()
assert "maxErrors" not in log, "Lean stopped at maxErrors"
path = sys.argv[3] if len(sys.argv) > 3 else "review/MustFail1135%s.lean" % suf
lines = open(path, encoding="utf-8").read().split("\n")
starts, ns = [], []
for i, l in enumerate(lines):
    m = re.match(r"namespace (\S+)$", l)
    if m:
        ns.append(m.group(1))
    elif re.match(r"end (Dec|Ser)$", l):
        ns.pop()
    if l.startswith("theorem wrong_"):
        j = i
        while j > 0 and not lines[j].startswith(("/--", "set_option")):
            j -= 1
        name = re.match(r"theorem (\S+)", l).group(1)
        starts.append((j + 1, ".".join([n for n in ns if n in ("Dec", "Ser")] + [name])))
assert len({n for _, n in starts}) == len(starts), "duplicate break names"
errs = []
for l in log.split("\n"):
    m = re.match(re.escape(path) + r":(\d+):\d+: error(.*)", l)
    if m:
        errs.append((int(m.group(1)), m.group(2)))
cnt = {n: 0 for _, n in starts}
kinds = {n: [] for _, n in starts}
for ln, msg in errs:
    owner = max((s for s in starts if s[0] <= ln), default=(0, None))[1]
    cnt[owner] = cnt.get(owner, 0) + 1
    kinds.setdefault(owner, []).append(msg.strip()[:60])
zero = [n for n, c in cnt.items() if c == 0]
NAME = r"[Uu]nknown (identifier|constant|namespace)|invalidField"
unk = [e for e in errs if re.search(NAME, e[1])]
only_name = [n for n, k in kinds.items() if k and all(re.search(NAME, x) for x in k)]
tmo = [n for n, k in kinds.items() if any("timeout" in x for x in k)]
print(len(starts), "breaks,", len(errs), "errors; without an error:", zero, "; name errors (unknown name, invalid field):",
      len(unk), "; breaks with only name errors:", only_name, "; breaks with a timeout:", tmo, "; outside a break:",
      cnt.get(None, 0))
sys.exit(1 if zero or only_name or tmo or cnt.get(None, 0) else 0)
