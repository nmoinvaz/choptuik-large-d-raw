#!/usr/bin/env python3
"""#1153 h22: end the D 3.0145f pilot after call 5 (t5's hc m361, 15 Dec 2026)

    python3 term_after_call.py PILOT.jsonl PILOT.log PILOT_ckpt.npz PID [--it 5] [--gate 4.6e-9] [--dry]
    python3 term_after_call.py --selftest [--mutate nogate|nockpt]

Waits for state IT in the jsonl. If the pilot then ends itself (tol, floor, a stop rule) it does nothing. If the log shows
"Newton call IT+1" (the pilot goes on), it checks that the checkpoint holds state IT and that |dDelta| of call IT is at most
--gate, and then sends SIGTERM to PID, so that the next call does not start only for the unit's timeout to kill it. A larger
|dDelta| or a checkpoint that is not state IT stops nothing: report, a restart is needed. --dry decides and logs without the kill.
"""
import json
import os
import signal
import sys
import time
from datetime import datetime, timezone
from decimal import Decimal

H = "/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/nh/h22"
HP = os.path.expanduser("~/Source/choptuik-1153-nh/hp")
GATE = Decimal("4.6e-9")


def log(msg):
    with open(f"{H}/run.out", "a") as f:
        f.write(f"{datetime.now(timezone.utc):%F %T} UTC term watcher: {msg}\n")


def alive(pid):
    try:
        return b"pilot_3841a12a" in open(f"/proc/{pid}/cmdline", "rb").read()
    except OSError:
        return False


def decide(d_delta, ckpt_ok, gate=GATE, mutate=""):
    """'term' or the reason for no kill"""
    if not ckpt_ok and mutate != "nockpt":
        return "checkpoint is not the state"
    if abs(d_delta) > gate and mutate != "nogate":
        return f"|dDelta| {abs(d_delta):.3e} above the gate {gate:.3e}"
    return "term"


def records(path):
    out = []
    for line in open(path).read().splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            break
    return out


def ckpt_state(path, it, F):
    sys.path.insert(0, HP)
    from hpkernel.driver import load
    m = load(path)[2]
    return m.get("it") == it and len(m.get("Fs", [])) == it + 1 and m["Fs"][-1] == F


def selftest(mutate):
    cases = [("dDelta 6.8e-12, checkpoint ok", Decimal("6.8e-12"), True, "term"),
             ("dDelta 4.6e-9, at the gate", Decimal("4.6e-9"), True, "term"),
             ("dDelta -1e-8, above the gate", Decimal("-1e-8"), True, None),
             ("dDelta 6.8e-12, checkpoint is state 4", Decimal("6.8e-12"), False, None)]
    bad = 0
    for name, dd, ck, want in cases:
        got = decide(dd, ck, mutate=mutate)
        ok = (got == "term") == (want == "term")
        print(("ok    " if ok else "WRONG ") + f"{name}: {got}")
        bad += not ok
    return 1 if bad else 0


def main():
    a = sys.argv[1:]
    mutate = a[a.index("--mutate") + 1] if "--mutate" in a else ""
    if "--selftest" in a:
        return selftest(mutate)
    jl, lg, ck, pid = a[0], a[1], a[2], int(a[3])
    it = int(a[a.index("--it") + 1]) if "--it" in a else 5
    gate = Decimal(a[a.index("--gate") + 1]) if "--gate" in a else GATE
    dry = "--dry" in a
    log(f"watches {os.path.basename(jl)} for state {it}, then pilot pid {pid}: ends it by SIGTERM if call {it + 1} starts and "
        f"|dDelta| <= {gate:g}{' (dry)' if dry else ''}")
    rec = None
    while rec is None:
        if not alive(pid):
            log(f"pilot pid {pid} ended before state {it} was read: nothing to do")
            return 0
        rs = records(jl)
        rec = next((r for r in rs if r.get("it") == it and "F" in r), None)
        if rec is None:
            time.sleep(5)
    prev = next(r for r in rs if r.get("it") == it - 1 and "F" in r)
    d_delta = Decimal(rec["Delta_str"]) - Decimal(prev["Delta_str"])
    log(f"state {it}: |F| {rec['F']:.3e}, Delta {rec['Delta_str']}, dDelta {d_delta:+.3e}, lam {rec.get('lam')}, "
        f"dz_full {rec.get('dz_full')}, junk {rec.get('junk')}")
    nxt = f"Newton call {it + 1} of at most"
    t_end = time.time() + 180
    goes_on = False
    while time.time() < t_end:
        text = open(lg).read()
        tail = text[text.rfind(f"state {it}:"):]
        if nxt in tail:
            goes_on = True
            break
        if not alive(pid):
            break
        time.sleep(1)
    if not goes_on:
        log(f"call {it + 1} did not start ({'pilot ended itself' if not alive(pid) else 'no log line in 180 s, pilot alive'}): "
            "nothing sent")
        return 0
    ok = ckpt_state(ck, it, rec["F"])
    why = decide(d_delta, ok, gate, mutate)
    if why != "term":
        log(f"call {it + 1} started and nothing is stopped: {why}; report, a restart is needed")
        return 2
    if dry:
        log(f"dry: would send SIGTERM to {pid}")
        return 0
    if not alive(pid):
        log("pilot ended itself just now: nothing sent")
        return 0
    os.kill(pid, signal.SIGTERM)
    log(f"call {it + 1} started; checkpoint holds state {it}, |dDelta| {abs(d_delta):.3e} <= {gate:g}: SIGTERM sent to pid {pid}")
    t_end = time.time() + 60
    while alive(pid) and time.time() < t_end:
        time.sleep(1)
    log(f"pilot pid {pid} {'still alive 60 s after SIGTERM' if alive(pid) else 'ended'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
