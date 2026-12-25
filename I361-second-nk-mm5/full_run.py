"""full_run.py W CENTRE J,M,N TAG [Mw] : second_361_run.py's verify --dd --probe=8 at kappa 5,4,16 with a guard thread that
stops this process (exit 3) when the free memory memory_pressure prints stays under FREE_PCT (10) for FREE_S (120) seconds,
when the disk has under DISK_GB (6) free (swap grows on it), or when the footprint passes FOOT_GB (22, the slot's ceiling)"""
import ctypes, os, shutil, sys, threading, time
W, centre, blk, tag = sys.argv[1:5]; Mw = int(sys.argv[5]) if len(sys.argv) > 5 else 1000
sys.path.insert(0, W)
import second_361_run as run

OUT = os.path.dirname(os.path.abspath(__file__))
limit = lambda name, d: float(os.environ.get(name, d))
FOOT, FREE, WAIT, DISK = limit("FOOT_GB", 22), limit("FREE_PCT", 10), limit("FREE_S", 120), limit("DISK_GB", 6)
libproc, libc = ctypes.CDLL("/usr/lib/libproc.dylib"), ctypes.CDLL("/usr/lib/libSystem.dylib")


def sysctl(name, t):
    v = t(); n = ctypes.c_size_t(ctypes.sizeof(v)); assert libc.sysctlbyname(name, ctypes.byref(v), ctypes.byref(n), None, 0) == 0
    return v


def foot():
    buf = (ctypes.c_uint64 * 40)(); assert libproc.proc_pid_rusage(os.getpid(), 4, ctypes.byref(buf)) == 0
    return buf[9] / 1e9, buf[35] / 1e9                                # now, highest over the run


def guard():
    last, low = 0, None
    while True:
        now, high = foot(); free = sysctl(b"kern.memorystatus_level", ctypes.c_uint32).value
        swap = sysctl(b"vm.swapusage", ctypes.c_uint64 * 4)[2] / 2 ** 30
        disk = shutil.disk_usage(OUT).free / 1e9
        low = (low or time.time()) if free < FREE else None
        why = (f"free memory under {FREE}% for {WAIT} s" if low and time.time() - low >= WAIT else f"disk under {DISK} GB" if disk < DISK
               else f"footprint over {FOOT} GB" if max(now, high) > FOOT else None)
        if why or time.time() - last >= 60:
            print(f"{time.strftime('%H:%M:%S', time.gmtime())} UTC footprint {now:.2f} GB (highest {high:.2f}), free {free}%, swap used {swap:.2f} GB, "
                  f"disk {disk:.1f} GB, load {os.getloadavg()[0]:.1f}" + (f" -- STOPPING: {why}" if why else ""), flush=True)
            last = time.time()
        if why: os._exit(3)
        time.sleep(5)


print(f"start {time.strftime('%H:%M:%S', time.gmtime())} UTC, pid {os.getpid()}, limits: footprint {FOOT} GB, free {FREE}% for {WAIT} s, disk {DISK} GB, threads {os.environ.get('VECLIB_MAXIMUM_THREADS')}", flush=True)
threading.Thread(target=guard, daemon=True).start()
ok = run.verify(centre, tuple(map(int, blk.split(","))), (5.0, 4.0, 16.0), 130, Mw, None, 8, True, f"{OUT}/{tag}.json", f"{OUT}/keep_{tag}")
now, high = foot()
print(f"end {time.strftime('%H:%M:%S', time.gmtime())} UTC, ok {ok}, highest footprint {high:.2f} GB", flush=True)
raise SystemExit(0 if ok else 1)
