"""Map each error of a MustFail log to the break (docstring through proof) that holds its line. Breaks are keyed by
their full namespace path, since `Rb.wrong_mem_add` and `Cb.wrong_mem_add` share a short name. Run from lean/:
python3 perbreak_zv.py SUF LOG [FILE], FILE defaulting to review/MustFail1135<SUF>.lean. Exit 1 when a break has no
error, only name errors, only errors in its statement (before its `:=` or first `|`, so the statement did not elaborate) or
a timeout, or when an error lies outside every break."""
import re
import sys

suf = sys.argv[1]
log = open(sys.argv[2], encoding="utf-8").read()
assert "maxErrors" not in log, "Lean stopped at maxErrors"
path = sys.argv[3] if len(sys.argv) > 3 else "review/MustFail1135%s.lean" % suf
lines = open(path, encoding="utf-8").read().split("\n")
starts, scope, by = [], [], {}
for i, l in enumerate(lines):
    if m := re.match(r"namespace (\S+)$", l):
        scope.append(("ns", m.group(1)))
    elif m := re.match(r"(noncomputable )?section( (\S+))?$", l):
        scope.append(("sec", m.group(3) or ""))
    elif m := re.match(r"end( (\S+))?$", l):
        kind, name = scope.pop()
        assert name == (m.group(2) or ""), "unbalanced end at line %d" % (i + 1)
    if m := re.match(r"theorem (\S*wrong_\S*)", l):
        j = i
        while j > 0 and not lines[j].startswith(("/--", "set_option")):
            j -= 1
        name = ".".join([n for k, n in scope if k == "ns"] + [m.group(1)])
        starts.append((j + 1, name))
        k, END = i, r":=( |$)|^  \| "
        while not re.search(END, lines[k]):
            k += 1
            assert not lines[k].startswith("theorem "), "no := or | after the statement at line %d" % (i + 1)
        by[name] = (k + 1, re.search(END, lines[k]).start())
assert all(k == "sec" for k, _ in scope), "unclosed namespace"  # a section may stay open at EOF
assert len({n for _, n in starts}) == len(starts), "duplicate break names"
errs = []
for l in log.split("\n"):
    if m := re.match(re.escape(path) + r":(\d+):(\d+): error(.*)", l):
        errs.append((int(m.group(1)), m.group(3), int(m.group(2))))
cnt = {n: 0 for _, n in starts}
kinds = {n: [] for _, n in starts}
stmt = {n: 0 for _, n in starts}
for ln, msg, col in errs:
    owner = max((s for s in starts if s[0] <= ln), default=(0, None))[1]
    cnt[owner] = cnt.get(owner, 0) + 1
    kinds.setdefault(owner, []).append(msg.strip()[:60])
    if owner is not None and (ln, col) < by[owner]:
        stmt[owner] += 1
zero = [n for n, c in cnt.items() if n is not None and c == 0]
NAME = r"[Uu]nknown (identifier|constant|namespace)|invalidField"
unk = [e for e in errs if re.search(NAME, e[1])]
only_name = [n for n, k in kinds.items() if k and all(re.search(NAME, x) for x in k)]
tmo = [n for n, k in kinds.items() if any("timeout" in x for x in k)]
only_stmt = [n for n in stmt if cnt[n] and stmt[n] == cnt[n]]
print(len(starts), "breaks,", len(errs), "errors; without an error:", zero, "; name errors:", len(unk),
      "; breaks with only name errors:", only_name, "; breaks with only statement errors:", only_stmt,
      "; breaks with a timeout:", tmo, "; outside a break:", cnt.get(None, 0))
sys.exit(1 if zero or only_name or only_stmt or tmo or cnt.get(None, 0) else 0)
