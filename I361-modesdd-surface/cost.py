"""cost.py: time and memory of multidouble's dd_solve and dd_inv at n = 1000 and 2000, and of the dd matrix-vector product and the float64 LU that the
mixed-precision route uses at the sizes of the blocks (step 1 of the task). One thread, below-normal priority."""
import ctypes
import ctypes.wintypes as wt
import time

import numpy as np
import scipy.linalg as sl

import multidouble as md

k32 = ctypes.windll.kernel32
k32.GetCurrentProcess.restype = wt.HANDLE
k32.SetPriorityClass.argtypes = [wt.HANDLE, wt.DWORD]
k32.SetPriorityClass(k32.GetCurrentProcess(), 0x4000)


class PMC(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("faults", wt.DWORD)] + [(n, ctypes.c_size_t) for n in ("peak_ws", "ws", "qpp", "qp", "qpnp", "qnp", "pf", "peak_pf")]


def peak():
    p = PMC(); p.cb = ctypes.sizeof(p)
    f = ctypes.windll.psapi.GetProcessMemoryInfo; f.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD]; f(k32.GetCurrentProcess(), ctypes.byref(p), p.cb)
    return p.peak_ws / 2 ** 30


rng = np.random.default_rng(1)
print("block  J  M   N=(J+1)(M+1)  complex order 2N  real order of the complex system 4N")
for J, M in ((60, 31), (60, 45), (80, 45)):
    N = (J + 1) * (M + 1)
    print(f"  ({J},{M}) {N:6d} {2 * N:6d} {4 * N:6d}")
for n in (1000, 2000):
    a = rng.normal(size=(n, n)); b = rng.normal(size=n); z = np.zeros_like(a)
    t = time.time(); md.dd_solve(a, z, b, np.zeros(n), max_steps=0); t0 = time.time() - t
    t = time.time(); md.dd_solve(a, z, b, np.zeros(n)); t1 = time.time() - t
    print(f"n = {n}: dd_solve without refinement {t0:.1f} s, with {t1:.1f} s; peak so far {peak():.2f} GB", flush=True)
    if n == 1000:
        t = time.time(); md.dd_inv(a, max_steps=0); print(f"n = {n}: dd_inv without refinement {time.time() - t:.1f} s; peak so far {peak():.2f} GB", flush=True)
for N in (1952, 2806, 3726):
    a = rng.normal(size=(N, N)); x = rng.normal(size=N); z = np.zeros_like(a)
    t = time.time(); md.dd_matvec(a, z, x, np.zeros(N)); tv = time.time() - t
    c = a + 1j * rng.normal(size=(N, N))
    t = time.time(); d = c @ c; tm = time.time() - t
    t = time.time(); sl.lu_factor(d, overwrite_a=True, check_finite=False); tl = time.time() - t
    print(f"N = {N}: dd_matvec {tv:.3f} s; complex float64 matmul {tm:.1f} s; complex float64 LU {tl:.1f} s; peak so far {peak():.2f} GB", flush=True)
    del a, c, d, z
