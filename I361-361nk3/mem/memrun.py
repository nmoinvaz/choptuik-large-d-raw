"""memrun.py DRIVER_DIR KEEP RECORD CENTRE --blk=.. --kappa=.. [--stop=TEXT] [verify options]: third_361_run.py inverse then verify in one
process, A and Al held in memory instead of on disk, with the peak commit and working set of every phase and the sha256 of A, Al."""
import ctypes, hashlib, os, sys, threading, time
from ctypes import wintypes

driver, keep, record, centre = sys.argv[1:5]; rest = sys.argv[5:]
stop = next((a[7:] for a in rest if a.startswith("--stop=")), None); rest = [a for a in rest if not a.startswith("--stop=")]
blk = next(a for a in rest if a.startswith("--blk=")); kap = next(a for a in rest if a.startswith("--kappa="))
extra = [a for a in rest if a not in (blk, kap)]
inner = r"C:/Users/nathan/Source/choptuik-361nk3/solver/inner_conv"
sys.path.insert(0, inner); sys.path.insert(0, driver)
import numpy as np
import nk_second as ns
import third_361_run as t


class PMC(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD)] + [(n, ctypes.c_size_t) for n in (
        "peak_ws", "ws", "a", "b", "c", "d", "commit", "peak_commit")]


k32 = ctypes.WinDLL("kernel32"); k32.GetCurrentProcess.restype = wintypes.HANDLE
psapi = ctypes.WinDLL("psapi"); psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]


def read():
    c = PMC(); c.cb = ctypes.sizeof(c); psapi.GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(c), c.cb); return c


most = [0, 0]


def sample():
    while True:
        c = read(); most[0] = max(most[0], c.commit); most[1] = max(most[1], c.ws); time.sleep(0.01)


threading.Thread(target=sample, daemon=True).start()


def mark(tag):
    c = read(); print(f"mem [{tag}] phase peak commit {max(most[0], c.commit) / 1e9:.3f} GB, working set {max(most[1], c.ws) / 1e9:.3f} GB", flush=True)
    most[0], most[1] = c.commit, c.ws


say = ns.BlockDD.say


def marked(s, msg):
    say(s, msg); mark(msg)
    if stop and msg.startswith(stop): print("stopped as asked", flush=True); raise SystemExit(0)


ns.BlockDD.say = marked
if hasattr(t, "solve_in_place"):
    in_place = t.solve_in_place

    def solving(M, B):
        mark("before the solve"); in_place(M, B); mark("solve (in place)")
    t.solve_in_place = solving
else:
    plain = np.linalg.solve

    def solving(a, b, *r, **k):
        if a.shape[0] < 1000: return plain(a, b, *r, **k)
        mark("before the solve"); x = plain(a, b, *r, **k); mark("solve (np.linalg.solve)"); return x
    np.linalg.solve = solving
store, save, load, exists = {}, np.save, np.load, os.path.exists
held = lambda f: os.path.basename(str(f)) in ("A.npy", "Al.npy")
np.save = lambda f, a, *r, **k: store.__setitem__(os.path.basename(str(f)), a) if held(f) else save(f, a, *r, **k)
np.load = lambda f, *r, **k: store[os.path.basename(str(f))] if held(f) else load(f, *r, **k)
os.path.exists = lambda f: os.path.basename(str(f)) in store if held(f) else exists(f)

sys.argv = ["third_361_run.py", "inverse", centre, blk, kap, f"--keep={keep}"]
rc = t.main(); mark("end of inverse"); print(f"inverse rc {rc}", flush=True)
for name in ("A.npy", "Al.npy"):
    print(f"sha256 {name} {hashlib.sha256(memoryview(store[name])).hexdigest()}", flush=True)
sys.argv = ["third_361_run.py", "verify", centre, blk, kap, f"--keep={keep}", f"--out={record}"] + extra
rc = t.main(); mark("end of verify"); print(f"verify rc {rc}", flush=True)
