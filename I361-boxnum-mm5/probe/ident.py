import csv, glob, os, re, json
import numpy as np
rows = {}
for r in csv.DictReader(open('/Users/nathan/Source/choptuik-361num/solver/inner_conv/data/nk_box_nodes.csv')):
    rows.setdefault(int(r['box']), []).append(r)
print('csv rows per box', {k: len(v) for k, v in rows.items()})
home = os.path.expanduser('~/Source/out-361')
for d in sorted(glob.glob(home + '/nk/box*') + glob.glob(home + '/b4/box4')):
    if not os.path.isdir(d): continue
    fs = [f for f in glob.glob(d + '/s*_*.npz') if re.fullmatch(r's\d+_\d+\.npz', os.path.basename(f))]
    by = {}
    for f in fs:
        v = np.load(f)
        if 'box' not in v.files: continue
        by.setdefault((int(v['N']), tuple(v['box'].tolist())), []).append(v)
    for (N, box), vs in by.items():
        hit = {}
        for b, rr in rows.items():
            key = {(r['e'], r['near'], r['high'], r['wide']) for r in rr}
            hit[b] = sum((f"{float(v['e']):.10g}", f"{float(v['own']):.6f}", f"{float(v['high']):.6f}", f"{float(v['wide']):.6f}") in key for v in vs)
        print(os.path.relpath(d, home), 'N', N, 'have', len(vs), 'box', box, 'csv hits', {k: h for k, h in hit.items() if h})
