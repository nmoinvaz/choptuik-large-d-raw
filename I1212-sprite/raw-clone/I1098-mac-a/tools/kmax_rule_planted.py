"""Planted truth for kmax_rule.py v2 (#1098): synthetic release_ls.jsonl logs with known harmonic changes, run through
kmax_rule's own read() and rule(). Pass criteria, fixed before the run:

  geometric r 0.013, unpatched          exit 0, r within 2% of 0.013
  geometric r 0.10, unpatched           exit 2 (slow fall)
  patched, changes 1e-29 (noise)        exit 0 (floor clause)
  control: patched, h23 turn 5e-27      exit 2
  control: patched, c21 3e-27           exit 2
  control: patched, h23 took a step     exit 2
  control: patched, --floor 1e-31       exit 2 (the floor clause is what passes the noise case)

With stored tails as further arguments (TAIL.jsonl ...), each must give v1's verdict (kmax_rule_v1.py beside this file)
with |r_v2 - r_v1| < 0.001. Exits non-zero when any case fails.

    python3 kmax_rule_planted.py [TAIL.jsonl ...]
"""
import json
import os
import re
import subprocess
import sys
import tempfile
from decimal import Decimal, getcontext

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kmax_rule import read, rule  # noqa: E402

getcontext().prec = 60
D0 = Decimal("1.644412438391850587614423609833782121232")


def log(path, own, steps, pend_base=Decimal(0), noise=None):
    """Write a release_ls.jsonl: harmonic k's own change own[k]; steps[k] accepted steps take it (and the pending left
    by k-2), and the release pending is pend_base + the sum of the own changes of released-unstepped harmonics so far."""
    noise = noise or {}
    d, carry, out = D0, pend_base, []
    for k in sorted(own):
        carry += own[k] + noise.get(k, Decimal(0))
        if steps.get(k, 0):
            for o in range(steps[k]):
                d += carry / steps[k]
                out.append({"harm": k, "outer": o, "accepted": True, "Delta": str(d), "dDelta_full": float(carry)})
            carry = Decimal("1e-40")
        out.append({"harm": k, "outer": steps.get(k, 0), "done": True, "dDelta_full": float(carry)})
    with open(path, "w") as f:
        f.writelines(json.dumps(r) + "\n" for r in out)


def case(name, path, want, rtrue=None, floor=1e-27):
    code, msg = rule(*read(path), floor=floor)
    ok = code == want
    if ok and rtrue is not None:
        r = float(re.search(r" r ([0-9.e+-]+)", msg).group(1))
        ok = abs(r / rtrue - 1) < 0.02
    print(f"{'PASS' if ok else 'FAIL'} {name}: exit {code} (want {want}); {msg}")
    return ok


def main():
    tmp = tempfile.mkdtemp(prefix="kmax_planted_")
    ks = range(13, 25, 2)
    res = []
    for rt, want in ((0.013, 0), (0.10, 2)):
        p = os.path.join(tmp, f"geo{rt}.jsonl")
        own = {k: Decimal("1e-14") * Decimal(rt) ** ((k - 13) // 2) for k in ks}
        log(p, own, {k: (2 if k < 23 else 0) for k in ks})
        res.append(case(f"geometric r {rt}, unpatched", p, want, rtrue=rt if want == 0 else None))
    pat = {13: Decimal("1e-14"), 15: Decimal("-2.9e-25"), 17: Decimal("-1.4e-26"), 19: Decimal("6e-30"),
           21: Decimal("6e-30"), 23: Decimal("-1e-29")}
    st = {13: 2, 15: 1}
    for name, mod, stp, want, fl in (("patched, changes 1e-29 (noise)", {}, {}, 0, 1e-27),
                                     ("control: patched, h23 turn 5e-27", {23: Decimal("5e-27")}, {}, 2, 1e-27),
                                     ("control: patched, c21 3e-27", {21: Decimal("3e-27")}, {}, 2, 1e-27),
                                     ("control: patched, h23 took a step", {}, {23: 1}, 2, 1e-27),
                                     ("control: patched, --floor 1e-31", {}, {}, 2, 1e-31)):
        p = os.path.join(tmp, re.sub(r"\W+", "_", name) + ".jsonl")
        log(p, {**pat, **mod}, {**st, **stp})
        res.append(case(name, p, want, floor=fl))
    v1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kmax_rule_v1.py")
    for t in sys.argv[1:]:
        o1 = subprocess.run([sys.executable, "-B", v1, t], capture_output=True, text=True)
        code, msg = rule(*read(t))
        m1, m2 = re.search(r" r ([0-9.e+-]+)", o1.stdout), re.search(r" r ([0-9.e+-]+)", msg)
        dr = abs(float(m1.group(1)) - float(m2.group(1))) if m1 and m2 else 0.0
        ok = code == o1.returncode and dr < 0.001
        print(f"{'PASS' if ok else 'FAIL'} stored {os.path.join(*t.split(os.sep)[-2:])}: v1 exit {o1.returncode}, v2 exit {code}, "
              f"|dr| {dr:.1e}")
        res.append(ok)
    print(f"{sum(res)} of {len(res)} pass")
    return 0 if all(res) else 1


if __name__ == "__main__":
    sys.exit(main())
