"""peak.py SCRIPT [args]: run SCRIPT as __main__ (B_tail/peak.py, with the pauses logged). Print the process's peak memory
when it ends and exit 9 once private bytes pass 24 GB. Another program on the machine suspends busy processes at times:
a gap of over 30 s between two 5 s checks with almost no CPU time in it is printed as a pause, to be left out of the
run's times. (A gap with CPU time in it is the kernel holding the interpreter, not a pause.)"""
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
paused = [0.0]


def mem():
    m = PMC(cb=ctypes.sizeof(PMC))
    if not psapi.GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(m), m.cb):
        raise OSError("GetProcessMemoryInfo failed")
    return m


def report():
    m = mem()
    print(f"peak memory: working set {m.peak_ws / 2**30:.2f} GB, private {m.peak_private / 2**30:.2f} GB; "
          f"paused {paused[0]:.0f} s in all", flush=True)


def watch():
    wall, cpu = time.time(), time.process_time()
    while True:
        if mem().private > LIMIT:
            print("STOP: private memory over 24 GB", flush=True)
            os._exit(9)
        time.sleep(5)
        now, used = time.time(), time.process_time()
        gap = now - wall
        if gap > 30 and used - cpu < 0.2 * gap:
            paused[0] += gap - 5
            print(f"paused about {gap - 5:.0f} s until {time.strftime('%H:%M:%S', time.gmtime(now))} UTC "
                  f"({used - cpu:.1f} s of CPU in the gap)", flush=True)
        wall, cpu = now, used


threading.Thread(target=watch, daemon=True).start()
atexit.register(report)
sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
runpy.run_path(sys.argv[0], run_name="__main__")
