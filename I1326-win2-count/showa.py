import json, sys, collections
c = collections.Counter(json.loads(l)['re'] for l in open(sys.argv[1]))
for re, n in sorted(c.items()):
    if n > 5: print(repr(re), n)
