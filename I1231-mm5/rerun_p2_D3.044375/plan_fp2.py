import sys, os, time
sys.path.insert(0, os.path.expanduser('~/Source/choptuik-1129-port/hp'))
sys.path.insert(0, os.path.expanduser('~/Source/site_i1129_port'))
import numpy as np, hpkernel, lowD_dd as W
print('kernel', hpkernel.__file__, flush=True)
ST = os.path.expanduser('~/Source/choptuik-1129-port/hp/data/lowD_states/')
L = '/Users/nathan/Source/choptuik-large-d-raw/I1231-mm5/'
for D, ck in (('3.043550', L + 'rerun_p2_D3.04355/cutrun_ckpt_after_call3.npz'), ('3.044375', L + 'rerun_p2_D3.044375/cutrun_ckpt_after_call3.npz'), ('3.043750', ST + 'lift1231_D3.043750_M512_ckpt.npz')):
    zh, zl, mp = W.load(ST + f'lift1231_p1_D{D}_M512.npz')
    zc, zcl, mc = W.load(ck)
    t = time.time()
    s = W.make_solver(float(D), 512, nodes=mc['nodes'], kt=mc['kt'], kc=mc['kc'], ks=mc['ks'], threads=5)
    segs = s.plan(zh, zl, 1e-30, 0.05)
    print(D, 'fp', W.start_fingerprint(zh, zl, segs), 'ckpt start fp', mc['start'], 'same plan as ckpt:', segs == mc['segs'], f'{time.time()-t:.0f}s', flush=True)
