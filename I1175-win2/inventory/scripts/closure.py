import ast, json, os, re, sys
from collections import Counter
ROOT = 'D:/choptuik-i1175'
S = 'C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/'
sys.argv = ['x']
exec(open(S + 'inventory.py', encoding='utf-8').read().split("rows = []")[0])  # files, by_base, text, FAM, census
by_mod = {}
for f in files:
    if f.endswith('.py'):
        by_mod.setdefault(os.path.basename(f)[:-3], []).append(f)
def imports_of(f):
    try:
        t = ast.parse(text(f))
    except SyntaxError:
        return []
    mods = []
    for n in ast.walk(t):
        if isinstance(n, ast.Import):
            mods += [a.name.split('.')[0] for a in n.names]
        elif isinstance(n, ast.ImportFrom) and n.module:
            mods.append(n.module.split('.')[0])
    out = []
    d = os.path.dirname(f)
    for m in dict.fromkeys(mods):
        c = by_mod.get(m, [])
        if not c:
            continue
        same = [x for x in c if os.path.dirname(x) == d]
        out.append((same or c)[0])
    return out
def closure(f):
    seen, todo = [], [f]
    while todo:
        x = todo.pop()
        if x in seen or x == 'check_numbers.py':
            continue
        seen.append(x)
        todo += imports_of(x)
    return seen
rows = json.load(open(S + 'inv_out/inventory.json', encoding='utf-8'))
fam_scripts = Counter()
allcl = set()
for r in rows:
    starts = [p for p in r['producers'].split(';') if p] + [p for p in r['imports'].split(';') if p]
    cl = []
    for s in starts:
        for x in closure(s):
            if x not in cl:
                cl.append(x)
    c = Counter()
    for x in cl:
        for k, v in census(x).items():
            c[k] += v
    r['closure'] = len(cl)
    r['census'] = json.dumps(dict(c), sort_keys=True)
    allcl.update(cl)
json.dump(rows, open(S + 'inv_out/inventory.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
import csv
with open(S + 'inv_out/inventory.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
for x in allcl:
    for k in census(x):
        fam_scripts[k] += 1
print(len(allcl), 'scripts in the closure of all producers;', 'scripts per routine family (static regex census):')
print(dict(fam_scripts.most_common()))
chk = Counter()
for r in rows:
    for k in json.loads(r['census']):
        chk[k] += 1
print('checks per family:', dict(chk.most_common()))
print('closure sizes: max', max(r['closure'] for r in rows), 'median', sorted(r['closure'] for r in rows)[len(rows)//2])
