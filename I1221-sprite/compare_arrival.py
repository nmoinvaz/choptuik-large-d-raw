#!/usr/bin/env python3
"""#1221: compare an arrived full solve's T(D) with the frozen prediction (predictions_1221.json, sha256 in REPORT.md).

    ~/venv/bin/python -I compare_arrival.py PREDICTIONS.json RECORD_DIR D_KEY [--scale=1.0]
    ~/venv/bin/python -I compare_arrival.py --selftest RAW
RECORD_DIR holds record.jsonl, rls13/release_ls.jsonl and tail/release_ls.jsonl of the new solve (as under I1177-win2/below216/D196.0).
Prints |T - T_pred|, that over 0.1 E (pass if < 1), over the planted bar u, and over the record's err_sum. rc 1 if the 0.1 E rule fails.
--scale multiplies the arrived T (the control: 1.05 must fail at D 196's selftest).
"""
import json
import os
import sys
import tempfile
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80


def fr(s):
    return Fraction(Decimal(s))


def lines(p):
    return [json.loads(x) for x in open(p) if x.strip()]


def T_of(d):
    rec = lines(os.path.join(d, "record.jsonl"))[-1]
    acc13 = [r for r in lines(os.path.join(d, "rls13", "release_ls.jsonl")) if r.get("accepted") and r.get("harm") == 13 and "Delta" in r]
    return float((fr(rec["Delta"]) - fr(acc13[-1]["Delta"])) * Fraction(10) ** 16) * 1e-16, rec


def compare(pred_json, d, key, scale=1.0):
    P = json.load(open(pred_json))["predictions"][key]
    T, rec = T_of(d)
    T *= scale
    miss = abs(T - P["T_pred"])
    out = dict(D=key, D_str=rec["D_str"], T_arrived=T, T_pred=P["T_pred"], miss=miss, E=P["E"], miss_over_0p1E=miss / (0.1 * P["E"]),
               miss_over_u=miss / P["bar_u"], miss_over_err_sum=miss / rec["err_sum"], err_sum=rec["err_sum"],
               in_subset_spread=bool(P["spread_over_data_subsets"][0] - 1e-30 <= T <= P["spread_over_data_subsets"][1] + 1e-30),
               passes_0p1E=bool(miss < 0.1 * P["E"]))
    return out


if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        raw = sys.argv[2]
        here = os.path.dirname(os.path.abspath(__file__))
        real = json.load(open(os.path.join(here, "real_1221.json")))
        sc = [s for s in real["scenarios"] if s["name"] == "cell Dc 206 -> 196.0"][0]
        fake = dict(predictions={"196": dict(T_pred=sc["pred"], E=sc["E"], bar_u=sc["u"], spread_over_data_subsets=[sc["pred"], sc["pred"]])})
        tmp = tempfile.mkdtemp(prefix="cmp1221_")
        fp = os.path.join(tmp, "fake_pred.json")
        json.dump(fake, open(fp, "w"))
        d = os.path.join(raw, "I1177-win2", "below216", "D196.0")
        a = compare(fp, d, "196")
        b = compare(fp, d, "196", scale=1.05)
        print("true record:   ", json.dumps(a))
        print("mutated x1.05: ", json.dumps(b))
        ok = a["passes_0p1E"] and not b["passes_0p1E"]
        print("selftest", "PASS" if ok else "FAIL")
        sys.exit(0 if ok else 1)
    pj, d, key = sys.argv[1:4]
    sc = float(dict(a.split("=") for a in sys.argv[4:]).get("--scale", 1.0))
    o = compare(pj, d, key, sc)
    print(json.dumps(o, indent=1))
    sys.exit(0 if o["passes_0p1E"] else 1)
