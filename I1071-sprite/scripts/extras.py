import json, collections, sys
sys.path.insert(0, '/home/sprite/out1071/scripts')
import classify
W = '/home/sprite/out1071/work/'
A = json.load(open(W + 'analysis2_all.json')); F = {x['branch']: x for x in json.load(open(W + 'final.json'))}
out = {}
# 1. threshold sensitivity of the automatic file/branch classifier
sens = {}
for HI, LO in [(0.85, 0.25), (0.90, 0.35), (0.95, 0.45)]:
    classify.HI, classify.LO = HI, LO
    cnt = collections.Counter(classify.branch_class(r['files'])[0] for r in A.values())
    sens[f"HI={HI},LO={LO}"] = dict(cnt)
out['sens'] = sens
classify.HI, classify.LO = 0.90, 0.35
# 2. crosstab auto suggestion x final class
ct = collections.Counter((x['suggest'], x['class']) for x in F.values())
out['crosstab'] = {f"{a}->{b}": n for (a, b), n in sorted(ct.items())}
# 3. + commits per class
pc = collections.Counter()
for x in F.values(): pc[x['class']] += x['n_commits']
out['plus_per_class'] = dict(pc)
# 4. Co-Authored-By trailers in '+' commits of MISSING/PART branches
co = {}
for b, r in A.items():
    n = sum(1 for c in r['commits'] if 'co-authored-by' in c['body'].lower())
    if n: co[b.replace('origin/', '')] = n
out['coauthored'] = {k: v for k, v in co.items() if F[k]['class'] in ('MISSING', 'PART')}
# 5. MISSING/PART whose named issues are all closed
closed_only = []; open_any = []
for k, x in F.items():
    if x['class'] not in ('MISSING', 'PART'): continue
    states = [s.split(':')[1] for s in x['issue_state'].split() if ':' in s]
    known = [s for s in states if s in ('open', 'closed')]
    if known and all(s == 'closed' for s in known): closed_only.append(k)
    elif 'open' in known: open_any.append(k)
out['closed_only'] = closed_only; out['open_any'] = open_any
out['no_issue'] = [k for k, x in F.items() if x['class'] in ('MISSING', 'PART') and not [s for s in x['issue_state'].split() if s.split(':')[-1] in ('open', 'closed')]]
# 6. MISSING/PART cited in main
out['cited'] = {k: (x['cited_in_main'], x['cites'][:2]) for k, x in F.items() if x['class'] in ('MISSING', 'PART') and x['cited_in_main']}
# 7. merge-tree results
mt = collections.Counter()
for x in F.values():
    if x['class'] in ('MISSING', 'PART'): mt['clean' if x['conflicts'] == 0 else 'conflicts'] += 1
out['merge_tree'] = dict(mt)
# 8. agreement of independent signals with the final class
agree = collections.Counter()
S2 = json.load(open(W + 'signals2.json'))
for k, x in F.items():
    if x['class'] == 'MISSING':
        s = S2['origin/' + k]
        agree['MISSING total'] += 1
        if s['cd_cov'] is not None and s['cd_cov'] < 0.35: agree['MISSING: code/doc coverage < 0.35'] += 1
        if s['ids'] is not None and s['ids'] < 0.6: agree['MISSING: identifiers in main < 0.6'] += 1
        if x['subj'].split('/')[0] == '0': agree['MISSING: no + commit has a same-subject commit in main'] += 1
    if x['class'] == 'IN':
        s = S2['origin/' + k]
        agree['IN total'] += 1
        if s['cd_cov'] is None or s['cd_cov'] >= 0.85: agree['IN: code/doc coverage >= 0.85 (or no code/doc)'] += 1
        if s['ids'] is None or s['ids'] >= 0.85: agree['IN: identifiers in main >= 0.85 (or none)'] += 1
        if x['subj'].split('/')[0] == x['subj'].split('/')[1]: agree['IN: every + commit has a same-subject commit in main'] += 1
out['agree'] = dict(agree)
json.dump(out, open(W + 'extras.json', 'w'), indent=1)
for k, v in out.items(): print(k, '=', v if not isinstance(v, dict) or len(str(v)) < 700 else str(v)[:700])
