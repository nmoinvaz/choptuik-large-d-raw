import sys, json, os
sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import fluid_css_hunter as fh
outdir = '/home/sprite/outac78/ec/cont'
pts = [(0.7, 1.018243958528824392), (0.75, 1.023329039024239737)]
for ks in sys.argv[1:]:
    k = float(ks)
    (k1, y1), (k2, y2) = pts[-2], pts[-1]
    y0 = y2 + (y2 - y1) / (k2 - k1) * (k - k2)
    fh.run(outdir, 0, y0, 0.012, 0.0004, [ks], za_rel=0.09, digits=22, cn=18)
    f = os.path.join(outdir, 'k%s.json' % ks)
    if os.path.exists(f):
        pts.append((k, float(json.load(open(f))['ys_z'])))
    else:
        print('lost the branch at k=%s' % ks, flush=True); break
