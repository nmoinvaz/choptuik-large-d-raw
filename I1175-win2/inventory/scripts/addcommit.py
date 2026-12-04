import json, os, re, subprocess
ROOT = 'D:/choptuik-i1175'
S = 'C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/'
rows = json.load(open(S + 'inv_auto.json', encoding='utf-8'))
data = sorted({d for r in rows for d in r['data'] if not d.startswith(('.claude', 'requirements'))})
def git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
out = {}
for d in data:
    if re.search(r'[{%*]', d):
        continue
    c = git('log', '--diff-filter=A', '--format=%h %s', '--', d).strip().splitlines()
    if not c:
        continue
    h, subj = c[-1].split(' ', 1)
    names = git('show', '--name-only', '--format=', h).split()
    pyc = [n for n in names if n.endswith('.py') and os.path.exists(os.path.join(ROOT, n))]
    stem = os.path.splitext(os.path.basename(d))[0]
    men = []
    for n in pyc:
        t = open(os.path.join(ROOT, n), encoding='utf-8', errors='replace').read()
        if stem in t or os.path.basename(d) in t:
            men.append(n)
    out[d] = dict(commit=h, subject=subj[:110], py_in_commit=pyc[:6], mentions=men[:4])
json.dump(out, open(S + 'inv_addcommit.json', 'w', encoding='utf-8'), indent=1)
for d, v in out.items():
    print(f"{d[-52:]:52s} {v['commit']} {v['mentions'][:3]} | {v['subject'][:80]}")
