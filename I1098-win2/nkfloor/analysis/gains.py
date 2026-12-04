# the gain from |F| to Delta in the D 100000 tail's outer 0 (nk.jsonl): the Newton step's dDelta per |F| at each inner step, and the |F| that
# keeps a step's dDelta below --ddelta 1e-25. usage: python gains.py nk.jsonl
import json, sys
BAR = 1e-25
for l in open(sys.argv[1], encoding='utf-8'):
    r = json.loads(l.replace('NaN', 'null'))
    if r.get('event') != 'newton':
        continue
    g = abs(r['dDelta']) / r['F']
    print(f"inner it {r['it']}: |F| {r['F']:.4e} -> {r['F_new']:.4e}, |dz| {r['dz']:.3e}, step dDelta {r['dDelta']:+.4e}, accepted {r['accepted']}: "
          f"dDelta/|F| {g:.3e}, |dz|/|F| {r['dz']/r['F']:.3e}; |F| for a pending dDelta of {BAR:g}: {BAR/g:.2e}")
