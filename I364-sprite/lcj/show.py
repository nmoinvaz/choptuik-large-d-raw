import json,glob,sys
for f in sorted(glob.glob(sys.argv[1] if len(sys.argv)>1 else '/home/sprite/out364n/lc/scan_*.jsonl')):
    for l in open(f):
        r=json.loads(l)
        print(f.split('/')[-1], 'closes',r.get('closes'), 'Z_B',r.get('Z_B'), 'd0',r.get('d0_bound'),'iters',r.get('iters'),'last_rel',r.get('last_rel'),'time',r.get('time'), {k:v for k,v in r.items() if k.startswith('fail')})
