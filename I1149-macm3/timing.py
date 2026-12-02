"""Timing of the D 6.75 M 64 relayout runs (#1149) from their logs' line timestamps (job.sh, job2.sh, job3.sh).

Each log line carries the wall-clock time it was written (perl Time::HiRes, ms). Per run:
  setup   = first line (the solver is made and the start |F| printed) - process start;
  step k  = line of dn k - line of dn k-1 (step 0 from the first line); dn 4 is the convergence evaluation;
  wall    = process end - process start.
Round 1 is old, new1, new2 (in that order); round 2 is old2, new3, new4, old3 (ABBA, cancelling a linear drift);
round 3 is r3new1, r3old1, r3new2, r3old2, r3new3, r3old3, each after a 300 s rest (the round of record).
Signed % is (new - old) / old, so a negative value is a gain. Noise is |new1 - new2| / old (the issue's rule: a change
below twice the noise is "no measurable change").
Usage: python3 timing.py DIR   (the folder holding the <tag>_m64_D6.7500.log files)
"""
import os
import re
import sys

DN = re.compile(r"^(\d+\.\d+)\s+dn (\d+)[ :]")
WALL = re.compile(r"^wall ([\d.]+) s, process start ([\d.]+), end ([\d.]+)")


def parse(path):
    first, steps, wall = None, {}, None
    for line in open(path):
        m = WALL.match(line)
        if m:
            wall = (float(m.group(1)), float(m.group(2)), float(m.group(3)))
            continue
        m = DN.match(line)
        if m:
            steps[int(m.group(2))] = float(m.group(1))
        elif first is None and re.match(r"^\d+\.\d+ ", line):
            first = float(line.split()[0])
    t, prev = [], first
    for k in sorted(steps):
        t.append(steps[k] - prev)
        prev = steps[k]
    return dict(setup=first - wall[1], steps=t, wall=wall[0], end_tail=wall[2] - prev)


def pct(new, old):
    return 100.0 * (new - old) / old


def main(d):
    tags = [t for t in ("old", "new1", "new2", "old2", "new3", "new4", "old3", "r3new1", "r3old1", "r3new2", "r3old2",
                        "r3new3", "r3old3")
            if os.path.exists(os.path.join(d, f"{t}_m64_D6.7500.log"))]
    r = {t: parse(os.path.join(d, f"{t}_m64_D6.7500.log")) for t in tags}
    ns = max(len(r[t]["steps"]) for t in tags)
    print("| run | setup s | " + " | ".join(f"dn {k} s" for k in range(ns)) + " | mean step s | wall s |")
    print("|---|---|" + "---|" * ns + "---|---|")
    for t in tags:
        s = r[t]["steps"]
        print(f"| {t} | {r[t]['setup']:.2f} | " + " | ".join(f"{x:.2f}" for x in s) +
              f" | {sum(s) / len(s):.2f} | {r[t]['wall']:.2f} |")
    ms = {t: sum(r[t]["steps"]) / len(r[t]["steps"]) for t in tags}
    w = {t: r[t]["wall"] for t in tags}
    print("\nRound 1 (old, new1, new2):")
    for name, v in (("mean step", ms), ("wall", w)):
        nm = (v["new1"] + v["new2"]) / 2
        noise = abs(v["new1"] - v["new2"]) / v["old"] * 100
        g = pct(nm, v["old"])
        verdict = "no measurable change" if abs(g) < 2 * noise else ("new faster" if g < 0 else "new slower")
        print(f"  {name}: old {v['old']:.3f} s, new {v['new1']:.3f} and {v['new2']:.3f} s; new vs old {g:+.1f}%, "
              f"noise {noise:.1f}%, 2x noise {2 * noise:.1f}%: {verdict}")
    if all(t in r for t in ("old2", "new3", "new4", "old3")):
        print("\nRound 2 (ABBA: old2, new3, new4, old3):")
        for name, v in (("mean step", ms), ("wall", w)):
            om = (v["old2"] + v["old3"]) / 2
            nm = (v["new3"] + v["new4"]) / 2
            noise = max(abs(v["new3"] - v["new4"]), abs(v["old2"] - v["old3"])) / om * 100
            g = pct(nm, om)
            verdict = "no measurable change" if abs(g) < 2 * noise else ("new faster" if g < 0 else "new slower")
            print(f"  {name}: old {v['old2']:.3f} and {v['old3']:.3f} s, new {v['new3']:.3f} and {v['new4']:.3f} s; "
                  f"new vs old {g:+.1f}%, noise (larger same-build spread) {noise:.1f}%: {verdict}")
        olds = [v for t, v in ms.items() if t.startswith("old")]
        news = [v for t, v in ms.items() if t.startswith("new")]
        print(f"\nRounds 1 and 2, mean step: old {min(olds):.3f} to {max(olds):.3f} s ({len(olds)} runs), "
              f"new {min(news):.3f} to {max(news):.3f} s ({len(news)} runs)")
    r3 = ["r3new1", "r3old1", "r3new2", "r3old2", "r3new3", "r3old3"]
    if all(t in r for t in r3):
        print("\nRound 3 (new, old alternating, 300 s rest before each), the round of record:")
        for name, v in (("mean step", ms), ("wall", w)):
            o = [v[t] for t in r3 if "old" in t]
            n = [v[t] for t in r3 if "new" in t]
            om, nm = sum(o) / 3, sum(n) / 3
            noise = max(max(o) - min(o), max(n) - min(n)) / om * 100
            g = pct(nm, om)
            verdict = "no measurable change" if abs(g) < 2 * noise else ("new faster" if g < 0 else "new slower")
            print(f"  {name}: old " + ", ".join(f"{x:.3f}" for x in o) + " s; new " + ", ".join(f"{x:.3f}" for x in n) +
                  f" s; means {om:.3f} and {nm:.3f} s; new vs old {g:+.1f}%, noise (larger same-build range / old mean) "
                  f"{noise:.1f}%, 2x noise {2 * noise:.1f}%: {verdict}")
            print("    adjacent pairs (new_k vs old_k): " + ", ".join(f"{pct(v[f'r3new{k}'], v[f'r3old{k}']):+.1f}%"
                                                                   for k in (1, 2, 3)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
