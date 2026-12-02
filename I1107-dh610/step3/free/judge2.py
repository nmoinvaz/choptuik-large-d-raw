"""#1107 stage 2 (amendment 7): the free solves' criteria, read from OUT/{a,b,bc,c}/at.jsonl.
A  (a, from the visible point):      max|F| <= 1e-20 and |Delta - series(e_v)| <= 2.4e-7 (the series' band there)
B  (b, from Delta + 1e-5):            max|F| <= 1e-20 and |Delta - Delta_A| <= 1e-8 (the shift is undone)
BC (bc, from n = -61.2's Delta + 1e-5, Delta free there): B's test against that point's own Delta must FAIL
C  (c, the coupling mutation):        A's test must FAIL
Exit 0 when A and B pass and both controls fail.  usage: judge2.py OUT E_V SERIES.json"""
import json, sys
import mpmath as mp
mp.mp.dps = 40
out, ev, ser = sys.argv[1], mp.mpf(sys.argv[2]), sys.argv[3]
rows = sorted(json.load(open(ser))["rows"], key=lambda r: r["k"])
s13 = sum(mp.mpf(r["a"]) * ev ** r["k"] for r in rows if r["k"] <= 13)


def done(d):
    recs = [json.loads(l) for l in open("%s/%s/at.jsonl" % (out, d)) if l.startswith("{")]
    st = [r for r in recs if "start" in r][-1]
    r = [r for r in recs if "at_done" in r][-1]
    return mp.mpf(r["Delta"]), float(r["F"]), st


res = {}
for d in ("a", "b", "bc", "c"):
    try:
        res[d] = done(d)
    except (OSError, IndexError, ValueError) as ex:
        res[d] = None
        print("%s: no result (%s)" % (d, ex))
ok = {}
if res["a"]:
    D, F, _ = res["a"]
    ok["A"] = F <= 1e-20 and abs(D - s13) <= 2.4e-7
    print("A : Delta %s, series %s, diff %+.3e, max|F| %.2e: %s" % (mp.nstr(D, 18), mp.nstr(s13, 18), float(D - s13), F,
                                                                  "PASS" if ok["A"] else "FAIL"))
if res["a"] and res["b"]:
    D, F, _ = res["b"]
    ok["B"] = F <= 1e-20 and abs(D - res["a"][0]) <= 1e-8
    print("B : Delta %s, Delta_A diff %+.3e, max|F| %.2e: %s" % (mp.nstr(D, 18), float(D - res["a"][0]), F,
                                                                 "PASS" if ok["B"] else "FAIL"))
if res["bc"]:
    D, F, _ = res["bc"]
    s61 = sum(mp.mpf(r["a"]) * mp.mpf("-0.016335542440660475") ** r["k"] for r in rows if r["k"] <= 13)
    ok["BC"] = not (F <= 1e-20 and abs(D - s61) <= 1e-8)
    print("BC: Delta %s, its own (series) Delta diff %+.3e, max|F| %.2e: %s" % (
        mp.nstr(D, 18), float(D - s61), F, "fails B as required" if ok["BC"] else "PASSES B: the control did not fire"))
if res["c"]:
    D, F, _ = res["c"]
    ok["C"] = not (F <= 1e-20 and abs(D - s13) <= 2.4e-7)
    print("C : Delta %s, series diff %+.3e, max|F| %.2e: %s" % (
        mp.nstr(D, 18), float(D - s13), F, "fails A as required" if ok["C"] else "PASSES A: the control did not fire"))
good = all(ok.get(k, False) for k in ("A", "B", "BC", "C"))
print("stage 2: %s" % ("all criteria met" if good else "not met: %s" % {k: v for k, v in ok.items()}))
sys.exit(0 if good else 1)
