import json,sys,cmath
for f in sys.argv[1:]:
    print("==",f.split('_')[-1])
    L=[json.loads(l) for l in open(f)]
    for i,q in enumerate(L[-int(8):]):
        x=complex(*q['x']); print(q['stage'],f"arg {cmath.phase(x):+.5f}","dx",q.get('dx'),"sec",q.get('sec'),"ge",q.get('guess_err'),q.get('contour'),q.get('r1'),q.get('why','')[:70], 'seed' if 'seed' in q else '')
