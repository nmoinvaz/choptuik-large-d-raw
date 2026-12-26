"""cpu_time.py CMD...: run it, then print its wall seconds, CPU seconds and peak working set (Windows)"""
import ctypes
import subprocess
import sys
import time
from ctypes import wintypes


class MEM(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD)] + [(n, ctypes.c_size_t) for n in ("peak", "ws", "a", "b", "c", "d", "page", "peakpage")]


def below_normal():
    """this process and its children at below-normal priority"""
    k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = wintypes.HANDLE; k.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]
    k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)


def measure(cmd):
    below_normal()
    t = time.time(); p = subprocess.Popen(cmd, stdout=subprocess.DEVNULL); p.wait(); wall = time.time() - t
    f = [wintypes.FILETIME() for _ in range(4)]; h = wintypes.HANDLE(int(p._handle))
    ctypes.windll.kernel32.GetProcessTimes(h, *map(ctypes.byref, f))
    cpu = sum((x.dwHighDateTime * 2**32 + x.dwLowDateTime) for x in f[2:]) / 1e7
    m = MEM(); ctypes.windll.psapi.GetProcessMemoryInfo(h, ctypes.byref(m), ctypes.sizeof(m))
    return p.returncode, wall, cpu, m.peak / 2**30


if __name__ == "__main__":
    print("exit {} wall {:.1f} s cpu {:.1f} s peak {:.2f} GB".format(*measure(sys.argv[1:])))
