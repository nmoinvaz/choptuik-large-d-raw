import sys, json, numpy as np
def load(path):
    z = np.load(path, allow_pickle=False); meta = json.loads(str(z['meta'])); M = meta['M']; K = len(meta['nodes']); zz = z['zh'] + z['zl']
    off = lambda b: 2*M + 4*M*b
    nodes = []
    for b in range(K):
        o = off(b); p, m, a, c = (zz[o+i*M:o+(i+1)*M] for i in range(4)); nodes.append((meta['nodes'][b], p, m, a, c))
    return dict(D=meta['D'], M=M, p1=zz[:M], c0=zz[M:2*M], mh=zz[off(K):off(K)+M], ah=zz[off(K)+M:off(K)+2*M], Delta=zz[-1], nodes=nodes, meta=meta)
if __name__ == '__main__':
    for path in sys.argv[1:]:
        s = load(path); eps = s['D'] - 3
        print('== %s D %.4f M %d Delta %.10f eps %.4f c0 [%.4f, %.4f] p1max %.3f' % (path.split('/')[-1], s['D'], s['M'], s['Delta'], eps, s['c0'].min(), s['c0'].max(), abs(s['p1']).max()))
        print('   x       minB    argminB(th)  B/eps   min(c-x)  at th')
        for (x, p, m, a, c) in s['nodes']:
            B = 1/a**2; i = B.argmin(); g = c - x; j = g.argmin()
            print('  %.6f %.5f %4d %8.4f %10.3e %4d' % (x, B.min(), i, B.min()/eps, g.min(), j))
        print('   ah: B_h range %.5f %.5f; g=(n-1)(ah^2-1) mean %.5f' % ((1/s['ah']**2).min(), (1/s['ah']**2).max(), np.mean((s['D']-3)*(s['ah']**2-1))))
