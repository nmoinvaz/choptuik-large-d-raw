#!/usr/bin/env python3
"""merge_eval.py WORKTREE LABEL K [PFULL_DIR]: merge the stage reruns of LABEL/kK into the stored files of WORKTREE (in place), keeping what a stage did not recompute.
Prints the names of replaced checks keys and records."""
import json, os, sys
wt, label, K = sys.argv[1:4]
pfull = sys.argv[4] if len(sys.argv) > 4 else None
IA = f'{wt}/solver/inner_amp'
W = os.path.expanduser(f'~/Source/i1185-dh370-work/{label}')
chk = json.load(open(f'{IA}/planted_checks_k{K}.json'))
recs = {}
order = []
for l in open(f'{IA}/planted_results_k{K}.jsonl'):
    if l.strip():
        r = json.loads(l); recs[r['name']] = r; order.append(r['name'])
dirs = [f'{W}/k{K}/data_{s}' for s in ('converge', 'plants-check', 'plants', 'real', 'ring', 'calib', 'recomplete', 'project', 'combine')]
if pfull:
    dirs.append(pfull)
rep_k, rep_r = [], []
for d in dirs:
    if not os.path.exists(f'{d}/planted_checks_k{K}.json'):
        continue
    c = json.load(open(f'{d}/planted_checks_k{K}.json'))
    for k, v in c.items():
        if chk.get(k) != v:
            chk[k] = v; rep_k.append(k)
    for l in open(f'{d}/planted_results_k{K}.jsonl'):
        if not l.strip():
            continue
        r = json.loads(l)
        o = recs.get(r['name'])
        if o is None or {k: v for k, v in o.items() if k != 'seconds'} != {k: v for k, v in r.items() if k != 'seconds'}:
            if o is None:
                order.append(r['name'])
            recs[r['name']] = r; rep_r.append(r['name'])
json.dump(chk, open(f'{IA}/planted_checks_k{K}.json', 'w'), indent=1)
open(f'{IA}/planted_results_k{K}.jsonl', 'w').write(''.join(json.dumps(recs[n]) + '\n' for n in order))
print('checks keys replaced:', sorted(set(rep_k)))
print('records replaced:', len(set(rep_r)), sorted(set(rep_r))[:6])
