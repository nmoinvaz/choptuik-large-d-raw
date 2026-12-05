"""usage: grep_text.py <dir-name under src> <regex> [context chars=250] [maxhits=12]"""
import sys, re, os
d, pat = sys.argv[1], sys.argv[2]; c = int(sys.argv[3]) if len(sys.argv) > 3 else 250; mh = int(sys.argv[4]) if len(sys.argv) > 4 else 12
t = open(os.path.expanduser(f"~/out1215/src/{d}/paper.txt")).read()
pages = [(m.start(), int(m.group(1))) for m in re.finditer(r"=====PAGE (\d+)=====", t)]
def pg(pos):
    p = 0
    for s, n in pages:
        if s <= pos: p = n
    return p
n = 0
for m in re.finditer(pat, t, re.I):
    s = max(0, m.start() - c); e = min(len(t), m.end() + c)
    print(f"--- p.{pg(m.start())} @{m.start()}: " + re.sub(r"\s+", " ", t[s:e])); n += 1
    if n >= mh: break
print(f"[{n} shown]")
