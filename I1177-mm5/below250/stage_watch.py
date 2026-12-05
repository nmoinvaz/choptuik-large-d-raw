#!/usr/bin/env python3
"""Sentinel beside a below250 run (README.md): prints EVENT lines and exits at the first new one; re-run it to wait for the next.

    python3 -I stage_watch.py JOBDIR PID LIMIT10 [--scale=F]    LIMIT10: ten times the guess's predicted distance in Delta;
                                                     F multiplies every predicted stage time (the table's, from D 259.8994)
    python3 -I stage_watch.py --times JOBDIR [LIMIT10]   every event of a finished job, with its stage times (no state file)
    python3 -I stage_watch.py --selftest             planted logs: each rule fires on its fault and stays quiet on a healthy log

Events (state in JOBDIR/watch_reported.json): TAIL <h> (a tail harmonic's state is written), END <stage> (a stage's rc line, a nonzero rc is also STOP), LATE <stage> (a stage
past twice its predicted time; the job is not killed, the log is read), GUESS (the recorded guess's distance against LIMIT10;
over it, or a jump that did not converge, is STOP), DIED (PID gone without an end line). Exit 0 for events, 2 if one is STOP.
Predicted times (s) are D 259.8994's at 4 threads on mm5 (jump: the 3-source runs' 14 to 21 s)."""
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
import time

# stage -> (predicted s, run.log or pre.log marker that ends it)
STAGES = [("jump", 25.0), ("gate_rls", 690.0), ("rls13", 460.0), ("tail", 3740.0), ("kstar", 610.0)]
MARK = {"gate_rls": "rls h5-h11", "rls13": "rls h13", "tail": "tail", "kstar": "kstar"}


def rd(p):
    return open(p).read().splitlines() if os.path.exists(p) else []


def stamp(day, hms, prev):
    """datetime of HH:MM:SS on day, rolled forward past prev"""
    t = dt.datetime.strptime(f"{day} {hms}", "%Y-%m-%d %H:%M:%S").replace(tzinfo=dt.timezone.utc)
    while t < prev:
        t += dt.timedelta(days=1)
    return t


def scan(d, now, limit10, pid_alive=True):
    """(key, text, stop) for every event the logs hold now; the caller keeps the keys already reported"""
    ev = []
    pre, run = rd(f"{d}/pre.log"), rd(f"{d}/run.log")
    m0 = next((re.match(r"start (\S+) (\S+) UTC", l) for l in pre if l.startswith("start ")), None)
    if not m0:
        return ev
    t0 = stamp(m0.group(1), m0.group(2), dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc))
    prev, done = t0, set()
    ends = {}
    mj = next((re.match(r"jump rc (\d+) (\S+)", l) for l in pre if l.startswith("jump rc ")), None)
    if mj:
        ends["jump"] = (int(mj.group(1)), stamp(m0.group(1), mj.group(2), t0))
    for name, _ in STAGES[1:]:
        ml = next((re.match(rf"{MARK[name]} rc (\d+) (\S+)", l) for l in run if l.startswith(MARK[name] + " rc ")), None)
        if ml:
            ends[name] = (int(ml.group(1)), stamp(m0.group(1), ml.group(2), prev))
            prev = ends[name][1]
        elif name in ends:
            pass
    # a stage's start is the previous stage's end
    start = {"jump": t0}
    for (a, _), (b, _) in zip(STAGES, STAGES[1:]):
        if a in ends:
            start[b] = ends[a][1]
    for name, pred in STAGES:
        if name in ends:
            rc, t = ends[name]
            took = (t - start[name]).total_seconds()
            ev.append((f"END {name}", f"{name} rc {rc} after {took:.0f} s (predicted {pred:.0f} s, ratio {took / pred:.2f})", rc != 0))
        elif name in start:
            wait = (now - start[name]).total_seconds()
            if wait > 2 * pred:
                ev.append((f"LATE {name}", f"{name} has run {wait:.0f} s, over twice its predicted {pred:.0f} s: read the log", False))
            break
    # the tail's progress: one event per harmonic's released state (its file's time, UTC)
    for f in sorted(glob.glob(f"{d}/tail/release_ls_h*_D*.npz")):
        m = re.search(r"release_ls_h(\d+)_D[0-9.]+\.npz$", f)
        if m:
            t = dt.datetime.fromtimestamp(os.path.getmtime(f), dt.timezone.utc)
            ev.append((f"TAIL h{m.group(1)}", f"h{m.group(1)} state written {t:%H:%M:%S} UTC", False))
    # the guess's distance, once the jump has ended
    jl = rd(f"{d}/jump/jump.log")
    if "jump" in ends:
        ms = next((re.match(r"\s+start: max \|F\| \S+, Delta (\S+)", l) for l in jl if "start: max" in l), None)
        mc = next((re.match(r"\s+converged; Delta ([0-9.]+);", l) for l in jl if l.lstrip().startswith("converged;")), None)
        if not (ms and mc):
            ev.append(("GUESS", "the jump did not converge from the guess (no 'converged' line): STOP", True))
        else:
            from decimal import Decimal, getcontext
            getcontext().prec = 50
            dist = abs(Decimal(ms.group(1)) - Decimal(mc.group(1)))
            over = dist > Decimal(repr(limit10))
            ev.append(("GUESS", f"guess's distance {float(dist):.4e} = {float(dist) / (limit10 / 10):.2f} x the predicted "
                       f"({limit10 / 10:.3e}); limit {limit10:.3e}" + (": over 10 x, STOP" if over else ": within 10 x"), over))
    if not pid_alive and "kstar" not in ends:
        ev.append(("DIED", "the job's process is gone before the k* stage's rc line", True))
    return ev


def main():
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(selftest())
    for a in sys.argv[1:]:
        if a.startswith("--scale="):
            STAGES[:] = [(n, t * float(a[8:])) for n, t in STAGES]
    sys.argv = [a for a in sys.argv if not a.startswith("--scale=")]
    if sys.argv[1:2] == ["--times"]:
        for k, t, stop in scan(sys.argv[2], dt.datetime.now(dt.timezone.utc), float(sys.argv[3]) if len(sys.argv) > 3 else 1e9, False):
            print(f"{'STOP ' if stop else ''}{k}: {t}")
        sys.exit(0)
    d, pid, lim = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rep_path = f"{d}/watch_reported.json"
    rep = set(json.load(open(rep_path))) if os.path.exists(rep_path) else set()
    while True:
        try:
            os.kill(pid, 0)
            alive = True
        except ProcessLookupError:
            alive = False
        new = [e for e in scan(d, dt.datetime.now(dt.timezone.utc), lim, alive) if e[0] not in rep]
        if new:
            for k, t, stop in new:
                print(f"EVENT {'STOP ' if stop else ''}{k}: {t}", flush=True)
                rep.add(k)
            json.dump(sorted(rep), open(rep_path, "w"))
            sys.exit(2 if any(s for _, _, s in new) else 0)
        if not alive and not [1 for k in rep if k == "END kstar"]:
            time.sleep(5)  # the DIED event is raised by scan on the next pass
            continue
        time.sleep(15)


def selftest():
    keep = []
    T0 = dt.datetime(2026, 12, 5, 13, 0, 0, tzinfo=dt.timezone.utc)
    hms = lambda s: (T0 + dt.timedelta(seconds=s)).strftime("%H:%M:%S")

    def make(pre, run, jump):
        keep.append(tempfile.TemporaryDirectory(prefix="stagewatch_"))
        d = keep[-1].name
        os.makedirs(f"{d}/jump")
        for n, ls in (("pre.log", pre), ("run.log", run), ("jump/jump.log", jump)):
            open(f"{d}/{n}", "w").write("\n".join(ls) + "\n")
        return d

    pre = lambda j: ["start 2026-12-05 13:00:00 UTC"] + ([f"jump rc 0 {hms(j)}"] if j is not None else [])
    run = lambda **k: [f"{n} rc {rc} {hms(s)}" for n, (rc, s) in k.items()]
    JL = lambda dist, conv=True: ["  start: max |F| 1.4e-08, Delta 1.6856769196843907708799510000", ] + \
        ([f"  converged; Delta {1.6856769196843907708799510000 + dist:.28f}; saved x.npz"] if conv else [])
    lim = 4.28e-9
    R = {"rls h5-h11": (0, 700), "rls h13": (0, 1100)}
    def make_tail():
        d = make(pre(20), [f"rls h5-h11 rc 0 {hms(700)}", f"rls h13 rc 0 {hms(1100)}"], JL(4.28e-10))
        os.makedirs(f"{d}/tail")
        open(f"{d}/tail/release_ls_h15_D245.6366.npz", "w").write("x")
        open(f"{d}/tail/release_ls_h15_D245.6366_step.npz", "w").write("x")
        return d

    quiet = lambda g: not [k for k in g if k.startswith(("LATE", "STOP", "END"))]
    has = lambda w: (lambda g: w in g)
    guess_ok = lambda g: "GUESS" in g and not any(k.startswith("STOP") for k in g)
    cases = [("healthy: jump running 20 s", make(pre(None), [], []), 20, quiet),
             ("planted: jump running 60 s (over 2 x 25)", make(pre(None), [], []), 60, has("LATE jump")),
             ("healthy: jump ended, guess at 1.0 x", make(pre(20), [], JL(4.28e-10)), 40, guess_ok),
             ("healthy: guess at 9.9 x", make(pre(20), [], JL(4.24e-9)), 40, guess_ok),
             ("planted: guess at 11 x", make(pre(20), [], JL(4.7e-9)), 40, has("STOP GUESS")),
             ("planted: the jump did not converge", make(pre(20), [], JL(0, False)), 40, has("STOP GUESS")),
             ("healthy: gate+h5-h11 at 800 s", make(pre(20), [], JL(4.28e-10)), 820, lambda g: not [k for k in g if k.startswith(("LATE", "STOP"))]),
             ("planted: gate+h5-h11 at 1500 s", make(pre(20), [], JL(4.28e-10)), 1500, has("LATE gate_rls")),
             ("healthy: h5-h11 ended at 700 s", make(pre(20), [f"rls h5-h11 rc 0 {hms(700)}"], JL(4.28e-10)), 710, has("END gate_rls")),
             ("planted: h13 rc 3", make(pre(20), [f"rls h5-h11 rc 0 {hms(700)}", f"rls h13 rc 3 {hms(1100)}"], JL(4.28e-10)), 1110,
              has("STOP END rls13")),
             ("healthy: tail h15 state written", make_tail(), 1500, has("TAIL h15")),
             ("planted: process gone mid-tail (gone)", make(pre(20), [f"rls h5-h11 rc 0 {hms(700)}", f"rls h13 rc 0 {hms(1100)}"], JL(4.28e-10)), 1500,
              has("STOP DIED"))]
    bad = 0
    for name, d, at, want in cases:
        ev = scan(d, T0 + dt.timedelta(seconds=at), lim, pid_alive="gone" not in name)
        got = [("STOP " if s else "") + k for k, _, s in ev]
        ok = want(got)
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {got or 'no event'}")
    print(f"selftest: {len(cases) - bad} of {len(cases)} ok")
    return 1 if bad else 0


if __name__ == "__main__":
    main()
