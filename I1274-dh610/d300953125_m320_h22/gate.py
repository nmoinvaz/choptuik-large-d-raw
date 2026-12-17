#!/usr/bin/env python3
"""gate of the d31025_m320_h22 chain (t5's hc m378, the Newton gate of dh370's m377)

    python3 gate.py RUN.LOG UNIT [--poll 20]
    python3 gate.py --selftest [--mutate no3x|no1e26|step1abs|swap]

Reads the "newton k: |F| A -> B" lines of RUN.LOG. Newton step 1 stops UNIT only if it cuts |F| by less than 3 (A / B < 3);
step 2 stops it if B is above 1e-26, before the factor. A step that ends the unit's run by itself ends the watch.
"""
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from decimal import Decimal

CUT, FLOOR = Decimal(3), Decimal("1e-26")
LINE = re.compile(r"newton (\d+): \|F\| ([0-9.e+-]+) -> ([0-9.e+-]+),")


def decide(k, a, b, mutate=""):
    """None to go on, else the reason to stop, for Newton step k taking |F| from a to b"""
    a, b = Decimal(a), Decimal(b)
    if k == 1 or mutate == "swap":
        if mutate != "no3x" and a / b < CUT:
            return f"cut {a / b:.3g} below {CUT}"
    if k == 2 or mutate == "step1abs":
        if mutate != "no1e26" and b > FLOOR:
            return f"|F| {b:.3e} above {FLOOR:.0e}"
    return None


def selftest(mutate):
    cases = [("step 1, 5.222e-27 -> 1.554e-29 (cut 336)", 1, "5.222e-27", "1.554e-29", False),
             ("step 1, cut 2.08", 1, "5.2e-27", "2.5e-27", True),
             ("step 1, cut 3.06", 1, "5.2e-27", "1.7e-27", False),
             ("step 1, cut 2.89", 1, "5.2e-27", "1.8e-27", True),
             ("step 1, cut exactly 3", 1, "3e-27", "1e-27", False),
             ("step 1, |F| raised to 2e-26", 1, "5e-27", "2e-26", True),
             ("step 1, cut 5 to 1e-24: no absolute rule at step 1", 1, "5e-24", "1e-24", False),
             ("step 2, 4.434e-28 -> 2.678e-28 (cut 1.66, under 1e-26)", 2, "4.434e-28", "2.678e-28", False),
             ("step 2, 1.2e-26", 2, "1e-27", "1.2e-26", True),
             ("step 2, exactly 1e-26", 2, "1e-27", "1e-26", False),
             ("step 2, 5e-28 -> 5e-28 (no cut needed)", 2, "5e-28", "5e-28", False)]
    bad = 0
    for name, k, a, b, want in cases:
        got = decide(k, a, b, mutate)
        ok = (got is not None) == want
        print(("ok    " if ok else "WRONG ") + f"{name}: {'stop (' + got + ')' if got else 'go on'}, want {'stop' if want else 'go on'}")
        bad += not ok
    return 1 if bad else 0


def active(unit):
    return subprocess.run(["systemctl", "--user", "is-active", "-q", unit]).returncode == 0


def stamp(msg):
    print(f"{datetime.now(timezone.utc):%F %T} {msg}", flush=True)


def watch(path, unit, poll):
    k = 1
    while k <= 2:
        try:
            text = open(path).read()
        except FileNotFoundError:
            text = ""
        m = next((x for x in LINE.finditer(text) if int(x.group(1)) == k), None)
        if m is None:
            if not active(unit):
                stamp(f"unit ended before newton {k}")
                return 0
            time.sleep(poll)
            continue
        why = decide(k, m.group(2), m.group(3))
        stamp(m.group(0).rstrip(","))
        if why is None:
            print(f"gate {k}: |F| {m.group(2)} -> {m.group(3)} passes", flush=True)
            k += 1
            continue
        print(f"gate {k}: {why}, stopping", flush=True)
        subprocess.run(["systemctl", "--user", "stop", unit])
        return 0
    return 0


def main():
    a = sys.argv[1:]
    mutate = a[a.index("--mutate") + 1] if "--mutate" in a else ""
    if "--selftest" in a:
        return selftest(mutate)
    poll = float(a[a.index("--poll") + 1]) if "--poll" in a else 20.0
    return watch(a[0], a[1], poll)


if __name__ == "__main__":
    sys.exit(main())
