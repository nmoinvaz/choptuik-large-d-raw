"""join_run.py BLOCK_PID : after the block run BLOCK_PID exits, (a) nk_point's centre step to |mu| 131 at 160 bits, (b) its
closing there, (d) the join with its mutations, (c) its --mutate=shift control.  A step is killed (and the run stops) when its
footprint passes FOOT_GB (10), the free memory stays under 10% for 120 s, or the disk has under 6 GB free"""
import ctypes, hashlib, os, shutil, subprocess, sys, time

OUT = os.path.dirname(os.path.abspath(__file__)); os.chdir(OUT)
RUN = "/Users/nathan/Source/choptuik-361nk2/solver/inner_conv/second_361_run.py"
OLD, NEW = "in/I361-second-dh370/s2/centre_36_big.json", "centre_36_m131.json"
FOOT = float(os.environ.get("FOOT_GB", 10))
libproc, libc = ctypes.CDLL("/usr/lib/libproc.dylib"), ctypes.CDLL("/usr/lib/libSystem.dylib")
now = lambda: time.strftime("%H:%M:%S", time.gmtime()) + " UTC"
say = lambda *v: print(now(), *v, flush=True)
sha = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()


def free_percent():
    v = ctypes.c_uint32(); n = ctypes.c_size_t(4); assert libc.sysctlbyname(b"kern.memorystatus_level", ctypes.byref(v), ctypes.byref(n), None, 0) == 0
    return v.value


def step(name, args, expect):
    cmd = ["nice", "-n", "10", sys.executable, RUN] + args
    say(f"step {name}: {' '.join(args)}")
    t0 = time.time(); high, low = 0.0, None
    with open(f"join_{name}.log", "w") as log:
        p = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT)
        while True:
            try: code = p.wait(timeout=5); break
            except subprocess.TimeoutExpired: pass
            buf = (ctypes.c_uint64 * 40)()
            if libproc.proc_pid_rusage(p.pid, 4, ctypes.byref(buf)) == 0: high = max(high, buf[9] / 1e9, buf[35] / 1e9)
            low = (low or time.time()) if free_percent() < 10 else None
            why = (f"footprint over {FOOT} GB" if high > FOOT else "free memory under 10% for 120 s" if low and time.time() - low >= 120
                   else "disk under 6 GB" if shutil.disk_usage(OUT).free < 6e9 else None)
            if why:
                p.kill(); p.wait(); say(f"step {name} STOPPED: {why} (highest {high:.2f} GB)"); raise SystemExit(3)
    say(f"step {name} exit {code} (expected {expect}), {time.time() - t0:.0f} s, highest footprint {high:.2f} GB")
    return code == expect


pid = sys.argv[1]
say(f"waiting for the block run, pid {pid}")
subprocess.run(["wait-arriba", "pid", pid, "--timeout", "6h"], check=True)
say("block run has exited")
point = ["point", "160"]
rest = ["inf", "90", "41", "--Jc=130", "--Mc=131", "--rho=1/36", "--M2=161", "--dN=120", "--dL=130"]
if not step("a_centre", point + [OLD] + rest + ["--centre=1", f"--save={NEW}", "--goal=1e-33"], 0): raise SystemExit(1)
say(f"sha256 {sha(NEW)}  {NEW}"); say(f"sha256 {sha(OLD)}  {OLD}")
if not step("b_closing", point + [NEW] + rest, 0): raise SystemExit(1)
if os.path.exists("full.json"):
    for m in (None, "shift", "radius", "delta"):
        step(f"d_join{'_' + m if m else ''}", ["join", "centre48_full2.json", "full.json", NEW, "join_b_closing.log"] + ([f"--mutate={m}"] if m else []), 1 if m else 0)
else:
    say("no full.json: the join is left out")
step("c_control", point + [NEW] + rest + ["--mutate=shift"], 1)
say("done")
