import json,sys,glob,os
for f in sorted(glob.glob(os.path.expanduser('~/out360cutsecrev/faults/*/result.json'))):
    r=json.load(open(f))
    print(f"{r['name']:12s} prog {r['program_exit']} closes {r['closes']} pfail {r['probe_fail']:2d} tbl {r['table_exit']} cmp {r['compare_exit']} own y0/orig/cols {[r.get('own_%s_exit'%k) for k in ('y0','original','columns')]} Z {r['Z']} Y0 {r['Y0']} rmax {r['r_max']} rorig {r['r_orig']}")
