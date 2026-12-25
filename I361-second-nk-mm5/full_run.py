"""full_run.py W CENTRE J,M,N TAG [Mw] : second_361_run.py's verify --dd --probe=8 at kappa 5,4,16 with a guard thread that
stops this process (exit 3) when the footprint passes FOOT_GB (22), free memory falls under FREE_GB (3) or swap passes
SWAP_GB (9.8); free memory is kern.memorystatus_level of 48 GB, the number memory_pressure prints"""
import ctypes, os, sys, threading, time
W, centre, blk, tag = sys.argv[1:5]; Mw = int(sys.argv[5]) if len(sys.argv) > 5 else 1000
sys.path.insert(0, W)
import second_361_run as run

OUT = os.path.dirname(os.path.abspath(__file__))
limit = lambda name, d: float(os.environ.get(name, d))
FOOT, FREE, SWAP = limit("FOOT_GB", 22), limit("FREE_GB", 3), limit("SWAP_GB", 9.8)
libproc, libc = ctypes.CDLL("/usr/lib/libproc.dylib"), ctypes.CDLL("/usr/lib/libSystem.dylib")


def sysctl(name, t):
    v = t(); n = ctypes.c_size_t(ctypes.sizeof(v)); assert libc.sysctlbyname(name, ctypes.byref(v), ctypes.byref(n), None, 0) == 0
    return v


def foot():
    buf = (ctypes.c_uint64 * 40)(); assert libproc.proc_pid_rusage(os.getpid(), 4, ctypes.byref(buf)) == 0
    return buf[9] / 1e9, buf[35] / 1e9                                # now, highest over the run


def guard():
    last = 0
    while True:
        now, high = foot(); free = 0.48 * sysctl(b"kern.memorystatus_level", ctypes.c_uint32).value
        swap = sysctl(b"vm.swapusage", ctypes.c_uint64 * 4)[2] / 2 ** 30
        line = f"{time.strftime('%H:%M:%S', time.gmtime())} UTC footprint {now:.2f} GB (highest {high:.2f}), free {free:.1f} GB, swap used {swap:.2f} GB"
        bad = max(now, high) > FOOT or free < FREE or swap > SWAP
        if bad or time.time() - last >= 60: print(line + (" -- STOPPING" if bad else ""), flush=True); last = time.time()
        if bad: os._exit(3)
        time.sleep(5)


print(f"start {time.strftime('%H:%M:%S', time.gmtime())} UTC, pid {os.getpid()}, limits: footprint {FOOT}, free {FREE}, swap {SWAP} GB", flush=True)
threading.Thread(target=guard, daemon=True).start()
ok = run.verify(centre, tuple(map(int, blk.split(","))), (5.0, 4.0, 16.0), 130, Mw, None, 8, True, f"{OUT}/{tag}.json", f"{OUT}/keep_{tag}")
now, high = foot()
print(f"end {time.strftime('%H:%M:%S', time.gmtime())} UTC, ok {ok}, highest footprint {high:.2f} GB", flush=True)
raise SystemExit(0 if ok else 1)
