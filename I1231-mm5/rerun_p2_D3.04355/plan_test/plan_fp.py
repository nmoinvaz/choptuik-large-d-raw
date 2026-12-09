import sys, os, time
sys.path.insert(0, os.path.expanduser('~/Source/choptuik-1129-port/hp'))
import numpy as np, lowD_dd as W
ST = os.path.expanduser('~/Source/choptuik-1129-port/hp/data/lowD_states/')
for tag_D, ck in (('3.044375', 'lift1231_D3.044375_M512_ckpt.npz'), ('3.043750', 'lift1231_D3.043750_M512_ckpt.npz')):
    zh, zl, mp = W.load(ST + f'lift1231_p1_D{tag_D}_M512.npz')
    zc, zcl, mc = W.load(ST + ck)
    t = time.time()
    s = W.make_solver(float(tag_D), 512, nodes=mc['nodes'], kt=mc['kt'], kc=mc['kc'], ks=mc['ks'], threads=5)
    for k in (1, 2):
        segs = s.plan(zh, zl, 1e-30, 0.05)
        print(tag_D, 'plan', k, 'fp', W.start_fingerprint(zh, zl, segs), 'ckpt start fp', mc['start'], 'same plan as ckpt:', segs == mc['segs'], f'{time.time()-t:.0f}s', flush=True)
