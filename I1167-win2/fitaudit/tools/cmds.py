"""cmds.py RANK.json: for each script of the ranking, the command lines that the notes (and its docstring) give for it."""
import json, os, re, sys

REPO = "D:/choptuik-i1167"
rows = json.load(open(sys.argv[1]))
docs = []
for root in ("notes", "proof", "paper", "hp", "solver"):
    for dp, dn, fn in os.walk(os.path.join(REPO, root)):
        for x in fn:
            if x.endswith(".md"):
                docs.append(os.path.join(dp, x))
docs += [os.path.join(REPO, x) for x in ("GAMMA.md", "PROOF.md", "ALGORITHM.md", "README.md")]
text = {d: open(d, encoding="utf-8", errors="replace").read().splitlines() for d in docs}
out = {}
for f, n, lines, nums, where in rows:
    b = os.path.basename(f)
    rx = re.compile(r"python3?(?:\.exe)?\s+(?:-u\s+)?(?:[\w./-]*/)?" + re.escape(b) + r"((?:\s+[^`|]*?)?)\s*(?:`|\||$|#)")
    found = []
    for d, L in text.items():
        rel = os.path.relpath(d, REPO).replace("\\", "/")
        for i, l in enumerate(L):
            m = rx.search(l)
            if m:
                found.append((rel, i + 1, (b + " " + m.group(1)).strip()))
    doc = ""
    try:
        t = open(os.path.join(REPO, f), encoding="utf-8", errors="replace").read(4000)
        for l in t.splitlines():
            if re.search(r"python3?\s+" + re.escape(b), l):
                doc = l.strip()
                break
    except OSError:
        pass
    out[f] = {"nums": nums, "lines": lines, "found": found[:6], "doc": doc}
json.dump(out, open(sys.argv[2], "w"), indent=1)
k = 0
for f, v in out.items():
    if k >= int(sys.argv[3]):
        break
    k += 1
    print(f"## {f}  (numbers {v['nums']}, lines {v['lines']})")
    if v["doc"]:
        print(f"   doc : {v['doc'][:200]}")
    for rel, ln, c in v["found"][:4]:
        print(f"   note: {rel}:{ln}: {c[:200]}")
