import re, sys, os
O = '<out>/controls'
rows = [l.rstrip('\n') for l in open(f'{O}/TABLE.txt') if '|' in l]
print('| control | command | expected exit | exit | deciding output line(s) |')
print('|---|---|---|---|---|')
for l in rows:
    name, want, got, ok, cmd = [x.strip() for x in l.split('|', 4)]
    log = open(f'{O}/{name}.log').read().splitlines()
    cmd = cmd.replace('<out>/', '~/outac26/').replace('python3 solver/proof/wavemap_f1_enclose.py', 'wf1')
    mut = name.startswith('M_')
    if mut:
        fails = [x for x in log if re.search(r'\] FAIL|Traceback|Error', x)]
        res = [x for x in log if x.startswith('RESULT:')]
        dec = fails[:2] + res
    elif name == 'P0_selftest':
        dec = [x for x in log if x.startswith('selftest:')]
    elif 'center' in cmd.split('wf1')[1].split()[:1]:
        dec = [x for x in log if x.startswith('a =') or x.startswith('b =')]
    else:
        dec = [x for x in log if 'RESULT f' in x or x.startswith('RESULT:')]
    dec = ['`' + re.sub(r'^\[\s*\d+ s\] ', '', x)[:210].replace('|', '/') + '`' for x in dec]
    print(f"| {name} | `{cmd}` | {want.replace('want exit ','')} | {got.replace('got exit ','')} {'' if ok=='OK' else '**MISMATCH**'} | " + '<br>'.join(dec) + ' |')
