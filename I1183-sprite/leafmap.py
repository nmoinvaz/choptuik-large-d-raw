# leafmap.py K: every leaf that differs between the committed checks file and ours, with win2's value where its `table` stdout
# (the first 20000 characters of the file as indented JSON) reaches it; verdict: which two of the three agree
import json, sys
K = sys.argv[1]
def leaves(x, p=""):
    if isinstance(x, dict):
        if not x: yield p, x; return
        for k, v in x.items(): yield from leaves(v, p + "/" + str(k))
    elif isinstance(x, list):
        if not x: yield p, x; return
        for i, v in enumerate(x): yield from leaves(v, p + f"[{i}]")
    else: yield p, x
def render(c):
    return json.dumps({k: (v if "deviation" not in k else f"{len(v)} plants") for k, v in c.items()}, indent=1, default=str)[:20000].split("\n")
com = json.load(open(f"/home/sprite/w1183/solver/inner_amp/planted_checks_k{K}.json"))
lin = json.load(open(f"treeS/solver/inner_amp/planted_checks_k{K}.json"))
win = open(f"win2/out/planted_k{K}_table.out", newline="").read().replace("\r\n", "\n").rstrip("\n").split("\n")
# the table stage replaces "...deviation" keys by a string: apply the same to the committed copy to align lines with leaves
tcom = {k: (v if "deviation" not in k else f"{len(v)} plants") for k, v in com.items()}
L = list(leaves(tcom)); Ll = dict(leaves({k: (v if "deviation" not in k else f"{len(v)} plants") for k, v in lin.items()}))
lines = render(com)
scal = [i for i, l in enumerate(lines) if l.strip().rstrip(",") not in ("{", "}", "[", "]") and not l.rstrip().endswith(("{", "["))]
assert len(scal) >= 1
# align: the i-th scalar line is the i-th leaf (verify on the committed values)
ok = 0
for (p, v), i in zip(L, scal):
    s = lines[i].strip().rstrip(",")
    tail = s.split(": ", 1)[1] if s.split('"')[-2:-1] and '": ' in s else s
    ok += (json.dumps(v, default=str) == tail)
print(f"alignment: {ok} of {min(len(L), len(scal))} scalar lines carry the committed leaf's own text")
rows = []
for (p, v), i in zip(L, scal):
    x = Ll.get(p)
    if x == v: continue
    wl = win[i].strip().rstrip(",") if i < len(win) - 1 else None
    wtxt = wl.split(": ", 1)[1] if wl and '": ' in wl else wl
    rows.append((p, v, x, wtxt))
# leaves past the 20000 characters (not aligned): list the rest with win2 unknown
done = {r[0] for r in rows}
for p, v in L:
    x = Ll.get(p)
    if x != v and p not in done: rows.append((p, v, x, None))
cats = {"W=L": 0, "W=C": 0, "all differ": 0, "win2 n/a": 0}
out = []
for p, c, l, w in rows:
    cj, lj = json.dumps(c), json.dumps(l)
    if w is None: v = "win2 n/a"
    elif w == lj: v = "W=L"
    elif w == cj: v = "W=C"
    else: v = "all differ"
    cats[v] += 1
    out.append(f"| `{p}` | {cj} | {w} | {lj} | {v} |")
print(f"differing leaves {len(rows)}: ", cats)
open(f"leafmap_k{K}.md", "w").write("| leaf | committed (Mac) | win2 | Linux | verdict |\n|---|---|---|---|---|\n" + "\n".join(out) + "\n")
