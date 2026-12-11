import sys, json, os
sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import fluid_css_hunter as fh
outdir = '/home/sprite/outac78/ec/down'
pts = [(0.4, 0.90197068064534108155), (1/3, 0.8611526185)]
for ks in sys.argv[1:]:
    k = float(ks)
    (k1, y1), (k2, y2) = pts[-2], pts[-1]
    y0 = y2 + (y2 - y1) / (k2 - k1) * (k - k2)
    zr = min(0.09, max(0.01, 0.01 + 0.08 * (k - 0.1) / 0.2333))
    fh.run(outdir, 0, y0, 0.04, 0.005, [ks], za_rel=zr, digits=22, cn=26)
    f = os.path.join(outdir, 'k%s.json' % ks)
    if os.path.exists(f):
        pts.append((k, float(json.load(open(f))['ys_z'])))
    else:
        print('lost the branch at k=%s' % ks, flush=True); break
