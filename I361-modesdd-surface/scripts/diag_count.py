"""diag_count.py: why the float64 winding determinant of solution 3 is noisy, and whether the left eigenvalues converge with more factorizations.
(1) at z on the line: |M^-1| and |log f(z) - conj log f(conj z)| for a few radial scalings tj; (2) refine the three float64 starts that did not converge, with up to 30 factorizations."""
import ctypes
import ctypes.wintypes as wt
import sys
import time

import numpy as np

k32 = ctypes.windll.kernel32; k32.GetCurrentProcess.restype = wt.HANDLE; k32.SetPriorityClass.argtypes = [wt.HANDLE, wt.DWORD]; k32.SetPriorityClass(k32.GetCurrentProcess(), 0x4000)
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361msdd/solver/inner_conv")
import mode_dd as D

C = D.Center("center/s3.json", "")
om = float(C.om)
for tj in [float(v) for v in sys.argv[1:]]:
    B = D.Block(C, 60, 31, tj, "")
    B64 = B.floats()
    for z in (-0.1 + 0j, -0.1 + 2.0j, -0.1 + om * 1j, 0.3 + 0.7j * om):
        a = D.log_f(B64, z); b = D.log_f(B64, z.conjugate())
        d = abs(np.angle(np.exp(1j * (a[0].imag + b[0].imag)))) + abs(a[0].real - b[0].real)
        print(f"tj {tj}: z {z.real:+.2f}{z.imag:+.3f}i  |M^-1| {a[1]:.1e}  conj discrepancy {d:.1e}", flush=True)
    if tj == -1:
        for z0 in (-0.640159 - 4.483549j, -0.815380 + 3.826395j, -0.971383 - 3.561662j):
            t = time.time(); z, h, k, info = D.refine(B, B64, z0, max_factor=30, max_it=120)
            print(f"  {z0} -> {info['re']:.12f}{info['im']:+.12f}i step {info['step']:.1e} residual {info['residual']:.1e} cond {info['cond']:.1e} {info['factorizations']} LU {time.time() - t:.0f} s converged {info['converged']}", flush=True)
