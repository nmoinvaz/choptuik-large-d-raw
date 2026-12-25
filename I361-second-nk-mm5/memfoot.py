"""memfoot.py W CENTRE J,M,N n: memfull.py with the process's physical footprint (macOS) now and at its highest inside each
stage of the double-double block, in GB and in n^2 doubles above the footprint before the block"""
import ctypes, os, sys
sys.path.insert(0, sys.argv[1])
import numpy as np
import nk_second as ns

lib = ctypes.CDLL("/usr/lib/libproc.dylib")


def foot():
    buf = (ctypes.c_uint64 * 40)()
    assert lib.proc_pid_rusage(os.getpid(), 4, ctypes.byref(buf)) == 0
    return buf[2 + 7] / 1e9, buf[2 + 33] / 1e9                # current, highest since the last reset


n, base = int(sys.argv[4]), [None]


def stage(name, f):
    def run(*a, **k):
        lib.proc_reset_footprint_interval(os.getpid()); before = foot()[0]
        if base[0] is None: base[0] = before
        out = f(*a, **k); now, high = foot()
        u = lambda x: (x - base[0]) * 1e9 / 8 / n ** 2
        print(f"stage {name}: before {before:.2f}, highest {high:.2f}, after {now:.2f} GB; {u(before):.2f} / {u(high):.2f} / {u(now):.2f} n^2", flush=True)
        return out
    run.__wrapped__ = f
    return run


ns.DD_BLOCK, ns.ROWS = round(ns.DD_BLOCK * n / 16465), round(ns.ROWS * n / 16465)
for name in ("assemble", "residual_all", "final", "check"):
    setattr(ns.BlockDD, name, stage(name, getattr(ns.BlockDD, name)))
np.linalg.inv, np.linalg.solve = stage("inv", np.linalg.inv), stage("solve", np.linalg.solve)
last, best = [None], {}
inner = ns.BlockDD.assemble.__wrapped__; code = inner.__code__


def local(frame, event, arg):
    now, high = foot()
    if last[0] is not None:
        h, c = best.get(last[0], (0, 0)); best[last[0]] = (max(h, high), max(c, now))
    last[0] = frame.f_lineno if event == "line" else None
    lib.proc_reset_footprint_interval(os.getpid())
    return local


if os.environ.get("LINES"):
    import linecache

    def lines(*a, **k):
        sys.settrace(lambda fr, ev, ar: local if fr.f_code is code else None)
        out = inner(*a, **k); sys.settrace(None)
        for ln, (h, c) in sorted(best.items()):
            print(f"line {ln}: highest {h:.2f}, after {c:.2f} GB: {linecache.getline(ns.__file__, ln).strip()[:80]}")
        raise SystemExit(0)

    ns.BlockDD.assemble = lines
sys.argv = ["nk_second.py", "block", "--centre", sys.argv[2], f"--blk={sys.argv[3]}"]
raise SystemExit(ns.main())
