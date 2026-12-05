#!/usr/bin/env python3
"""Grade a below250 pilot against the bars the desk wrote before the run (desk_below250.json).

    python3 -I grade_below250.py PILOT JOBDIR RECORD [--desk=FILE] [--mutate=delta|F|rc|gate]     PILOT: 1, 2 or 3
        FILE is the desk json whose plan has the pilot (default desk_below250.json: pilots 1 to 3 as written before P1's run;
        desk_below250_p2.json: pilots 2 and 3 with P1's solve in the pool and B3_bar 1e-19)
    python3 -I grade_below250.py --selftest                                       planted records: each bar fires on its fault
    python3 -I grade_below250.py --stored RAW                                     B2d's ratio at the stored M 48 solves

RECORD is JOBDIR's record.jsonl (tools/make_records.sh). Bars:
  B1   |Delta - chain_fit row| <= the row's err (a fit spread over fit choices, not a bound)
  B1s  |Delta - series| <= the desk's B1s bar (the series is an estimator from the stored direct solves)
  B2a  final F, od precision, <= 1e-48          B2b  k* stage rc 0         B2c  ks gate's last change <= 1e-64
  B2d  err_xcheck_M / err_sum >= 0.5: the M cross-check is at least half of err_sum, as in the six stored M 48 solves
       (0.70 to 0.99, `--stored RAW`); a lower share means another term (err_tail, err_resid, ...) has outgrown it.
       Replaces step3_plan.md 4's err_xcheck_M <= err_sum, which cannot fail: err_sum contains err_xcheck_M (t5, 12-05).
  B3   err_sum <= the plan's B3_bar, 3e-20 if it has none (the first desk: the largest of the stored solves was 1.4e-20; P1's is
       2.6e-20; the p2 desk's bar is 1e-19, 4 x P1's, since err_xcheck_M scatters from 1.4e-21 to 2.5e-20 with no trend in D)
  G    the recorded guess within 10 x its predicted distance (stage_watch.py's rule), from jump.log
Exit 1 if a bar fails; every row is printed."""
import json
import os
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 60
HERE = os.path.dirname(os.path.abspath(__file__))


def grade(plan, rec, job):
    out = []
    D = Decimal(rec["Delta"])
    row, ser = Decimal(plan["row_Delta"]), Decimal(plan["series5"])
    e = abs(D - row)
    out.append(("B1", e <= Decimal(repr(plan["B1_bar"])), f"|direct - row| {float(e):.3e} vs err {plan['B1_bar']:.1e} ({float(e) / plan['B1_bar']:.2f} of it)"))
    s = abs(D - ser)
    out.append(("B1s", s <= Decimal(repr(plan["B1s_bar"])), f"|direct - series| {float(s):.3e} vs {plan['B1s_bar']:.2e}"))
    out.append(("B2a", rec.get("F_check_precision") == "od" and float(rec["F_final"]) <= 1e-48, f"F_final {float(rec['F_final']):.3e} ({rec.get('F_check_precision')})"))
    run = [l for l in open(f"{job}/run.log")] if os.path.exists(f"{job}/run.log") else []
    k = next((l for l in run if l.startswith("kstar rc ")), "")
    out.append(("B2b", k.startswith("kstar rc 0"), k.strip() or "no kstar line"))
    gl = [l for l in open(f"{job}/jump/ks_gate.log")] if os.path.exists(f"{job}/jump/ks_gate.log") else []
    g = [float(m.group(1)) for l in gl if (m := re.search(r"octo-double residual change (\S+) \(bar", l))]
    ok = bool(g) and g[-1] <= 1e-64 and any(l.startswith("gate ks ") for l in gl)
    out.append(("B2c", ok, f"gate's last change {g[-1]:.2e}" if g else "no gate line"))
    share = float(rec["err_xcheck_M"]) / float(rec["err_sum"])
    out.append(("B2d", share >= 0.5, f"err_xcheck_M {float(rec['err_xcheck_M']):.2e} / err_sum {float(rec['err_sum']):.2e} = {share:.3f} (bar >= 0.5)"))
    b3 = plan.get("B3_bar", 3e-20)
    out.append(("B3", float(rec["err_sum"]) <= b3, f"err_sum {float(rec['err_sum']):.2e} vs {b3:.0e}"))
    jl = open(f"{job}/jump/jump.log").read().splitlines() if os.path.exists(f"{job}/jump/jump.log") else []
    ms = next((re.match(r"\s+start: max \|F\| \S+, Delta (\S+)", l) for l in jl if "start: max" in l), None)
    mc = next((re.match(r"\s+converged; Delta ([0-9.]+);", l) for l in jl if l.lstrip().startswith("converged;")), None)
    if ms and mc:
        dist = abs(Decimal(ms.group(1)) - Decimal(mc.group(1)))
        lim = Decimal(repr(plan["limit10"]))
        out.append(("G", dist <= lim, f"guess distance {float(dist):.4e} = {float(dist) / abs(plan['dist_vs_row']):.2f} x the predicted {abs(plan['dist_vs_row']):.3e}, limit {plan['limit10']:.3e}"))
    else:
        out.append(("G", False, "no start or converged line"))
    return out


def show(rows):
    for n, ok, t in rows:
        print(f"{'ok  ' if ok else 'FAIL'} {n}: {t}")
    return [n for n, ok, _ in rows if not ok]


def selftest():
    import tempfile
    plan = {"row_Delta": "1.6856769201123420724756188033", "series5": "1.685676920135983207534645", "B1_bar": 4.0e-11,
            "B1s_bar": 7.05e-15, "limit10": 4.28e-9, "dist_vs_row": -4.28e-10}
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(f"{d}/jump")
        open(f"{d}/run.log", "w").write("kstar rc 0 13:00:00\n")
        open(f"{d}/jump/ks_gate.log", "w").write("ks 700 -> 800: octo-double residual change 1.1e-62 (bar 1e-64)\n"
                                                 "ks 800 -> 900: octo-double residual change 6.7e-71 (bar 1e-64)\ngate ks 800\n")
        open(f"{d}/jump/jump.log", "w").write("  start: max |F| 1.4e-8, Delta 1.6856769196843907708799510000\n"
                                              "  converged; Delta 1.6856769201123420724756188033; saved x\n")
        good = {"Delta": "1.685676920135983207534650", "F_final": 2e-58, "F_check_precision": "od", "err_xcheck_M": 6e-21, "err_sum": 9e-21}
        cases = [("good record", good, set()),
                 ("planted: Delta 1e-10 off", {**good, "Delta": "1.6856769202359832075346"}, {"B1", "B1s"}),
                 ("planted: Delta 1e-14 off the series, inside the row", {**good, "Delta": "1.685676920145983207534650"}, {"B1s"}),
                 ("planted: F_final 1e-40", {**good, "F_final": 1e-40}, {"B2a"}),
                 ("planted: F_final in qd", {**good, "F_check_precision": "qd"}, {"B2a"}),
                 ("planted: xcheck share 0.11", {**good, "err_xcheck_M": 1e-21}, {"B2d"}),
                 ("planted: xcheck share 0.49", {**good, "err_xcheck_M": 4.4e-21}, {"B2d"}),
                 ("planted: err_sum 5e-20, share 0.8", {**good, "err_sum": 5e-20, "err_xcheck_M": 4e-20}, {"B3"})]
        bad = 0
        for name, rec, want, pl in (
                ("B3_bar 1e-19: err_sum 8e-20 passes", {**good, "err_sum": 8e-20, "err_xcheck_M": 6e-20}, set(), {**plan, "B3_bar": 1e-19}),
                ("B3_bar 1e-19: err_sum 2e-19 fails", {**good, "err_sum": 2e-19, "err_xcheck_M": 1.5e-19}, {"B3"}, {**plan, "B3_bar": 1e-19})):
            got = {n for n, ok, _ in grade(pl, rec, d) if not ok}
            ok = got == want
            bad += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name}: failed {sorted(got) or 'none'}")
        for name, rec, want in cases:
            got = {n for n, ok, _ in grade(plan, rec, d) if not ok}
            ok = got == want
            bad += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name}: failed {sorted(got) or 'none'}")
        for name, patch, want in (("planted: k* rc 1", ("run.log", "kstar rc 1 13:00:00\n"), "B2b"),
                                  ("planted: gate change 1e-60", ("jump/ks_gate.log", "ks 800 -> 900: octo-double residual change 1e-60 (bar 1e-64)\ngate ks 800\n"), "B2c"),
                                  ("planted: guess 11 x", ("jump/jump.log", "  start: max |F| 1.4e-8, Delta 1.6856769248\n  converged; Delta 1.6856769201123420724756188033; saved x\n"), "G")):
            old = open(f"{d}/{patch[0]}").read()
            open(f"{d}/{patch[0]}", "w").write(patch[1])
            got = {n for n, ok, _ in grade(plan, good, d) if not ok}
            open(f"{d}/{patch[0]}", "w").write(old)
            ok = got == {want}
            bad += not ok
            print(f"{'ok  ' if ok else 'FAIL'} {name}: failed {sorted(got) or 'none'}")
    n = len(cases) + 5
    print(f"selftest: {n - bad} of {n} ok")
    return 1 if bad else 0


if sys.argv[1:] == ["--selftest"]:
    sys.exit(selftest())
if sys.argv[1:2] == ["--stored"]:
    for name in ("I1177-win2/pilot253/D253.06821491606533", "I1177-mm5/D255.05502977642467", "I1177-mm5/D258.06797467813294",
                 "I1177-win2/rerun/D259.0", "I1177-mm5/D259.89943950473935", "I1087-mm5/D263"):
        r = json.loads([l for l in open(f"{sys.argv[2]}/{name}/record.jsonl") if l.strip()][-1])
        print(f"{name}: err_xcheck_M {float(r['err_xcheck_M']):.4e} err_sum {float(r['err_sum']):.4e} share {float(r['err_xcheck_M']) / float(r['err_sum']):.3f}")
    sys.exit(0)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
pilot, job, recpath = int(args[0]), args[1], args[2]
mut = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutate=")), "")
desk = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--desk=")), "desk_below250.json")
plan = next(p for p in json.load(open(f"{HERE}/{desk}"))["plan"] if p["pilot"] == pilot)
rec = json.loads([l for l in open(recpath) if l.strip()][-1])
if mut == "delta":
    rec["Delta"] = str(Decimal(rec["Delta"]) + Decimal("1e-10"))
elif mut == "F":
    rec["F_final"] = 1e-40
bad = show(grade(plan, rec, job))
print("failed: " + (", ".join(bad) or "none"))
sys.exit(1 if bad else 0)
