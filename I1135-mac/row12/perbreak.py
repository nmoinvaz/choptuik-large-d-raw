"""Map each error of mf.log to the break (docstring through proof) that holds its line. Run from lean/."""
import re
lines = open("review/MustFail1135m.lean", encoding="utf-8").read().split("\n")
starts = []
for i, l in enumerate(lines):
    if l.startswith("theorem wrong_"):
        j = i
        while j > 0 and not lines[j].startswith("/--"):
            j -= 1
        starts.append((j + 1, re.match(r"theorem (\S+)", l).group(1)))
errs = []
for l in open("scratch1135/r12/mf.log", encoding="utf-8"):
    m = re.match(r"review/MustFail1135m.lean:(\d+):\d+: error(.*)", l)
    if m:
        errs.append((int(m.group(1)), m.group(2)))
cnt = {n: 0 for _, n in starts}
kinds = {n: [] for _, n in starts}
for ln, msg in errs:
    owner = max((s for s in starts if s[0] <= ln), default=(0, None))[1]
    cnt[owner] = cnt.get(owner, 0) + 1
    kinds.setdefault(owner, []).append(msg.strip()[:60])
zero = [n for n, c in cnt.items() if c == 0]
unk = [e for e in errs if re.search(r"[Uu]nknown (identifier|constant|namespace)", e[1])]
tmo = [n for n, k in kinds.items() if any("timeout" in x for x in k)]
print(len(starts), "breaks,", len(errs), "errors; without an error:", zero, "; unknown-name errors:", len(unk),
      "; breaks with a timeout:", tmo, "; outside a break:", cnt.get(None, 0))
