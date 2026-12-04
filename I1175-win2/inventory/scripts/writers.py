import json, os, re
ROOT = 'D:/choptuik-i1175'
S = 'C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/'
files = [l.strip() for l in open(S + 'repo_files.txt', encoding='utf-8') if l.strip()]
pys = [f for f in files if f.endswith('.py') and not f.startswith('tests/') and f != 'check_numbers.py']
rows = json.load(open(S + 'inv_auto.json', encoding='utf-8'))
T = {}
def text(f):
    if f not in T:
        T[f] = open(os.path.join(ROOT, f), encoding='utf-8', errors='replace').read()
    return T[f]
WR = re.compile(r'open\([^)]*[\'"][wa]b?[\'"]|json\.dump|savez|DictWriter|csv\.writer|to_csv|\.write\(|write_text|np\.save')
data = sorted({d for r in rows for d in r['data']})
print(len(data), 'distinct data files')
out = {}
for d in data:
    b = os.path.basename(d)
    stem = re.split(r'[{%*]', b)[0] if re.search(r'[{%*]', b) else b
    cand = []
    for p in pys:
        t = text(p)
        if stem and stem in t and WR.search(t):
            # a write call within 600 characters of a mention
            for m in re.finditer(re.escape(stem), t):
                w = t[max(0, m.start() - 400): m.end() + 400]
                if WR.search(w):
                    cand.append(p); break
    out[d] = cand
    print(f"{d:70s} {cand[:5]}")
json.dump(out, open(S + 'inv_writers.json', 'w', encoding='utf-8'), indent=1)
