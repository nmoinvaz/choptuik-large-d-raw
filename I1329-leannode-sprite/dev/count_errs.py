import re, sys
src = open(sys.argv[1]).read().split("\n")
out = open(sys.argv[2]).read()
errs = [int(m.group(1)) for m in re.finditer(r"^(\d+):\d+: error", out, re.M)]
warn = [int(m.group(1)) for m in re.finditer(r"^(\d+):\d+: warning", out, re.M)]
starts = [(i+1, re.match(r"theorem (wrong_\w+)", l).group(1)) for i, l in enumerate(src) if re.match(r"theorem wrong_", l)]
res = {}
other = []
for e in errs:
    owner = None
    for (ln, nm) in starts:
        if ln <= e: owner = nm
    # decide if error is within the wrong_ theorem (before next non-theorem content): approximate
    res[owner] = res.get(owner, 0) + 1
print("errors", len(errs), "warnings", len(warn))
for ln, nm in starts:
    print(nm, res.get(nm, 0))
