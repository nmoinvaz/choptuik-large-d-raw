#!/usr/bin/env python3
"""#1301's bars on a bench folder: python3 decide_prab.py DIR, or --selftest.

DIR holds bench_step.py's NAME.json for runs ARM_1 and ARM_2 of every arm (M is the reference) and compare_all.log.
Bars, fixed in #1301 before the runs:
  validity: an arm's two calls within 2% of their mean, else INCONCLUSIVE (M's failing makes every arm inconclusive);
  bits: compare_all.log ends with "compare_all exit 0" (every step equal to the first run's, the control fired);
  K, L: t = mean(arm) / mean(M); t <= 0.97 GAIN, t >= 1.00 NO GAIN, between SMALL;
  S: t <= 1.02 PASS (no slowdown), else SLOWDOWN.
Exit 0 when every arm has a verdict and the bits pass, 2 when a bar of validity or bits fails, 1 when a run is missing.
"""
import json
import os
import shutil
import sys
import tempfile

SPEED = ("K", "L")


def times(d):
    t = {}
    for f in sorted(os.listdir(d)):
        if f.endswith(".json") and "_" in f:
            arm, rep = f[:-5].rsplit("_", 1)
            if rep in ("1", "2") and len(arm) == 1:
                with open(os.path.join(d, f)) as h:
                    t.setdefault(arm, {})[rep] = float(json.load(h)["t_call"])
    return t


def bits_ok(d):
    p = os.path.join(d, "compare_all.log")
    if not os.path.exists(p):
        return None
    with open(p) as h:
        return "compare_all exit 0" in h.read().strip().splitlines()[-1]


def decide(d):
    t = times(d)
    rows, rc = [], 0
    if "M" not in t:
        print("MISSING: no M runs")
        return 1
    for arm in t:
        if set(t[arm]) != {"1", "2"}:
            print(f"MISSING: arm {arm} has runs {sorted(t[arm])}")
            return 1
    mean = {a: (v["1"] + v["2"]) / 2 for a, v in t.items()}
    spread = {a: abs(v["1"] - v["2"]) / mean[a] for a, v in t.items()}
    m_ok = spread["M"] <= 0.02
    print(f"{'arm':4} {'run 1 (s)':>10} {'run 2 (s)':>10} {'mean (s)':>10} {'spread':>7} {'time vs M':>10}  verdict")
    for a in ["M"] + sorted(x for x in t if x != "M"):
        r = mean[a] / mean["M"]
        valid = spread[a] <= 0.02 and m_ok
        if a == "M":
            v = "reference" if m_ok else "INCONCLUSIVE (M's spread over 2%)"
        elif not valid:
            v = "INCONCLUSIVE (spread over 2%)"
        elif a in SPEED:
            v = "GAIN" if r <= 0.97 else ("NO GAIN" if r >= 1.00 else "SMALL")
        else:
            v = "PASS (no slowdown)" if r <= 1.02 else "SLOWDOWN"
        if not valid:
            rc = 2
        print(f"{a:4} {t[a]['1']:10.1f} {t[a]['2']:10.1f} {mean[a]:10.1f} {100 * spread[a]:6.2f}% {100 * (r - 1):+9.1f}%  {v}")
    b = bits_ok(d)
    print("bits:", "PASS" if b else ("FAIL" if b is False else "MISSING (no compare_all.log)"))
    if not b:
        rc = 2
    return rc


def selftest():
    def make(d, tt, bits=True):
        for name, s in tt.items():
            with open(os.path.join(d, name + ".json"), "w") as h:
                json.dump({"t_call": s}, h)
        with open(os.path.join(d, "compare_all.log"), "w") as h:
            h.write(f"compare_all exit {0 if bits else 1} (must be 0)\n")

    base = {"M_1": 2000.0, "M_2": 2010.0}
    cases = [  # name, runs, bits, expected exit, text that must appear
        ("gain", {**base, "K_1": 1900.0, "K_2": 1905.0}, True, 0, "GAIN"),
        ("no gain", {**base, "L_1": 2030.0, "L_2": 2025.0}, True, 0, "NO GAIN"),
        ("small", {**base, "K_1": 1960.0, "K_2": 1965.0}, True, 0, "SMALL"),
        ("slowdown", {**base, "S_1": 2080.0, "S_2": 2090.0}, True, 0, "SLOWDOWN"),
        ("spread", {**base, "K_1": 1900.0, "K_2": 1960.0}, True, 2, "INCONCLUSIVE"),
        ("bits", {**base, "K_1": 1900.0, "K_2": 1905.0}, False, 2, "bits: FAIL"),
        ("missing", {**base, "K_1": 1900.0}, True, 1, "MISSING"),
    ]
    bad = 0
    for name, tt, bits, want_rc, want in cases:
        d = tempfile.mkdtemp()
        make(d, tt, bits)
        out = os.path.join(d, "out.txt")
        so = sys.stdout
        with open(out, "w") as h:
            sys.stdout = h
            rc = decide(d)
        sys.stdout = so
        with open(out) as h:
            text = h.read()
        ok = rc == want_rc and want in text and (want != "GAIN" or "NO GAIN" not in text)
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: exit {rc} (want {want_rc}), '{want}' {'found' if want in text else 'missing'}")
        shutil.rmtree(d)
    print(f"selftest: {len(cases) - bad} of {len(cases)} planted cases read as planted")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(selftest() if sys.argv[1:] == ["--selftest"] else decide(sys.argv[1]))
