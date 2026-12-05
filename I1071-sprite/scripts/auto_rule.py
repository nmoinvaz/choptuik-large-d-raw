#!/usr/bin/env python3
"""The written IN rule: which branches need no hand review.  Output: work/auto_in.json (branch -> reason or null)."""
import json
W = '/home/sprite/out1071/work/'
A = json.load(open(W + 'analysis2_all.json')); C = json.load(open(W + 'classes.json'))
S2 = json.load(open(W + 'signals2.json')); SM = json.load(open(W + 'subjmatch.json'))
auto = {}
for b in A:
    s = S2[b]; sm = SM[b]; why = None
    if C[b]['suggest'] == 'IN': why = 'suggest-IN (every touched file IN or same blob)'
    elif sm['n_match'] == sm['n']: why = 'every + commit has a same-subject commit in main'
    elif s['cd_cov'] is not None and s['cd_cov'] >= 0.85 and (s['ids'] is None or s['ids'] >= 0.85): why = 'code/doc coverage>=0.85 and ids>=0.85'
    auto[b] = why
json.dump(auto, open(W + 'auto_in.json', 'w'), indent=1)
print(sum(1 for v in auto.values() if v), 'by rule;', sum(1 for v in auto.values() if not v), 'by hand')
