"""Run the jobs of queue/jobs.jsonl for the box [1/198, 1/173] of e = 1/(D - 2) (D 175 to 200), each one thread at below-normal priority.
queue/procs.txt is the number allowed at once. A job is {"id", "args": [script, ...], "gb", "needs": ids that must have ended with exit 0}; a .sh script runs under bash.
Writes logs/<id>.log and logs/<id>.rc. queue/stop ends it.

Stop rule (t5's): the first sample (id b5-s<N>-<i>, not a control) that fails, whose Z is over 0.99, or that runs more than 7800 s (2 x 65 min) stops the run: every
running job of this runner is ended, logs/STOPPED says why, and nothing else starts. A sample's Z is the larger of its high powers, its high harmonics and its near
columns carried to the box by nk_box.py's join formula with the middle sample's ellipse bounds (without them: the near columns at the node)."""
import ctypes, json, os, re, subprocess, sys, time
from ctypes import wintypes as W

import numpy as np

OUT = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, "/"); Q = f"{OUT}/queue"; L = f"{OUT}/logs"
PY = r"C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe"
BASH = r"C:/Program Files/Git/bin/bash.exe"
ELL = (3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0, 14.0, 17.0, 20.0)
ZMAX, TMAX = 0.99, 7800
k32 = ctypes.WinDLL("kernel32"); k32.CreateJobObjectW.restype = W.HANDLE; k32.CreateJobObjectW.argtypes = [ctypes.c_void_p, W.LPCWSTR]
k32.AssignProcessToJobObject.argtypes = [W.HANDLE, W.HANDLE]; k32.TerminateJobObject.argtypes = [W.HANDLE, W.UINT]; k32.CloseHandle.argtypes = [W.HANDLE]


def say(*v):
    print(time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), *v, flush=True)


def ok(k):
    try: return open(f"{L}/{k}.rc").read().startswith("exit 0 ")
    except OSError: return False


def bad_sample():
    """the first finished sample whose Z is over ZMAX or not finite, as a sentence; else None"""
    c = json.load(open(f"{OUT}/box5/box.json")); N = c["N"]
    if not N: return None
    d = f"{OUT}/box5"; mid = f"{d}/s{N}_{(N - 1) // 2}.npz"
    B = np.load(mid)["B"] if ok(f"b5-s{N}-{(N - 1) // 2}") else None
    for i in range(N):
        if not ok(f"b5-s{N}-{i}"): continue
        v = np.load(f"{d}/s{N}_{i}.npz"); near = float(v["own"])
        if B is not None:
            near = min(((float(v["own"]) + float(v["tV"]) + eps) / cos + eps + float(v["tV"]) for r, b in zip(ELL, B) for n in range(1, N)
                        for eps, cos in [(2 * b[0] * r ** -float(n) / (r - 1), np.cos(np.pi * n / (2 * N)) - n * N * 2 ** -30)] if np.isfinite(eps) and cos > 0), default=np.inf)
        z = [near, float(v["high"]), float(v["wide"])]
        if not all(np.isfinite(z)) or max(z) > ZMAX:
            return f"sample {i}: near {near:.4f}{' on the box' if B is not None else ''}, high {z[1]:.4f}, wide {z[2]:.4f}: Z over {ZMAX}"
    return None


def main():
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", PYTHONUNBUFFERED="1", PYTHONDONTWRITEBYTECODE="1")
    running, taken = {}, set()
    say("runner5", os.getpid())

    def stop(why):
        say("STOPPED:", why)
        open(f"{L}/STOPPED", "w").write(why + "\n")
        for k, (p, f, t0, job, h) in running.items():
            k32.TerminateJobObject(h, 9); say("ended", k)

    while not os.path.exists(f"{Q}/stop"):
        jobs = []
        try:
            for line in open(f"{Q}/jobs.jsonl"):
                if line.strip(): jobs.append(json.loads(line))
        except (OSError, ValueError) as e:
            say("queue unreadable", e)
        for k, (p, f, t0, job, h) in list(running.items()):
            sample = re.fullmatch(r"b5-s\d+-\d+", k)
            if p.poll() is None:
                if sample and time.time() - t0 > TMAX:
                    stop(f"{k} has run more than {TMAX} s"); return
                continue
            f.close(); k32.CloseHandle(h); del running[k]
            open(f"{L}/{k}.rc", "w").write(f"exit {p.returncode} seconds {time.time() - t0:.0f}\n")
            say("done", k, "exit", p.returncode, f"{time.time() - t0:.0f} s")
            if sample:
                why = f"{k} exit {p.returncode}" if p.returncode else bad_sample()
                if why:
                    stop(why); return
        try: procs = min(8, int(open(f"{Q}/procs.txt").read().split()[0]))
        except (OSError, ValueError, IndexError): procs = 1
        for job in jobs:
            k = job["id"]
            if len(running) >= procs: break
            if k in taken or os.path.exists(f"{L}/{k}.rc") or not all(ok(n) for n in job.get("needs", [])): continue
            if sum(j["gb"] for *_, j, h in running.values()) + job["gb"] > 40: break
            f = open(f"{L}/{k}.log", "w")
            exe = BASH if job["args"][0].endswith(".sh") else PY
            p = subprocess.Popen([exe] + job["args"], cwd=f"{OUT}/code", env=env, stdout=f, stderr=subprocess.STDOUT, creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS)
            h = k32.CreateJobObjectW(None, None); k32.AssignProcessToJobObject(h, int(p._handle)); running[k] = (p, f, time.time(), job, h); taken.add(k); say("start", k, "pid", p.pid)
            time.sleep(3)
        time.sleep(5)
    say("runner5 ends")


if __name__ == "__main__": main()
