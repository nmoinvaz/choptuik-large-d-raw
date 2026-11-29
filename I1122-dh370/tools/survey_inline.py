#!/usr/bin/env python3
"""List each #[inline(always)] site of a multidouble tree: file, line, fn name, body length in lines.

usage: survey_inline.py <tree> [--base <git rev>]   (reads <rev>:src/... when --base is given)
"""
import re, subprocess, sys, json, collections

tree = sys.argv[1]
rev = sys.argv[sys.argv.index('--base') + 1] if '--base' in sys.argv else None
files = subprocess.check_output(['git', '-C', tree, 'ls-files', 'src'], text=True).split()
files = [f for f in files if f.endswith('.rs')]
PAT = '#[inline(always)]'
sites = []
for f in files:
    txt = subprocess.check_output(['git', '-C', tree, 'show', f'{rev}:{f}'], text=True) if rev else open(f'{tree}/{f}').read()
    lines = txt.split('\n')
    for i, l in enumerate(lines):
        if PAT not in l:
            continue
        if l.lstrip().startswith('///') or l.lstrip().startswith('//'):
            continue
        # next `fn` within 8 lines, else a closure or other item
        name = None; j0 = None
        for j in range(i, min(i + 8, len(lines))):
            m = re.search(r'\bfn\s+(\w+)', lines[j])
            if m:
                name = m.group(1); j0 = j; break
        if name is None:
            sites.append(dict(file=f, line=i + 1, name='<closure/other>', body=0)); continue
        # body length by brace matching from first '{' at or after j0
        depth = 0; started = False; body = 0
        for j in range(j0, len(lines)):
            for ch in lines[j].split('//')[0]:
                if ch == '{': depth += 1; started = True
                elif ch == '}': depth -= 1
            if started and depth == 0:
                body = j - j0 + 1; break
            if not started and lines[j].rstrip().endswith(';'):
                body = 1; break  # declaration only
        sites.append(dict(file=f, line=i + 1, name=name, body=body))
if '--out' in sys.argv: json.dump(sites, open(sys.argv[sys.argv.index('--out') + 1], 'w'))
by = collections.defaultdict(list)
for s in sites: by[s['file']].append(s)
print(f'{"file":22s} {"n":>4s} {"sum":>6s} {"max":>5s} {">=30":>5s} {">=60":>5s}')
for f, ss in sorted(by.items(), key=lambda kv: -len(kv[1])):
    b = [s['body'] for s in ss]
    print(f'{f:22s} {len(ss):4d} {sum(b):6d} {max(b):5d} {sum(x>=30 for x in b):5d} {sum(x>=60 for x in b):5d}')
print('total', len(sites))
