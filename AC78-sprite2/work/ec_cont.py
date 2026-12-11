import sys, json, os
sys.path.insert(0, '/home/sprite/wac78/solver/matter')
import fluid_css_hunter as fh
outdir = '/home/sprite/outac78/ec/cont'
y0 = 0.8611526185
for ks in sys.argv[1:]:
    fh.run(outdir, 0, y0, 0.10, 0.01, [ks], za_rel=0.09, digits=22, cn=18)
    f = os.path.join(outdir, 'k%s.json' % ks)
    if os.path.exists(f):
        y0 = float(json.load(open(f))['ys_z'])
    else:
        print('lost the branch at k=%s' % ks, flush=True); break
