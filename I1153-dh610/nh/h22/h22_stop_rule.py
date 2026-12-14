#!/usr/bin/env python3
"""#1153 h22: the stop rule for D 3.0145f (t5's hc 14 Dec 2026, after call 1)

    python3 h22_stop_rule.py PILOT.jsonl UNIT [--from 2] [--lam 0.125] [--dz 10] [--poll 5]
    python3 h22_stop_rule.py --real PILOT.jsonl [--from 2]
    python3 h22_stop_rule.py --selftest [--mutate nolam|nodz|from1|strict]

Stops the systemd unit UNIT at the end of a call whose line-search factor lam is at most --lam while the call's dz_full (the
Newton step's max norm before the junk removal; `dz` is the one after it) is above --dz, from call --from on. A failed line
search counts as lam 0. A full-step call (lam 1) that cuts |F| by less than 10 is not a stop. The unit's next call has just
started when the rule fires, so the checkpoint of the call that ended is the one to restart from.
"""
import json
import subprocess
import sys
import time
from datetime import datetime, timezone

H = "/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/nh/h22"
FROM, LAM, DZ = 2, 0.125, 10.0


def fires(r, it_from=FROM, lam_max=LAM, dz_min=DZ, mutate=""):
    """does the record r of one accepted call (or failed line search) trigger the stop"""
    if r.get("it", 0) < (1 if mutate == "from1" else it_from) or "dz_full" not in r:
        return False
    lam = 0.0 if r.get("failed") == "line search" else r.get("lam")
    if lam is None:
        return False
    if mutate == "nolam":
        lam = 0.0
    big = r["dz_full"] > dz_min if mutate != "strict" else r["dz_full"] >= dz_min
    if mutate == "nodz":
        big = True
    return lam <= lam_max and big


def planted(it, lam, dz_full, failed=None):
    r = dict(it=it, F=1e-4, dz=1.0, dz_full=dz_full, junk=10)
    if failed:
        r["failed"] = failed
    else:
        r["lam"] = lam
    return r


def selftest(mutate):
    cases = [("old 3.0145 call 1, lam 1/512, dz_full 2184: before --from", planted(1, 1 / 512, 2184.0), False),
             ("call 2, lam 1/8, dz_full 11", planted(2, 1 / 8, 11.0), True),
             ("call 2, lam 1/8, dz_full 10: not above", planted(2, 1 / 8, 10.0), False),
             ("call 2, lam 1, dz_full 45: a full step is not a stop", planted(2, 1.0, 45.0), False),
             ("call 3, lam 1/4, dz_full 50", planted(3, 1 / 4, 50.0), False),
             ("call 2, lam 1/16, dz_full 5", planted(2, 1 / 16, 5.0), False),
             ("call 4, lam 1/512, dz_full 2184", planted(4, 1 / 512, 2184.0), True),
             ("call 2, failed line search, dz_full 30", planted(2, None, 30.0, failed="line search"), True),
             ("call 2, failed line search, dz_full 3", planted(2, None, 3.0, failed="line search"), False),
             ("state 0 (no lam, no dz_full)", dict(it=0, F=1e-3), False),
             ("A/B call 5 as logged: lam 1/32, dz_full 9.392", planted(5, 1 / 32, 9.392), False)]
    bad = 0
    for name, r, want in cases:
        got = fires(r, mutate=mutate)
        print(("ok    " if got == want else "WRONG ") + f"{name}: {'stop' if got else 'go on'}, want {'stop' if want else 'go on'}")
        bad += got != want
    return 1 if bad else 0


def real(path, it_from):
    recs = [json.loads(line) for line in open(path)]
    for r in recs:
        if "dz_full" in r:
            print(f"call {r['it']}: lam {r.get('lam', 'failed')} dz_full {r['dz_full']:.4g} dz {r['dz']:.4g}" if "dz" in r else
                  f"call {r['it']}: failed line search dz_full {r['dz_full']:.4g}",
                  "-> STOP" if fires(r, it_from) else "-> go on")
    return 0


def log(msg):
    with open(f"{H}/run.out", "a") as f:
        f.write(f"{datetime.now(timezone.utc):%F %T} UTC stop rule: {msg}\n")


def active(unit):
    return subprocess.run(["systemctl", "--user", "is-active", "-q", unit]).returncode == 0


def watch(path, unit, it_from, poll):
    log(f"watches {path.rsplit('/', 1)[-1]} for call >= {it_from} with lam <= {LAM:g} and dz_full > {DZ:g}, unit {unit}")
    seen = 0
    while active(unit):
        try:
            lines = open(path).read().splitlines()
        except FileNotFoundError:
            lines = []
        for line in lines[seen:]:
            try:
                r = json.loads(line)
            except ValueError:
                break
            seen += 1
            if fires(r, it_from):
                lam = 0.0 if r.get("failed") == "line search" else r["lam"]
                log(f"call {r['it']}: lam {lam:g}, dz_full {r['dz_full']:.4g}, dz {r.get('dz', float('nan')):.4g}, |F| {r['F']:.3e}: "
                    f"stops unit {unit}")
                rc = subprocess.run(["systemctl", "--user", "stop", unit]).returncode
                log(f"unit {unit} stopped (rc {rc}); report and wait, no other D")
                return 0
        time.sleep(poll)
    log(f"unit {unit} ended by itself; {seen} record(s) read, rule not fired")
    return 0


def main():
    a = sys.argv[1:]
    mutate = a[a.index("--mutate") + 1] if "--mutate" in a else ""
    it_from = int(a[a.index("--from") + 1]) if "--from" in a else FROM
    poll = float(a[a.index("--poll") + 1]) if "--poll" in a else 5.0
    if "--selftest" in a:
        return selftest(mutate)
    if "--real" in a:
        return real(a[a.index("--real") + 1], it_from)
    files = [x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or not a[i - 1].startswith("--"))]
    return watch(files[0], files[1], it_from, poll)


if __name__ == "__main__":
    sys.exit(main())
