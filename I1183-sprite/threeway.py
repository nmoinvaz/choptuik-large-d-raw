# threeway.py K: win2's `table` stdout (first 20000 chars of the checks as indented JSON) against the same rendering of the committed
# file and of our regenerated file: the lines that differ in any of the three, leaf by leaf
import json, sys
K = sys.argv[1]
def render(fn):
    c = json.load(open(fn))
    return json.dumps({k: (v if "deviation" not in k else f"{len(v)} plants") for k, v in c.items()}, indent=1, default=str)[:20000].split("\n")
win = open(f"win2/out/planted_k{K}_table.out", newline="").read().replace("\r\n", "\n").rstrip("\n").split("\n")
com = render(f"/home/sprite/w1183/solver/inner_amp/planted_checks_k{K}.json")
lin = render(f"treeS/solver/inner_amp/planted_checks_k{K}.json")
print(f"lines: win2 {len(win)}, committed {len(com)}, linux {len(lin)}")
n = min(len(win), len(com), len(lin))
cats = {}
rows = []
for i in range(n - 1):               # the last line is cut at 20000 chars
    w, c, l = win[i], com[i], lin[i]
    if w == c == l: continue
    key = ("W=C" if w == c else "") + ("W=L" if w == l else "") + ("C=L" if c == l else "")
    key = key or "all three differ"
    cats[key] = cats.get(key, 0) + 1
    rows.append((i + 1, key, c.strip(), w.strip(), l.strip()))
print("lines that differ among the three, by which two agree:", cats)
for r in rows: print(f"{r[0]:5d} [{r[1]}] committed {r[2]} | win2 {r[3]} | linux {r[4]}")
