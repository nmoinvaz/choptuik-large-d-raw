"""peak.py SCRIPT [args]: run SCRIPT as __main__; print the process's peak working set and peak private bytes when it
ends, and exit 9 once private bytes pass 24 GB (checked every 5 s from a thread)."""
import atexit
import ctypes
import ctypes.wintypes as wt
import os
import runpy
import sys
import threading
import time

LIMIT = 24 * 2**30


class PMC(ctypes.Structure):
    _fields_ = [("cb", wt.DWORD), ("faults", wt.DWORD)] + [(n, ctypes.c_size_t) for n in (
        "peak_ws", "ws", "a", "b", "c", "d", "private", "peak_private")]


k32, psapi = ctypes.WinDLL("kernel32"), ctypes.WinDLL("psapi")
k32.GetCurrentProcess.restype = wt.HANDLE
psapi.GetProcessMemoryInfo.argtypes = [wt.HANDLE, ctypes.POINTER(PMC), wt.DWORD]


def mem():
    m = PMC(cb=ctypes.sizeof(PMC))
    if not psapi.GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(m), m.cb):
        raise OSError("GetProcessMemoryInfo failed")
    return m


def report():
    m = mem()
    print(f"peak memory: working set {m.peak_ws / 2**30:.2f} GB, private {m.peak_private / 2**30:.2f} GB", flush=True)


def watch():
    while True:
        if mem().private > LIMIT:
            print("STOP: private memory over 24 GB", flush=True)
            os._exit(9)
        time.sleep(5)


threading.Thread(target=watch, daemon=True).start()
atexit.register(report)
sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
runpy.run_path(sys.argv[0], run_name="__main__")
