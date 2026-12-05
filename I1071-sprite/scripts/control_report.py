import json, sys
sys.path.insert(0, '/home/sprite/out1071/scripts')
import classify
A = json.load(open('/home/sprite/out1071/work/ctl_analysis.json'))
for b, r in sorted(A.items()):
    print(f"== {b}: {r['n_plus']} commit(s) whose patch is not in main (git cherry '+'), merge base {r['mb'][:8]}, main is {r['mb_behind']} commits ahead of it")
    cls = {p: classify.file_class(v) for p, v in r['files'].items()}
    for c in r['commits']:
        print(f"   commit {c['hash'][:8]} {c['subject'][:90]}")
        for st, p, old in c['files']:
            k, cov = cls.get(p, ('?', None))
            v = r['files'].get(p, {})
            print(f"      {p:34s} -> {k:8s} coverage={'-' if cov is None else format(cov, '.2f')}  new 7-word shingles={v.get('n_sh', '-')}  "
                  f"in main (same file)={v.get('n_sh_same', '-')}")
