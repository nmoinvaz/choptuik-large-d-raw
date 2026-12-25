"""wrap.py SCRIPT.py ARGS...: run a script, then print its wall time, CPU time and peak memory"""
import atexit, ctypes, os, runpy, sys, time
from ctypes import wintypes


class PMC(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD)] + [(n, ctypes.c_size_t) for n in ("peak_ws", "ws", "a", "b", "c", "d", "page", "peak_page")]


def report(t0):
    k = ctypes.WinDLL("kernel32"); p = ctypes.WinDLL("psapi"); k.GetCurrentProcess.restype = wintypes.HANDLE
    p.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]; m = PMC(); m.cb = ctypes.sizeof(m); p.GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(m), m.cb)
    print(f"[wrap] wall {time.time() - t0:.0f} s, cpu {time.process_time():.0f} s, peak working set {m.peak_ws / 2**30:.2f} GiB, peak commit {m.peak_page / 2**30:.2f} GiB", flush=True)


atexit.register(report, time.time())
sys.argv = sys.argv[1:]; sys.path[0:0] = [os.path.dirname(os.path.abspath(sys.argv[0])), os.getcwd()]
runpy.run_path(sys.argv[0], run_name="__main__")
