#!/usr/bin/env python3
"""#1153 h22: the end gate for D 3.01425f (t5's hc m367, 15 Dec 2026), replacing term_after_call.py's state-5 unit

    python3 end_gate.py JSONL LOG CKPT find:NEEDLE --D 3.01425 [--unit U] [--from 5] [--fbar 1e-9] [--gate 4.6e-9] [--cut2 3] [--dry]
    python3 end_gate.py --replay JSONL [--from 5] [--fbar 1e-9] [--gate 4.6e-9]
    python3 end_gate.py --selftest [--mutate nofbar|nogate|from1|nockpt|nocut2|cut2off1]

After each state k >= --from whose |F| is below --fbar and whose |dDelta| (Delta of state k minus state k - 1) is at most --gate, and once the
log shows "Newton call k+1 of at most" (the checkpoint then holds state k), it checks the checkpoint, copies it to <tag>_state<k>.npz,
sends SIGTERM to the pilot python, and writes stopped.json beside the jsonl: {"D", "M", "reason": "sigterm", "junk_sigma_floor", "states"}.
A pilot that ends by itself (tol, floor, it_max, a stop rule) is left alone. --cut2 C stops the unit U when state 2's |F| is not C times
below state 1's (the call 2 check), and logs it. --replay prints the state the rule picks on a finished jsonl and starts nothing.
"""
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from decimal import Decimal

H = "/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/nh/h22"
sys.path.insert(0, H)
import term_after_call as T  # noqa: E402

FROM, FBAR, GATE, CUT2 = 5, 1e-9, Decimal("4.6e-9"), 3.0


def log(msg):
    with open(os.environ.get("END_GATE_OUT", f"{H}/run.out"), "a") as f:
        f.write(f"{datetime.now(timezone.utc):%F %T} UTC end gate: {msg}\n")


def states(recs):
    return {r["it"]: r for r in recs if "F" in r and "it" in r}


def d_delta(st, k):
    return Decimal(st[k]["Delta_str"]) - Decimal(st[k - 1]["Delta_str"])


def qualifies(st, k, kfrom=FROM, fbar=FBAR, gate=GATE, mutate=""):
    """does state k end the run: k >= kfrom, |F| below fbar, |dDelta| within gate"""
    if k < (1 if mutate == "from1" else kfrom) or k not in st or k - 1 not in st:
        return False
    if st[k]["F"] >= fbar and mutate != "nofbar":
        return False
    return abs(d_delta(st, k)) <= gate or mutate == "nogate"


def pick(recs, kfrom=FROM, fbar=FBAR, gate=GATE, mutate=""):
    st = states(recs)
    return next((k for k in sorted(st) if qualifies(st, k, kfrom, fbar, gate, mutate)), None)


def cut2_fails(st, c=CUT2, mutate=""):
    """call 2 cut |F| by less than c (the unit is stopped); needs states 1 and 2"""
    if mutate == "nocut2" or 1 not in st or 2 not in st:
        return False
    return st[1]["F"] / st[2]["F"] < (c * 0.5 if mutate == "cut2off1" else c)


def planted(it, F, delta):
    return dict(it=it, F=F, Delta_str=delta)


def selftest(mutate):
    base = [planted(0, 1e-2, "2.1281000"), planted(1, 3e-3, "2.1281100"), planted(2, 1e-5, "2.1281200"), planted(3, 1e-8, "2.1281200"),
            planted(4, 4e-11, "2.1281200"), planted(5, 3e-11, "2.1281200001"), planted(6, 2e-11, "2.12812000011")]
    cases = [("states 0-6, state 5 below 1e-9 and dDelta 1e-10: picks 5", base, 5),
             ("state 5 with |F| 3e-9 (above the bar): picks 6", [dict(r, F=3e-9) if r["it"] == 5 else r for r in base], 6),
             ("state 5 with dDelta 1e-8 (above the gate): picks 6", [dict(r, Delta_str="2.1281200100" if r["it"] == 5 else "2.1281200100001") if r["it"] >= 5 else r for r in base], 6),
             ("states 0-5, state 4 is below the bar but k < 5, state 5 is not (|F| 1e-8): none", [dict(r, F=1e-8) if r["it"] == 5 else r for r in base][:6], None),
             ("only states 0-3: none", base[:4], None)]
    bad = 0
    for name, recs, want in cases:
        got = pick(recs, mutate=mutate)
        ok = got == want
        print(("ok    " if ok else "WRONG ") + f"{name}: {got}, want {want}")
        bad += not ok
    for name, f1, f2, want in [("call 2 cut 2.9", 2.9e-3, 1e-3, True), ("call 2 cut 3.0", 3e-3, 1e-3, False), ("call 2 cut 1.6 (below 3, above half of it)", 1.6e-3, 1e-3, True)]:
        st = states([planted(1, f1, "1"), planted(2, f2, "1")])
        got = cut2_fails(st, mutate=mutate)
        ok = got == want
        print(("ok    " if ok else "WRONG ") + f"{name}: stop {got}, want {want}")
        bad += not ok
    return 1 if bad else 0


def replay(path, kfrom, fbar, gate):
    recs = [json.loads(line) for line in open(path)]
    st = states(recs)
    for k in sorted(st):
        if k >= 1:
            print(f"state {k}: |F| {st[k]['F']:.3e}, dDelta {d_delta(st, k):+.3e}, qualifies {qualifies(st, k, kfrom, fbar, gate)}")
    k = pick(recs, kfrom, fbar, gate)
    print(f"picks state {k}" if k is not None else "picks no state")
    return 0


def main():
    a = sys.argv[1:]

    def opt(name, default, cast=str):
        return cast(a[a.index(name) + 1]) if name in a else default
    mutate = opt("--mutate", "")
    kfrom, fbar, gate = opt("--from", FROM, int), opt("--fbar", FBAR, float), opt("--gate", GATE, Decimal)
    if "--selftest" in a:
        return selftest(mutate)
    if "--replay" in a:
        return replay(a[a.index("--replay") + 1], kfrom, fbar, gate)
    jl, lg, ck, who = a[0], a[1], a[2], a[3]
    unit, dry, D, c2 = opt("--unit", None), "--dry" in a, opt("--D", None), opt("--cut2", CUT2, float)
    log(f"waits for the pilot python with {who[5:]} in its arguments{f' (unit {unit})' if unit else ''}")
    pid = None
    while pid is None:
        pid = T.find_pid(who[5:])
        if pid is None:
            if unit and not T.unit_active(unit):
                log(f"unit {unit} ended before the pilot started: nothing to do")
                return 0
            time.sleep(10)
    time.sleep(2)
    log(f"watches {os.path.basename(jl)}, pilot pid {pid}: state k >= {kfrom} with |F| < {fbar:g} and |dDelta| <= {gate:g} ends it by SIGTERM "
        f"once call k+1 starts; call 2 cut at least {c2:g} or unit {unit} is stopped{' (dry)' if dry else ''}")
    done, cut_checked = set(), False
    while T.alive(pid):
        recs = T.records(jl) if os.path.exists(jl) else []
        st = states(recs)
        if not cut_checked and 2 in st and 1 in st:
            cut_checked = True
            r1, r2 = st[1]["F"], st[2]["F"]
            if cut2_fails(st, c2):
                log(f"call 2 cut |F| {r1:.3e} -> {r2:.3e}, a factor {r1 / r2:.3g} below {c2:g}: stops unit {unit}{' (dry)' if dry else ''}; report, next try D 3.014375")
                if not dry and unit:
                    rc = subprocess.run(["systemctl", "--user", "stop", unit]).returncode
                    log(f"unit {unit} stopped (rc {rc})")
                return 3
            log(f"call 2 cut |F| {r1:.3e} -> {r2:.3e}, a factor {r1 / r2:.3g}, at least {c2:g}: goes on")
        k = next((k for k in sorted(st) if k not in done and qualifies(st, k, kfrom, fbar, gate)), None)
        for j in sorted(st):
            if j not in done and j >= kfrom and j - 1 in st and j != k and not qualifies(st, j, kfrom, fbar, gate):
                done.add(j)
                log(f"state {j}: |F| {st[j]['F']:.3e}, dDelta {d_delta(st, j):+.3e}: does not end the run")
        if k is None:
            time.sleep(1)
            continue
        r, dd = st[k], d_delta(st, k)
        log(f"state {k}: |F| {r['F']:.3e}, Delta {r['Delta_str']}, dDelta {dd:+.3e}, lam {r.get('lam')}, dz_full {r.get('dz_full')}: qualifies")
        nxt, t_end, goes_on = f"Newton call {k + 1} of at most", time.time() + 180, False
        while time.time() < t_end:
            text = open(lg).read()
            if nxt in text[text.rfind(f"state {k}:"):]:
                goes_on = True
                break
            if not T.alive(pid):
                break
            time.sleep(1)
        if not goes_on:
            log(f"call {k + 1} did not start ({'pilot ended itself' if not T.alive(pid) else 'no log line in 180 s, pilot alive'}): nothing sent")
            return 0
        if not T.ckpt_state(ck, k, r["F"]):
            log(f"call {k + 1} started and the checkpoint is not state {k}: nothing stopped; report, a restart is needed")
            return 2
        copy = ck.replace("_ckpt.npz", f"_state{k}.npz")
        if dry:
            log(f"dry: would copy the checkpoint to {os.path.basename(copy)}, send SIGTERM to {pid}, write stopped.json")
            return 0
        shutil.copyfile(ck, copy)
        if not T.alive(pid):
            log(f"pilot ended itself just now; the checkpoint (state {k}) is copied to {os.path.basename(copy)}, nothing sent")
            return 0
        os.kill(pid, signal.SIGTERM)
        log(f"call {k + 1} started; checkpoint holds state {k}, copied to {os.path.basename(copy)}; SIGTERM sent to pid {pid}")
        t_end = time.time() + 60
        while T.alive(pid) and time.time() < t_end:
            time.sleep(1)
        same = open(ck, "rb").read() == open(copy, "rb").read()
        log(f"pilot pid {pid} {'still alive 60 s after SIGTERM' if T.alive(pid) else 'ended'}; checkpoint after the end {'equals' if same else 'DIFFERS from'} the copy")
        stopped = dict([("D", D), ("M", 384), ("reason", "sigterm"), ("junk_sigma_floor", 1e-12), ("states", os.path.basename(jl))])
        with open(os.path.join(os.path.dirname(jl), "stopped.json"), "w") as f:
            json.dump(stopped, f)
            f.write("\n")
        with open(os.path.join(os.path.dirname(jl), "README.md"), "a") as f:
            f.write(f"\n`stopped.json` marks the end: the run was ended by the end gate (end_gate.py, unit term-h22-d301425f) after state {k}, "
                    f"so pilot.py wrote no result record; `{os.path.basename(copy)}` is that state's checkpoint.\n")
        log(f"stopped.json written: {json.dumps(stopped)}")
        return 0
    log("pilot ended before any state qualified: nothing to do")
    return 0


if __name__ == "__main__":
    sys.exit(main())
