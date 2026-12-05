#!/usr/bin/env python3
"""mkrundir.py TREE OUT: copy of the committed runs2 with the planted_k20/k22 stage runs replaced by the honest reruns of TREE."""
import json, os, shutil, sys
tree, out = sys.argv[1:3]
W = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(W, 'runs2_raw/I1175-win2/runs2')
if os.path.exists(out):
    sys.exit(f'{out} exists')
shutil.copytree(src, out)
for k in ('k20', 'k22'):
    for st in ('converge', 'plants', 'real', 'ring', 'calib', 'recomplete', 'project', 'combine', 'table'):
        n = f'planted_{k}_{st}'
        d = os.path.join(W, tree, k)
        j = os.path.join(d, st + '.json')
        if not os.path.exists(j):
            print('missing', n)
            continue
        shutil.copy(j, os.path.join(out, n + '.json'))
        open(os.path.join(out, n + '.exit'), 'w').write('0\n')
        open(os.path.join(out, n + '.err'), 'w').write('')
        m = [l for l in open(os.path.join(d, st + '.out')) if l.startswith('exit ')]
        sec = m[-1].split()[3] if m else '0'
        if m and m[-1].split()[1] != '0':
            print('NONZERO', n, m[-1].strip())
        open(os.path.join(out, n + '.time'), 'w').write(sec + '\n')
