"""#1129: the cost gate for an unfrozen Newton run from G2 (raw README, "The cost gate for an unfrozen Newton run from
G2", criteria written before the numbers were assembled). Existing logs only; nothing is run.

    cost_gate.py --raw=RAW_CLONE [--rev=0e540ff6]

Factored step (this Mac): the smallest logged fresh J_A0 in 8, 4 and 2 parts plus the smallest logged F.
Regular steps (mm5): the D 1000 record's od release outer steps (field s), D 1291's jump dd steps and h13 qd outer
steps; the regular full solve is D 1291's wall time (run.log start to end).
Gate: cheaper iff the 8-part step < the largest regular step; decided only if the ratio is outside [1/2, 2].
Reported: two steps' total (the fewest from G2's Delta error to 1e-25 if the error squares each step) against
D 1291's wall time. Control: the 2-part step must come out cheaper.
Exit 0 iff every parse check passes and the control comes out cheaper; the verdict is printed.
"""
import json
import math
import re
import subprocess
import sys
from datetime import datetime

OPT = {a.split("=", 1)[0][2:]: a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--") and "=" in a}
RAW, REV = OPT.get("raw", ""), OPT.get("rev", "0e540ff6")
BAR = 1e-25
D1000 = "I1098-mac-a/ladder_records/D1000/"
D1291 = "I1098-mm5/ladder/D1291/"


def show(path):
    return subprocess.run(["git", "-C", RAW, "show", f"{REV}:{path}"], check=True, capture_output=True,
                          text=True).stdout


def need(name, xs, n):
    ok = len(xs) == n
    print(f"parse {name}: {len(xs)} values (expected {n}): {'PASS' if ok else 'FAIL'}; {xs}", flush=True)
    return ok


def main():
    ok = True
    loc = {k: open(k).read() for k in ("held/ctl_c31_h1e-17.log", "held/held_h1e-17.log", "basin/kfull_D1000.log",
                                       "basin/jtime_D1000_ks1517.log", "realstart/fit_G2.log")}
    j8 = [float(x) for x in re.findall(r"jacobian_s \(full, ks 1517 a 8\.0\): ([0-9.]+) s; 8 parts",
                                       loc["basin/kfull_D1000.log"])]
    j4 = [float(x) for k in ("held/ctl_c31_h1e-17.log", "held/held_h1e-17.log")
          for x in re.findall(r"J \(4 parts\) ([0-9.]+) s", loc[k])]
    j2 = [float(x) for x in re.findall(r"J \(2 parts\) ([0-9.]+) s", loc["held/ctl_c31_h1e-17.log"])]
    j2 += [float(x) for x in re.findall(r"jacobian_s with 2 parts: ([0-9.]+) s", loc["basin/jtime_D1000_ks1517.log"])]
    fs = [float(x) for k in ("held/ctl_c31_h1e-17.log", "held/held_h1e-17.log")
          for x in re.findall(r", F ([0-9.]+) s;", loc[k])]
    fs += [float(x) for x in re.findall(r"residual_s od: ([0-9.]+) s", loc["basin/jtime_D1000_ks1517.log"])]
    ok &= need("8-part J", j8, 1)
    ok &= len(j4) >= 3 and len(j2) >= 3 and len(fs) >= 3
    print(f"parse 4-part J {j4}, 2-part J {j2}, F {fs}: {'PASS' if len(j4) >= 3 and len(j2) >= 3 and len(fs) >= 3 else 'FAIL'}",
          flush=True)
    m = re.search(r"Delta ([0-9.e+-]+)\s*$", loc["realstart/fit_G2.log"].split("against the D 1000 record")[1]
                  .splitlines()[0])
    e0 = float(m.group(1))
    f = min(fs)
    step = {8: min(j8) + f, 4: min(j4) + f, 2: min(j2) + f}

    rel = []
    for nm in ("m48_6_release_ls.jsonl", "tail6_release_ls.jsonl", "tail6b_release_ls.jsonl"):
        rel += [json.loads(ln)["s"] for ln in show(D1000 + nm).splitlines() if '"s"' in ln]
    jump = [float(x) for x in re.findall(r"it \d+: .*?, ([0-9.]+) s \(J and solves", show(D1291 + "jump/jump.log"))]
    h13 = [float(x) for x in re.findall(r"^  h\d+ outer \d+: .*lam .*\(([0-9.]+) s\)\s*$", show(D1291 + "rls13/rls.log"),
                                       re.M)]
    ok &= need("D 1000 release steps", rel, 5)
    ok &= need("D 1291 jump dd steps", jump, 3)
    ok &= need("D 1291 h13 qd outer steps", h13, 3)
    run = show(D1291 + "run.log")
    t = [datetime.strptime(re.search(rf"^{k} (\S+ \S+) UTC", run, re.M).group(1), "%Y-%m-%d %H:%M:%S")
         for k in ("start", "end")]
    wall = (t[1] - t[0]).total_seconds()
    print(f"D 1291 regular solve: {t[0]} to {t[1]} UTC, {wall:.0f} s", flush=True)
    regs = rel + jump + h13
    big = max(regs)
    print(f"regular steps (mm5): D 1000 od release {rel} s; D 1291 jump dd {jump} s; D 1291 h13 qd {h13} s; "
          f"largest {big} s", flush=True)
    print(f"factored step (this Mac, smallest logged J + smallest logged F {f} s): 8 parts {step[8]:.1f} s, "
          f"4 parts {step[4]:.1f} s, 2 parts {step[2]:.1f} s", flush=True)

    r8 = step[8] / big
    cheaper = step[8] < big
    decided = not (0.5 <= r8 <= 2)
    print(f"GATE: 8-part step / largest regular step = {r8:.2f}: {'CHEAPER' if cheaper else 'NOT CHEAPER'}"
          f"{'' if decided else ' (ratio inside [1/2, 2]: undecided, t5 decides)'}", flush=True)
    for p in (4, 2):
        print(f"  for reference, {p}-part step / largest regular step = {step[p] / big:.2f}", flush=True)
    n = 0
    while e0 ** (2 ** n) > BAR:
        n += 1
    print(f"reported: G2's Delta error {e0:.3g} needs {n} steps to {BAR:g} if the error squares each step; "
          f"{n} x 8-part step = {n * step[8]:.0f} s against D 1291's wall {wall:.0f} s (ratio {n * step[8] / wall:.2f}); "
          f"{n} x 4-part step = {n * step[4]:.0f} s (ratio {n * step[4] / wall:.2f}, but 4 parts floored at 3.045e-23 "
          f"from 1e-17)", flush=True)
    ctl = step[2] < big
    print(f"control: 2-part step {step[2]:.1f} s against the largest regular step {big} s: "
          f"{'cheaper (comparator can pass)' if ctl else 'NOT cheaper: control did not come out as expected'}", flush=True)
    ok &= ctl
    print(f"cost_gate: {'parse checks PASS, control as expected' if ok else 'a check or the control is wrong'}; "
          f"rc {0 if ok else 1}; {datetime.utcnow():%Y-%m-%d %H:%M:%S}", flush=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
