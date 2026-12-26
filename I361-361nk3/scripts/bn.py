"""bn.py SCRIPT ARGS...: run SCRIPT at below-normal priority with one BLAS thread; print wall time, peak memory and exit code."""
import atexit, ctypes, os, runpy, sys, time
from ctypes import wintypes

for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"
os.environ["PYTHONUTF8"] = "1"
k32 = ctypes.WinDLL("kernel32"); k32.GetCurrentProcess.restype = wintypes.HANDLE
k32.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
assert k32.SetPriorityClass(k32.GetCurrentProcess(), 0x4000), "priority not set"


class PMC(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + [(n, ctypes.c_size_t) for n in (
        "PeakWorkingSetSize", "WorkingSetSize", "QuotaPeakPagedPoolUsage", "QuotaPagedPoolUsage", "QuotaPeakNonPagedPoolUsage",
        "QuotaNonPagedPoolUsage", "PagefileUsage", "PeakPagefileUsage")]


t0 = time.time(); stamp = lambda: time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())


def report():
    c = PMC(); c.cb = ctypes.sizeof(c); ps = ctypes.WinDLL("psapi")
    ps.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
    ps.GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(c), c.cb)
    print(f"# bn: end {stamp()} UTC, wall {time.time() - t0:.0f} s, peak working set {c.PeakWorkingSetSize / 1e9:.2f} GB, peak commit {c.PeakPagefileUsage / 1e9:.2f} GB", flush=True)


atexit.register(report)
script = os.path.abspath(sys.argv[1]); sys.argv = [script] + sys.argv[2:]; sys.path.insert(0, os.path.dirname(script))
print(f"# bn: start {stamp()} UTC, pid {os.getpid()}: {' '.join([os.path.basename(script)] + sys.argv[1:])}", flush=True)
try: runpy.run_path(script, run_name="__main__")
except SystemExit as e:
    print(f"# bn: exit {e.code}", flush=True); raise
