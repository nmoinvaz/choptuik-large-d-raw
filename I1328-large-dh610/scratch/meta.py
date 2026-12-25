import sys,json,numpy as np
for f in sys.argv[1:]:
    d=np.load(f,allow_pickle=True); m=json.loads(str(d['meta']))
    print(f.split('/')[-1],[(k,d[k].shape) for k in d.files],{k:(v if len(str(v))<160 else str(v)[:160]) for k,v in m.items()})
