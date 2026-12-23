"""summary.py RUNDIR: the table of #1326's run from its logs (run.log, jump/jump.log, rls/rls.log, rls13/rls.log): Delta
after the held solve and after each released harmonic, its change, the last target |F|, and each stage's wall time.
The two extrapolations and the forecast it compares with were written by t5 before the run."""
import datetime as dt
import os
import re
import sys

import mpmath as mp

mp.mp.dps = 60
run = sys.argv[1]
read = lambda p: open(os.path.join(run, p), encoding="utf-8").read() if os.path.exists(os.path.join(run, p)) else ""
log = read("run.log")


def when(pat):
    m = re.search(pat + r".*?(\d\d-\d\d \d\d:\d\d:\d\d)$", log, re.M)
    return dt.datetime.strptime("2026-" + m.group(1), "%Y-%m-%d %H:%M:%S") if m else None


t = {"start": when(r"^start "), "held": when(r"^held solve rc"), "gate": when(r"^ks gate"),
     **{f"h{h}": when(rf"^h{h} rc") for h in (5, 7, 9, 11, 13)}, "end": when(r"^end")}
held = mp.mpf(re.search(r"^  converged; Delta ([0-9.]+)", read("jump/jump.log"), re.M).group(1))
blocks = []
for b in re.split(r"^(?=release_ls from )", read("rls/rls.log") + read("rls13/rls.log"), flags=re.M):
    m = re.match(r"release_ls from .*?, Delta ([0-9.]+),", b)
    if not m:
        continue
    h = int(re.search(r"h(\d+) outer", b).group(1))
    jac = re.search(r"\((\w\w) Jacobian\)", b).group(1)
    tf = re.findall(r"target \|F\| (?:\S+ -> )?([0-9.e+-]+),", b)
    outers = len(set(re.findall(r"h\d+ outer (\d+) \(", b)))
    blocks.append(dict(h=h, start=mp.mpf(m.group(1)), jac=jac, F=tf[-1] if tf else "-", outers=outers,
                       released=": released" in b))
verdict = re.search(r"^  (?:pass|FAIL)  Delta in \S+: (\S+)", log, re.M)
after = [blocks[i + 1]["start"] for i in range(len(blocks) - 1)]
after.append(mp.mpf(verdict.group(1)) if verdict else None)
minutes = lambda a, b: f"{(t[b] - t[a]).total_seconds() / 60:.1f}" if t[a] and t[b] else "-"
print(f"{'stage':6} {'Delta':>28} {'change':>12} {'target |F|':>11} {'Jac':>4} {'outers':>6} {'min':>6}")
print(f"{'held':6} {mp.nstr(held, 24):>28} {'-':>12} {'-':>11} {'-':>4} {'-':>6} {minutes('start', 'held'):>6}")
prev, last = held, "gate"
for b, d in zip(blocks, after):
    name = f"h{b['h']}"
    if d is None or not b["released"]:
        print(f"{name:6} not finished")
        break
    print(f"{name:6} {mp.nstr(d, 24):>28} {mp.nstr(d - prev, 3):>12} {b['F']:>11} {b['jac']:>4} {b['outers']:>6} "
          f"{minutes(last, name):>6}")
    prev, last = d, name
if verdict:
    d = mp.mpf(verdict.group(1))
    print(f"\ntotal wall {minutes('start', 'end')} min")
    print(f"Delta to 20 digits: {mp.nstr(d, 20)}")
    print(f"Delta - held: {mp.nstr(d - held, 4)}")
    print(f"Delta - 1.504463998 (4-point extrapolation in 1/(D-2)): {mp.nstr(d - mp.mpf('1.504463998'), 3)}")
    print(f"Delta - 1.504464141 (3-point): {mp.nstr(d - mp.mpf('1.504464141'), 3)}")
    print(f"Delta - 1.504464 (forecast, within 2e-6): {mp.nstr(d - mp.mpf('1.504464'), 3)}: "
          f"{'held' if abs(d - mp.mpf('1.504464')) <= mp.mpf('2e-6') else 'MISSED'}")
    print("\n" + "\n".join(x for x in log.splitlines() if re.match(r"  (pass|FAIL)  |VERDICT", x)))
