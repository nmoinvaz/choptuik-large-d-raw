import sys, time, resource
import numpy as np
sys.path.insert(0, '/home/sprite/wthirdrev/solver/inner_conv')
import third_review_block as tb
n, m = 21115, 120
path = '/home/sprite/outthirdrev/synthA'
import os
os.makedirs(path, exist_ok=True)
t0 = time.time()
A = np.lib.format.open_memmap(path + '/A.npy', mode='w+', dtype=np.float64, shape=(n, n))
rng = np.random.default_rng(0)
for i in range(0, n, 2048):
    blk = rng.standard_normal((min(2048, n - i), n)) * np.exp(rng.uniform(-20, 20, (min(2048, n - i), n)))
    A[i:i + len(blk)] = blk
A.flush(); del A
print('made', time.time() - t0, flush=True)
Ah = np.load(path + '/A.npy', mmap_mode='r')
u = np.zeros((3, n, m)); u[0] = rng.standard_normal((n, m)); u[1] = u[0] * 1e-17
delta = np.zeros(m)
t0 = time.time(); Hi, Lo, Err = tb.product(Ah, None, u, delta, n, 1024)
print('product', time.time() - t0, 's; peak RSS GB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, flush=True)
