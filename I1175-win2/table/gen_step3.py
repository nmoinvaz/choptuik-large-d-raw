# gen_step3.py: the numbers of the step 3 report, from the runs (no hand-typed figure). usage: python gen_step3.py RUNDIR SCRIPTS.csv INVENTORY.json OUTDIFF.json > report_numbers.md
import csv, json, os, sys
from collections import Counter, defaultdict

rundir, scripts_csv, inv_json, outdiff_json = sys.argv[1:5]
rows = list(csv.DictReader(open(scripts_csv, encoding='utf-8')))
inv = json.load(open(inv_json, encoding='utf-8'))
notrun = json.load(open(os.path.join(rundir, 'not_run.json'), encoding='utf-8'))
valid = [r for r in rows if r['valid'] == 'True']
ran_scripts = {r['script'] for r in valid}
producers = {}
for c in inv:
    for p in c['producers'].split(';'):
        if p:
            producers.setdefault(p, []).append(c['check'])
items = {c['check']: c['items'] for c in inv}
print(f"RUNS {len(rows)} valid {len(valid)} scripts {len(ran_scripts)} seconds {sum(float(r['seconds']) for r in rows):.0f} calls {sum(int(r['calls_audited'] or 0) for r in rows)} "
      f"zero-call runs {sum(1 for r in valid if int(r['calls_audited'] or 0) == 0)} longest {max(rows, key=lambda r: float(r['seconds']))['run']} {max(float(r['seconds']) for r in rows):.0f}")
print('EXIT', dict(Counter(r['exit'] for r in rows)))
print()
print('| run | script | exit | seconds | calls audited | worst error | its condition number | where |')
print('|---|---|---|---|---|---|---|---|')
ws = sorted([r for r in valid if r['worst_err']], key=lambda r: -float(r['worst_err']))[:10]
for r in ws:
    print(f"| `{r['run']}` | `{r['script']}` | {r['exit']} | {float(r['seconds']):.0f} | {r['calls_audited']} | {float(r['worst_err']):.1e} | {float(r['worst_cond']):.1e} | `{r['worst_func']}` {r['worst_where']} |")
print()
print('NOT RUN (producers of the inventory without a valid run):')
nr = sorted(p for p in producers if p not in ran_scripts)
for p in nr:
    n = sum(items[c] for c in producers[p])
    print(f"- {p}: {n} items, checks {', '.join(sorted(set(producers[p]))[:4])}{'...' if len(set(producers[p])) > 4 else ''}: {notrun.get(p, '(a library imported by the checks: run in process by check_numbers.py)')[:260]}")
print()
print('OWN EXIT 1:')
for r in rows:
    if r['exit'] != '0':
        print(f"- {r['run']}: exit {r['exit']} {r['why'][:100]}")
print()
if os.path.exists(outdiff_json):
    print('REGENERATED vs COMMITTED:')
    for o in json.load(open(outdiff_json, encoding='utf-8')):
        print('-', o)
