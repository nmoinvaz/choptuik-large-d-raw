import json, sys
rows = [json.loads(l) for l in open(sys.argv[1])]
real = sorted((r['re'], r['lnabs'], r['arg']) for r in rows if r['im'] == 0.0)
for x in real: print('%.4f %.5f %.5f' % x)
