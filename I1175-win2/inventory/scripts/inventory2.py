# inventory2.py: the producer of each check by rule, then the review list. Reads inv_auto.json, inv_addcommit.json, inv_usage.json, inv_census.json.
import csv, json, os, re, subprocess

ROOT = 'D:/choptuik-i1175'
S = 'C:/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/'
rows = json.load(open(S + 'inv_auto.json', encoding='utf-8'))
add = json.load(open(S + 'inv_addcommit.json', encoding='utf-8'))
usage = json.load(open(S + 'inv_usage.json', encoding='utf-8'))
cen = json.load(open(S + 'inv_census.json', encoding='utf-8'))
run = open(S + 'cn_run.txt', encoding='utf-8').read()
items = {n: int(a) for n, a, b in re.findall(r'^(\S+)\s+(\d+) of (\d+) pass', run, re.M)}


def git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True, encoding='utf-8', errors='replace').stdout


def md_cmds(base):
    out = []
    for l in git('grep', '-n', '-F', '--', base, '--', '*.md').splitlines():
        if re.search(r'python3?\s|\./|\.sh\b', l) and base in l:
            out.append(re.sub(r'\s+', ' ', l)[:230])
    return out[:2]


def is_raw(txt):
    return bool(re.search(r'raw-data|RAWDIR|RAW\b|T\d+-(?:mac|win)|I\d+-(?:mac|win|dh)', txt))


def pick(r):
    """(producer list, source, command, inputs)"""
    doc = r['doc']
    ds = [s for s in r['doc_scripts'] if not s.startswith(('hp/plot_', 'reproduce'))] or r['doc_scripts']
    if ds:
        return ds, 'docstring', [usage.get(s, {}).get('usage', [''])[0] if usage.get(s, {}).get('usage') else '' for s in ds], ('raw' if is_raw(doc) else 'repo')
    ms = []
    for d in r['data']:
        a = add.get(d)
        if a:
            ms += [m for m in a['mentions'] if m != 'check_numbers.py']
    ms = list(dict.fromkeys(ms))
    if ms:
        return ms[:3], 'adding commit', [usage.get(s, {}).get('usage', [''])[0] if usage.get(s, {}).get('usage') else '' for s in ms[:3]], ('raw' if is_raw(doc) else 'repo')
    cm = []
    for d in r['data'][:6]:
        cm += md_cmds(os.path.basename(d))
    if cm:
        return [], 'notes command', cm[:2], ('raw' if is_raw(doc) else 'repo')
    return [], 'NOT FOUND', [], ''


out = []
for r in rows:
    prod, how, cmd, inp = pick(r)
    c = {}
    for p in prod:
        for k, v in cen.get(p, {}).items():
            c[k] = c.get(k, 0) + v
    out.append(dict(check=r['name'], items=items.get(r['name'], 0), line=r['line'], producers=';'.join(prod), found_by=how,
                    command=' | '.join(x for x in cmd if x)[:300], inputs=inp, reads=';'.join(r['data'][:6]), census=json.dumps(c, sort_keys=True), doc=r['doc'][:200]))
json.dump(out, open(S + 'inv_rule.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
from collections import Counter
print(Counter(o['found_by'] for o in out))
for o in out:
    if o['found_by'] in ('NOT FOUND', 'notes command') or not o['producers']:
        print(f"{o['check']:24s} {o['found_by']:14s} reads {o['reads'][:110]}\n      cmd {o['command'][:200]}")
