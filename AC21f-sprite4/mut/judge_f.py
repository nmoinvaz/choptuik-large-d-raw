"""Matrix of the reviewer's 22 mutations against the fixed file: parses SPRITE_OUT/mut/logs and the reviewer's matrix.md."""
import re, glob, json, os
import mpmath as mp
mp.mp.dps = 100
rs = mp.mpf(json.load(open('REVIEW_OUT/runs/my_rstar.json'))['rstar'])
LOGS = 'SPRITE_OUT/mut/logs'
old = {}
for line in open('REVIEW_OUT/mut/matrix.md'):
    c = [x.strip() for x in line.strip().strip('|').split('|')]
    if len(c) >= 8 and re.match(r'm\d\d_', c[0]):
        old[c[0]] = dict(what=c[1], outcome=c[6], note=c[7])
runs = {}
for f in sorted(glob.glob(LOGS + '/*.log')):
    nm = os.path.basename(f)[:-4]; tag, rest = nm.rsplit('_th', 1); th, mode = rest.split('_')
    runs.setdefault(tag, {})[(mode, th)] = open(f).read()
def done(t): return t is not None and 'exit' in t.strip().splitlines()[-1]
def enc(t):
    if not done(t): return None
    v = re.search(r"^RESULT: (PASS|FAIL)", t, re.M); v = v.group(1) if v else "CRASH"
    m = re.search(r"RESULT: r in \[(\S+), (\S+)\]\s+width (\S+)", t)
    fl = re.findall(r"^(?:\[\s*\d+ s\] )?FAIL: (.*)$", t, re.M)
    if v == "CRASH":
        tb = re.findall(r"^(\w*Error.*)$", t, re.M); fl = ["CRASH " + (tb[-1] if tb else "")]
    inside = None; w = "-"
    if m:
        lo, hi = mp.mpf(m.group(1)), mp.mpf(m.group(2)); inside = bool(lo < rs < hi); w = m.group(3)
    # the check that fired: the line before the FAIL line names it; keep the FAIL text and the nearest 'honesty'/'Krawczyk' line
    why = fl[0][:110] if fl else ""
    if fl:
        pre = re.findall(r"^\[\s*\d+ s\] (honesty[^\n]*False[^\n]*|Krawczyk step[^\n]*False[^\n]*|DG0\(z_c\)[^\n]*)$", t, re.M)
    return dict(v=v, w=w, inside=inside, why=why)
def selft(t):
    if not done(t): return None
    m = re.search(r"selftest: (PASS|FAIL) \((\d+)/(\d+) items\)", t)
    fails = re.findall(r"^\s+(S\d+\w*)[^:]*: FAIL", t, re.M)
    return dict(v=m.group(1) if m else "CRASH", fails=fails)
def cell(e):
    if e is None: return "pending"
    if e['v'] == 'PASS':
        return f"PASS, w {e['w']}, " + ("r* in" if e['inside'] else "**r* OUT**")
    return "FAIL: " + e['why']
rows = []
tags = sorted(t for t in runs if t.startswith('m') or t.startswith('x') or t == 'base')
for tag in tags:
    d = runs[tag]
    e100, e1000, pl, st = enc(d.get(('enclose', '100'))), enc(d.get(('enclose', '1000'))), enc(d.get(('plant', '100'))), selft(d.get(('selftest', '100')))
    rows.append((tag, e100, e1000, pl, st))
print("| mutation | review's verdict (old file) | selftest --quick | enclose θ_s=100 | enclose θ_s=1000 | enclose --plant | now |")
print("|---|---|---|---|---|---|---|")
for tag, e100, e1000, pl, st in rows:
    o = old.get(tag)
    ov = (o['outcome'] + ("; " + o['note'] if o['note'] else "")) if o else "-"
    stc = "-" if st is None else (st['v'] + (" " + ",".join(st['fails']) if st['fails'] else ""))
    fails = [e for e in (e100, e1000) if e and e['v'] != 'PASS']
    passes = [e for e in (e100, e1000) if e and e['v'] == 'PASS']
    if e100 is None or e1000 is None: now = "pending"
    elif len(fails) == 2: now = "CAUGHT by enclose (both weights)"
    elif len(fails) == 1: now = "CAUGHT at one weight only"
    elif all(e['inside'] for e in passes): now = "passes, r* inside"
    else: now = "**WRONG INTERVAL PASSES**"
    plc = "-" if pl is None else ("PASS" if pl['v'] == 'PASS' else "FAIL: " + pl['why'])
    print(f"| {tag} | {ov} | {stc} | {cell(e100)} | {cell(e1000)} | {plc} | {now} |")
