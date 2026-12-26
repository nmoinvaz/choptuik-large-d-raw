"""gate.py defects|run CACHE SCRIPT_ARGS...: run nk_box_second_wide.py in two jobs, to hold the machine's memory limit.

"defects" computes the interval's defect products, stores them in CACHE and stops.  "run" loads them from CACHE, so
that the process never holds the big integer products, and computes everything else.  Both take the lock gate.lock
for their heavy part (the products; the near columns), so that only one of my processes is in one at a time.
No bound changes: the products are exact integers and pickle keeps them."""
import contextlib, ctypes, msvcrt, os, pickle, sys, time
from ctypes import wintypes

SRC = "C:/Users/nathan/Source/choptuik-361d200/solver/inner_conv"
LOCK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gate.lock")
KEPT = ("dY", "dYscale", "N", "Np", "scale")

sys.path.insert(0, SRC)
import nk_box_second as nk
import nk_box_second_wide as w

mode, cache = sys.argv[1], sys.argv[2]
args = sys.argv[3:]
free = mode.endswith("-free")                   # small jobs (J = 60, under 3.5 GB) that two lanes can hold at once
mode = mode.removesuffix("-free")


def trim():
    """hand a waiting process's pages back, so that only the working one counts against the memory limit"""
    k32 = ctypes.WinDLL("kernel32"); k32.GetCurrentProcess.restype = wintypes.HANDLE
    k32.K32EmptyWorkingSet.argtypes = [wintypes.HANDLE]
    k32.K32EmptyWorkingSet(k32.GetCurrentProcess())


class lock:
    def __enter__(s):
        s.f = open(LOCK, "a+b")
        waited = False
        while True:
            try:
                s.f.seek(0)
                msvcrt.locking(s.f.fileno(), msvcrt.LK_NBLCK, 1)
                break
            except OSError:
                if not waited:
                    nk.say("waiting for the lock"); waited = True
                    trim()
                time.sleep(15)
        nk.say("lock taken")

    def __exit__(s, *a):
        s.f.seek(0)
        msvcrt.locking(s.f.fileno(), msvcrt.LK_UNLCK, 1)
        s.f.close()
        nk.say("lock released")


compute = nk.Interval.defects


def defects(s):
    key = (str(s.a), str(s.b), nk.KDEG, str(nk.RATIO), nk.PD, s.hash, s.mut if s.mut in ("drope", "e0centre") else None)   # only these change them
    if mode == "defects":
        with contextlib.nullcontext() if free else lock():
            compute(s)
            with open(cache + ".part", "wb") as f:
                pickle.dump((key, {k: getattr(s, k) for k in KEPT}), f, protocol=4)
            os.replace(cache + ".part", cache)
        nk.say(f"stored {cache}")
        raise SystemExit(0)
    with open(cache, "rb") as f:
        stored, values = pickle.load(f)
    assert stored == key, (stored, key)
    for k, v in values.items(): setattr(s, k, v)
    nk.say("defect products loaded from " + cache)


near = w.Wide.near


def gated_near(s):
    with contextlib.nullcontext() if free else lock():
        near(s)


nk.Interval.defects = defects
w.Wide.near = gated_near
sys.argv = ["nk_box_second_wide.py"] + args
raise SystemExit(w.main())
