"""low.py LOG SCRIPT ARGS...: run SCRIPT in this process at below-normal priority with one BLAS thread, its output
appended to LOG, with the wall time, the peak working set and the exit code on the last line."""
import ctypes, os, runpy, sys, time
from ctypes import wintypes

for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[k] = "1"
os.environ["PYTHONUTF8"] = "1"
k32 = ctypes.WinDLL("kernel32")
k32.GetCurrentProcess.restype = wintypes.HANDLE
k32.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
k32.SetPriorityClass(k32.GetCurrentProcess(), 0x4000)


class PMC(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + [(n, ctypes.c_size_t) for n in (
        "PeakWorkingSetSize", "WorkingSetSize", "a", "b", "c", "d", "PagefileUsage", "PeakPagefileUsage")]


def peak():
    k32.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]
    m = PMC(); m.cb = ctypes.sizeof(m)
    k32.K32GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(m), m.cb)
    return m.PeakWorkingSetSize / 2 ** 30, m.PeakPagefileUsage / 2 ** 30


log, script, args = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3:]
f = open(log, "a", buffering=1, encoding="utf-8")
sys.stdout = sys.stderr = f
print("cmd:", os.path.basename(script), " ".join(args))
print("start:", time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), "UTC pid", os.getpid())
sys.argv = [script] + args
sys.path[0] = os.path.dirname(script)
t0, code = time.time(), 0
try:
    runpy.run_path(script, run_name="__main__")
except SystemExit as ex:
    if isinstance(ex.code, int) or ex.code is None: code = ex.code or 0
    else: print(ex.code); code = 1
except BaseException:
    import traceback; traceback.print_exc(); code = 2
w, c = peak()
print("done: exit %d wall %.0f s peak_ws %.2f GB peak_commit %.2f GB %s UTC" % (code, time.time() - t0, w, c,
      time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())))
f.close()
sys.exit(code)
