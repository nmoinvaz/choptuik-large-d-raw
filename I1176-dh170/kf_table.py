#!/usr/bin/env python3
"""B6 and B6b of BAR.md: the freezing cut's effect on Delta from the kfreeze polishes of one start.

    python3 -I kf_table.py [DIR]         table, checks R1 to R4, verdict; exits 1 when a bar or a control fails
    python3 -I kf_table.py --selftest    the verdict must flip on a record planted just under the bar, R1 must fire on a start
                                         that is already converged

Reads rec_kf<K>_D<n>.jsonl (kf13_D68, kf13P_D68, kfn_D68 = no cut) and rec_D70 stands in for P's own kf 13 record at D 70.
Delta is the exact sum of the four parts.
"""
import glob
import re
import json
import os
import sys

import mpmath as mp

mp.mp.dps = 80
HERE = os.path.dirname(os.path.abspath(__file__))
BAR_CUT = mp.mpf("1e-20")
BAR_STOP = mp.mpf("1e-23")
BAR_R3 = mp.mpf("1e-24")
BAR_R1 = 1e-45
BAR_B0 = 1e-50
BAR_REC = mp.mpf("1e-24")   # B4: a plant is recovered when the polish returns the unplanted Delta to this
KS = [13, 15, 17, 19, 21, 23, 25, -1]


def delta(r):
    return sum((mp.mpf(x) for x in r["Delta_q"]), mp.mpf(0))


def load(d):
    out = {}
    for p in glob.glob(os.path.join(d, "rec_kf*_D*.jsonl")):
        tag = os.path.basename(p)[4:-6]
        out[tag] = json.loads(open(p).readline())
    return out


def key(tag):
    """kf<K>[P|p|q<n>|S]_D<n>[c]: P = kf 13 from P (R3), p = planted 10 err, q = planted 8.1e-20 (q22, q24: 8.1e-22, 8.1e-24),
    S = from the stored state, c = chained from the kf 21 polish; K n = no cut"""
    m = re.fullmatch(r"kf(n|\d+)(P|p|q\d*|S)?_(D\d+)(c?)", tag)
    return m.group(3), -1 if m.group(1) == "n" else int(m.group(1)), (m.group(2) or "") + m.group(4)


def valid(r):
    return bool(r["conv"]) and r["F"] <= BAR_B0


def recovered(r, ref):
    """B8 item 2: a planted polish is recovered iff it is a measurement (B0) and returns the unplanted Delta ref to 1e-24"""
    return valid(r) and abs(delta(r) - ref) <= BAR_REC


def released(r):
    return r["hist"][0]["F"] > BAR_R1


def verdict(s15):
    return "CUT DOMINATES" if abs(s15) > BAR_CUT else "below the bar"


def table(recs, D, base):
    rows = {}
    for tag, r in recs.items():
        d, k, sfx = key(tag)
        if d == D and not sfx:
            rows[k] = r
    return rows


def main(d):
    recs = load(d)
    bad = 0
    for D, base_tag in (("D70", "D70"), ("D68", "kf13_D68"), ("D73", "kf13_D73")):
        base = json.loads(open(os.path.join(d, f"rec_{base_tag}.jsonl")).readline()) if base_tag == "D70" else recs[base_tag]
        rows = table(recs, D, base)
        rows[13] = base
        if D == "D70":
            rows[13] = base  # rec_D70: the polish of S at kf 13, P itself
        d13 = delta(base)
        # a direct run that failed B0 is no measurement: the chained run from the kf 21 polish stands in for it, labeled
        chained = {key(t)[1]: r for t, r in recs.items() if key(t)[0] == D and key(t)[2] == "c"}
        label = {}
        for k in list(rows):
            if not valid(rows[k]) and k in chained and valid(chained[k]):
                rows[k] = chained[k]
                label[k] = "c"
        for k in KS:
            if k in chained and k not in rows and valid(chained[k]):
                rows[k] = chained[k]
                label[k] = "c"
        print(f"\n{D}: kfreeze  conv  steps  plan  seconds   start|F|   Delta - Delta(13)   s(K)=|Delta(K)-Delta(prev)|   cut c(K)=Delta(K)-Delta(no cut)")
        ref = delta(rows[-1]) if -1 in rows and valid(rows[-1]) else None
        prev = None
        s = {}
        for k in KS:
            if k not in rows:
                continue
            r = rows[k]
            dk = delta(r)
            ok = valid(r)
            s[k] = abs(dk - prev) if prev is not None and ok else None
            c = dk - ref if ref is not None and ok else None
            print(f"  {k:>3}{label.get(k, ' ')} {str(r['conv']):5} {r['steps']:3d} {r.get('plan_steps')}  {r['seconds']:5}  {r['hist'][0]['F']:.2e}  "
                  f"{mp.nstr(dk - d13, 6):>14}  {mp.nstr(s[k], 4) if s[k] is not None else '-':>10}  {mp.nstr(c, 4) if c is not None else '-':>12}"
                  + ("" if ok else "   not a measurement (B0: no convergence)"))
            if not ok:
                bad += k != -1 and k <= 21
                continue
            if k != 13 and not released(r) and k not in label:
                print(f"    R1 FAIL at kf {k}: the release left the start converged")
                bad += 1
            prev = dk
        if 15 in rows:
            print(f"  B6: Delta15 - Delta13 = {mp.nstr(delta(rows[15]) - d13, 6)}: {verdict(delta(rows[15]) - d13)}")
        good = [k for k in KS if k in rows and valid(rows[k]) and k >= 15 and k != -1]
        stop_step = next((k for i, k in enumerate(good[:-1]) if all(s[j] <= BAR_STOP for j in good[i + 1:])), None)
        stop_ref = next((k for i, k in enumerate(good) if ref is not None and all(abs(delta(rows[j]) - ref) <= BAR_STOP for j in good[i:])), None)
        print(f"  stops moving at 1e-23: next release moves Delta by <= 1e-23 from K = {stop_step if stop_step is not None else 'none of the listed K'}; "
              f"within 1e-23 of the no-cut Delta from K = {stop_ref if stop_ref is not None else ('none' if ref is not None else 'no no-cut reference')}")
        r4 = [s[k] for k in good if k >= 17 and s.get(k) is not None]
        if any(b >= a for a, b in zip(r4, r4[1:])):
            print("  R4 not met: s(K) does not fall with K from 17")
            bad += 1
        for tag, r in sorted(recs.items()):
            d, k, sfx = key(tag)
            if d == D and sfx == "c":
                dk = delta(r)
                src = "kf 17" if D == "D73" and k == 21 else "kf 21"   # kf 21 from P stalls at D 73 (B8b)
                print(f"  chained kf {k:>3} from the {src} polish: conv {r['conv']} steps {r['steps']} |F| {r['F']:.2e} {r['seconds']} s, "
                      f"Delta - Delta(21) {mp.nstr(dk - delta(rows[21]), 6)}" + ("" if r["conv"] and r["F"] <= BAR_B0 else "   (B0 FAIL: no measurement)"))
            if d == D and sfx == "S":
                dk = delta(r)
                print(f"  kf {k:>3} from the stored state S: conv {r['conv']} steps {r['steps']} |F| {r['F']:.2e} {r['seconds']} s, "
                      f"Delta - Delta(21 from P) {mp.nstr(dk - delta(rows[21]), 4)}" + ("" if r["conv"] and r["F"] <= BAR_B0 else "   (B0 FAIL)"))
            if d == D and (sfx == "p" or sfx.startswith("q")):
                dq = delta(r)
                ref = delta(rows[k]) if k in rows else None
                ok = ref is not None and recovered(r, ref)
                print(f"  planted kf {k} (plant {r['plant']:g}{', 10 err' if sfx == 'p' else ''}): conv {r['conv']} steps {r['steps']} |F| {r['F']:.2e}, "
                      f"first dDelta {r['hist'][0].get('dDelta'):.4e}, {r['seconds']} s, polish - Delta({k}) "
                      f"{mp.nstr(dq - ref, 4) if ref is not None else 'no unplanted record'}: "
                      f"{'recovered' if ok else 'NOT recovered'}")
        tag = f"kf13P_{D}"
        if tag in recs:
            e = abs(delta(recs[tag]) - d13)
            print(f"  R3: kf 13 from P reproduces P to {mp.nstr(e, 4)} (bar {BAR_R3}): {'ok' if e <= BAR_R3 else 'FAIL'}")
            bad += e > BAR_R3
        else:
            print("  R3: no kf13P record yet")
        if D == "D70" and "kf11_D70" in recs and 15 in rows:
            e11 = abs(delta(recs["kf11_D70"]) - d13)
            ok = e11 >= abs(delta(rows[15]) - d13)
            print(f"  R2: |Delta11 - Delta13| = {mp.nstr(e11, 4)} vs s15 {mp.nstr(abs(delta(rows[15]) - d13), 4)}: {'ok' if ok else 'FAIL'}")
            bad += not ok
    return 1 if bad else 0


def selftest():
    mk = lambda v: dict(Delta_q=[1.0, v, 0.0, 0.0])
    f1 = verdict(mp.mpf(0.5e-20 - 1e-30)) == "below the bar"  # just under the bar must read as below
    f2 = verdict(mp.mpf(2e-20)) == "CUT DOMINATES"
    flipped = verdict(delta(mk(0.0)) - delta(mk(-1.5e-20))) == "CUT DOMINATES" and verdict(delta(mk(0.0)) - delta(mk(-0.9e-20))) == "below the bar"
    f4 = not released(dict(hist=[dict(F=9e-54)])) and released(dict(hist=[dict(F=4.8e-33)]))
    ref = delta(mk(0.0))
    rec = dict(Delta_q=[1.0, 0.0, 0.0, 0.0], conv=True, F=1e-53)
    f5 = recovered(rec, ref) and not recovered(dict(rec, Delta_q=[1.0, 8.1e-20, 0.0, 0.0]), ref) \
        and not recovered(dict(rec, Delta_q=[1.0, 0.0, 0.0, 0.0], conv=False), ref) \
        and not recovered(dict(rec, F=1e-17), ref) and recovered(dict(rec, Delta_q=[1.0, 0.0, 9e-25, 0.0]), ref)
    print(f"control 5 (a polish that returns its planted input, a plain failure and |F| 1e-17 read not recovered; the unplanted Delta and 0.9e-24 read recovered): {f5}")
    print(f"control 1 (0.5e-20 reads below): {f1}; control 2 (2e-20 reads dominating): {f2}; control 3 (planted -1.5e-20 and -0.9e-20 "
          f"flip the verdict): {flipped}; control 4 (R1 fires on a converged start): {f4}")
    return 0 if f1 and f2 and flipped and f4 and f5 else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    sys.exit(main(a[0] if a else HERE))
