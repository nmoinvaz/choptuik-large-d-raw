import argparse, ctypes, gc, sys
from ctypes import wintypes
from fractions import Fraction
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361d200/solver/inner_conv")
import nk_box_second_wide as w
import nk_box_second as nk
import __main__
low = sys.modules.get("__main__")
k32 = ctypes.WinDLL("kernel32"); k32.GetCurrentProcess.restype = wintypes.HANDLE


class PMC(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + [(n, ctypes.c_size_t) for n in (
        "PeakWS", "WS", "a", "b", "c", "d", "Pagefile", "PeakPagefile")]


def mem(tag):
    m = PMC(); m.cb = ctypes.sizeof(m)
    k32.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]
    k32.K32GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(m), m.cb)
    nk.say("mem %-30s WS %.2f peak %.2f private %.2f GB" % (tag, m.WS / 2**30, m.PeakWS / 2**30, m.Pagefile / 2**30))


nk.ctx.prec = 200
nk.KDEG = 8
cfg = argparse.Namespace(centre=sys.argv[1], cut=5, J=78, M=51, nu1=91, L=151, Jw=190, mutate=None, rdisc="1/250", group=10)
mem("start")
s = w.Wide(4, cfg)
mem("centre loaded")
inner = nk.conv3
def conv3(a, b):
    r = inner(a, b); mem("after conv3 " + str(r[0].shape)); return r
nk.conv3 = conv3
s.defects()
gc.collect()
mem("after defects")
s.dY = tuple(x.astype(float) / float(s.dYscale) for x in s.dY); s.dYscale = 1
gc.collect(); mem("after dY to float")
nk.RATIO = Fraction(11, 10); nk.RHOP = nk.RHO * nk.RATIO; s.Np = nk.Norms(s.N.rows, float(nk.RATIO))
s.bounds()
mem("after bounds")
s.node_fields(0.5)
gc.collect()
mem("after eval_poly_P")
