#!/usr/bin/env python3
"""The one-step class among the quad-double rows of hp/data/delta_all.csv (t5's rule, #1176): a row whose stored Delta is a
one-step Newton value, with dz above 1e-12 at the stored step or no |F| recorded after it, as D 72.0, 72.4 and 73.1
(T84-mac pinned7_dz). Every other row must come from a record with conv and |F| <= 1e-50.

    python3 -I onestep_survey.py DELTA_ALL.csv DELTA_QD.csv RAWTREE     lists the class; exits 1 when a row has no source record
    python3 -I onestep_survey.py --selftest                             controls on synthetic records

qd rows: the record named by data/delta_qd.csv's source column (file:state), converged records of that state at that D.
Rows with Delta_q2 and kind pinned: the T84-mac *_fullcorr.jsonl record named by the row's source (F_full before the step, dz,
no |F| after).
"""
import csv
import glob
import json
import os
import sys

BAR_F, BAR_DZ = 1e-50, 1e-12


def classify(rec):
    """('one-step', why) or ('converged', why) for a record"""
    if "correction_q" in rec:
        return "one-step", f"no |F| after the step; dz {rec['dz']:.1e} at it" + ("" if rec["dz"] > BAR_DZ else " (below 1e-12)")
    conv = rec["conv"] if "conv" in rec else rec.get("ok")     # T81's records say ok
    if conv and rec.get("F", 1) <= BAR_F:
        return "converged", f"conv, |F| {rec['F']:.1e}, {rec.get('steps', '?')} steps"
    return "one-step", f"conv {conv}, |F| {rec.get('F')}"


def load(path):
    return [json.loads(x) for x in open(path) if x.strip()]


def survey(delta_all, delta_qd, raw):
    qd = {r["D"]: r for r in csv.DictReader(open(delta_qd))}
    out, bad = [], 0
    for r in csv.DictReader(open(delta_all)):
        if r["kind"] == "qd":
            f, _, st = qd[r["D"]]["source"].partition(":")
            cands = [x for x in load(os.path.join(raw, f)) if (x.get("state") == st or not st or "state" not in x or "mode" not in x) and abs(x["D"] - float(r["D"])) < 1e-6
                     and x.get("mode", "full") == "full" and not x.get("mutate")]
            good = [x for x in cands if classify(x)[0] == "converged"]
            if not good:
                bad += 1
                out.append((r["D"], r["kind"], "NO RECORD", f"{len(cands)} candidates for {st} in {f}"))
                continue
            out.append((r["D"], r["kind"], *classify(min(good, key=lambda x: x["F"]))))
        elif r["kind"] == "pinned" and r["Delta_q2"]:
            f, _, d = r["source"].partition(":D")
            rec = next(x for x in load(os.path.join(raw, f)) if repr(x["D"]) == repr(float(d)))
            out.append((r["D"], r["kind"], *classify(rec), r["err_kind"], rec["F_full"], rec["dz"]))
    return out, bad


def selftest():
    one = {"correction_q": [0.0], "dz": 4e-9, "F_full": 3e-32}
    one_small = {"correction_q": [0.0], "dz": 1e-14, "F_full": 3e-32}
    ok = {"conv": True, "F": 5e-54, "steps": 5}
    stalled = {"conv": False, "F": 2.7e-19, "steps": 6}
    loose = {"conv": True, "F": 1e-40, "steps": 5}
    t81 = {"ok": True, "F": 2e-53, "steps": 5}
    c = [classify(one)[0] == "one-step", classify(one_small)[0] == "one-step", classify(ok)[0] == "converged",
         classify(stalled)[0] == "one-step", classify(loose)[0] == "one-step", classify(t81)[0] == "converged",
         classify(dict(t81, ok=False))[0] == "one-step"]
    print(f"controls: one-step record {c[0]}; one-step with dz 1e-14 (no |F| after) {c[1]}; converged {c[2]}; stalled {c[3]};"
          f" conv with |F| 1e-40 {c[4]}; T81 ok record {c[5]}, not ok {c[6]}")
    return 0 if all(c) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    rows, bad = survey(*a[:3])
    n1 = [x for x in rows if x[2] == "one-step"]
    print(f"{len(rows)} qd-valued rows: {len(rows) - len(n1) - bad} converged, {len(n1)} one-step, {bad} without a record")
    for x in rows:
        if x[2] != "converged":
            print("  ", *x)
    sys.exit(1 if bad else 0)
