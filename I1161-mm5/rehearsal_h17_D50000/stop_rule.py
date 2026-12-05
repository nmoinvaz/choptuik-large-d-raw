#!/usr/bin/env python3
"""Stop rule of the D 50000 h17 rehearsal (README.md), run beside the job: kills the job's process tree when

  1. a re-converge NK step cuts |F| by less than 10x (the "newton" event's cut), or
  2. the job has written no event for longer than twice its predicted step time (LIMITS below).

    python3 stop_rule.py JOBDIR PID            watch until PID ends; on a violation write JOBDIR/STOPPED and kill PID's tree
    python3 stop_rule.py --selftest            synthetic logs: each rule fires on its planted fault and not on a healthy log

Events come from JOBDIR/reconverge_nk.jsonl and JOBDIR/stage/nk.jsonl (utc stamps are UTC, written when an event ends).
Predicted times (s) are rehearsal 1's on this machine at 10 threads (re-converge steps 3530.5 and 3846.1; stage 15 outer 0's
target solve 5261.4) and, for stage 17, the old tail's divided by f = 1.874 (target solve 24774.2 s: 13220 s; the step that
follows, 57243.7 - 24774.2 s: 17327 s): limits are twice those."""
import datetime as dt
import json
import os
import signal
import subprocess
import sys
import tempfile
import time

# phase of the last event -> longest quiet time (s)
LIMITS = {"reconverge": 7700.0,  # 2 x 3846.1, the slower of rehearsal 1's two NK steps
          "gap": 600.0,  # re-converge end to the stage's first event: the gate's solve took 263 s
          "stage_first": 10523.0,  # 2 x 5261.4, rehearsal 1's stage 15 outer 0 target solve
          "stage17_first": 26440.0,  # 2 x 13220, the old tail's 24774.2 s over f
          "later": 34700.0}  # 2 x 17350, the old tail's stage-17 step (57244 - 24774 s) over f


def utc(s):
    return dt.datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc).timestamp()


def events(path):
    if not os.path.exists(path):
        return []
    out = []
    for line in open(path):
        try:
            out.append(json.loads(line))
        except ValueError:
            pass  # a line being written
    return out


def check(d, now):
    rc, st = events(os.path.join(d, "reconverge_nk.jsonl")), events(os.path.join(d, "stage", "nk.jsonl"))
    for e in rc:
        if e.get("event") == "newton" and e.get("cut") is not None and float(e["cut"]) < 10:
            return f"re-converge step {e.get('it')} cut |F| by {float(e['cut']):.3g} (< 10)"
    stamped = [e for e in rc + st if "utc" in e]
    if not stamped:
        return None
    last = max(utc(e["utc"]) for e in stamped)
    if st:
        saved15 = [e for e in st if e.get("event") == "pc_saved"]
        phase = "stage17_first" if len(saved15) == 1 and st[-1].get("event") == "pc_saved" else \
            "stage_first" if len(st) == 1 else "later"
    else:
        phase = "gap" if any(e.get("event") == "pc_saved" for e in rc) else "reconverge"
    if now - last > LIMITS[phase]:
        return f"no event for {now - last:.0f} s in phase {phase} (limit {LIMITS[phase]:.0f} s)"
    return None


def tree(pid):
    kids = subprocess.run(["pgrep", "-P", str(pid)], capture_output=True, text=True).stdout.split()
    out = [pid]
    for k in kids:
        out += tree(int(k))
    return out


def kill(pid):
    for sig in (signal.SIGTERM, signal.SIGKILL):
        for p in tree(pid):
            try:
                os.kill(p, sig)
            except ProcessLookupError:
                pass
        time.sleep(2)


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


def selftest():
    now = utc("2026-12-05 20:00:00")
    ts = lambda s: dt.datetime.fromtimestamp(now - s, dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    cases, keep = [], []

    def make(rc, st):
        keep.append(tempfile.TemporaryDirectory(prefix="stoprule_"))  # removed when the process ends
        d = keep[-1].name
        os.makedirs(os.path.join(d, "stage"))
        for name, evs in (("reconverge_nk.jsonl", rc), (os.path.join("stage", "nk.jsonl"), st)):
            with open(os.path.join(d, name), "w") as f:
                for e in evs:
                    f.write(json.dumps(e) + "\n")
        return d

    pcl = lambda s: {"event": "pc_loaded", "utc": ts(s)}
    sol = lambda s: {"event": "solve", "utc": ts(s)}
    saved = lambda s: {"event": "pc_saved", "utc": ts(s)}
    newton = lambda cut: {"event": "newton", "it": 0, "cut": cut}
    cases.append(("healthy re-converge", make([pcl(3000), sol(100), newton(1e17)], []), False))
    cases.append(("planted: cut 5", make([pcl(3000), sol(100), newton(5.0)], []), True))
    cases.append(("planted: re-converge step quiet 8000 s", make([pcl(8000)], []), True))
    cases.append(("healthy: gap 300 s", make([pcl(9000), sol(5000), saved(300)], []), False))
    cases.append(("planted: gap 700 s", make([pcl(9000), sol(5000), saved(700)], []), True))
    cases.append(("healthy: stage 15 first solve 9000 s", make([saved(20000)], [pcl(9000)]), False))
    cases.append(("planted: stage 15 first solve 11000 s", make([saved(20000)], [pcl(11000)]), True))
    cases.append(("healthy: stage 17 first solve 25000 s", make([saved(90000)], [pcl(40000), sol(30000), saved(25000)]), False))
    cases.append(("planted: stage 17 first solve 27000 s", make([saved(90000)], [pcl(40000), sol(30000), saved(27000)]), True))
    cases.append(("healthy: later 30000 s", make([saved(90000)], [pcl(90000), sol(60000), saved(55000), sol(30000)]), False))
    cases.append(("planted: later 36000 s", make([saved(90000)], [pcl(90000), sol(60000), saved(55000), sol(36000)]), True))
    bad = 0
    for name, d, want in cases:
        got = check(d, now)
        ok = (got is not None) == want
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {got or 'no stop'}")
    p = subprocess.Popen(["sleep", "600"])
    kill(p.pid)
    p.wait()
    ok = p.returncode is not None and p.returncode != 0
    bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} kill ends a running process (rc {p.returncode})")
    print(f"selftest: {len(cases) + 1 - bad} of {len(cases) + 1} ok")
    return 1 if bad else 0


def main():
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(selftest())
    d, pid = sys.argv[1], int(sys.argv[2])
    while alive(pid):
        why = check(d, time.time())
        if why:
            with open(os.path.join(d, "STOPPED"), "w") as f:
                f.write(f"{dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M:%S} UTC: {why}\n")
            print("STOP:", why, flush=True)
            kill(pid)
            sys.exit(2)
        time.sleep(60)
    print("job ended; no stop", flush=True)


main()
