import sys, time, numpy as np
sys.path.insert(0, '/home/sprite/out1193/scripts')
import e1lib as L
from march import Marcher
path = sys.argv[1]; segs = [int(a) for a in sys.argv[2:]] or None
S = L.load(path); mr = Marcher(S['D'], S['M'], S['Delta']); N = S['nodes']
print(path.split('/')[-1], 'D', S['D'], 'M', S['M'])
for b in (segs if segs else range(len(N) - 1)):
    t = time.time()
    xs, Y, nf = mr.march(N[b], N[b+1]['x'])
    p, m, a, c = mr.fields(Y[:, -1:]); p, m, a, c = p[:, 0], m[:, 0], a[:, 0], c[:, 0]
    e = {k: np.max(np.abs(v - N[b+1][k])) / np.max(np.abs(N[b+1][k] if k != 'a' else N[b+1][k] - 1)) for k, v in dict(p=p, m=m, a=a, c=c).items()}
    print('  %.6f -> %.6f: rel diff p %.1e m %.1e a(rel to a-1) %.1e c %.1e  nfev %d  %.1fs' % (N[b]['x'], N[b+1]['x'], e['p'], e['m'], e['a'], e['c'], nf, time.time() - t))
