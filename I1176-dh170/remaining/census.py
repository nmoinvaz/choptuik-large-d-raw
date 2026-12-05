"""#1176 desk: the rows left after kf 21, from main e413fbed's delta_all.csv and delta_err_terms.csv.
    python3 census.py delta_all.csv delta_err_terms.csv > census.txt"""
import csv, statistics as st, sys
a = list(csv.DictReader(open(sys.argv[1])))
t = list(csv.DictReader(open(sys.argv[2])))
assert [r["D"] for r in a] == [r["D"] for r in t]
dd = [r for r in a if r["kind"] == "dd" and 8.25 <= float(r["D"]) <= 73.0]
print("dd rows D 8.25-73:", len(dd), "(unconverged %d)" % sum(r["err_kind"] == "unconverged" for r in dd))
print("dd err: <=1e-16 %d, between %d, >=1e-15 %d" % (
    sum(float(r["err"]) <= 1.0001e-16 for r in dd), sum(1.0001e-16 < float(r["err"]) < 1e-15 for r in dd),
    sum(float(r["err"]) >= 1e-15 for r in dd)))
for lo, hi in ((8.25, 20), (20, 30), (30, 40), (40, 50), (50, 60), (60, 67.8)):
    s = [float(r["err"]) for r in dd if lo <= float(r["D"]) < hi]
    print("dd D %5.2f-%5.2f  rows %4d  err median %.1e max %.1e" % (lo, hi, len(s), st.median(s), max(s)))
def terms(s):
    d = {}
    for p in s.split(";"):
        n, c, v = p.rsplit(":", 2)
        d[n] = float(v)
    return d
pin = []
for r, x in zip(a, t):
    if r["kind"] == "pinned":
        tt = terms(x["err_terms"])
        cut = tt.pop("cut")
        pin.append((float(r["D"]), float(r["err"]), max(tt.values()) if tt else 0.0, cut))
print("pinned rows:", len(pin), " D <= 73.0:", sum(p[0] <= 73.0 for p in pin))
for lo, hi in ((67, 68.7), (68.7, 69.7), (69.7, 70.7), (70.7, 71.7), (71.7, 72.7), (72.7, 73.0001), (73.0001, 73.5)):
    s = [p for p in pin if lo <= p[0] < hi]
    if s:
        print("pinned D %5.2f-%5.2f rows %3d err median %.1e, without the cut %.1e, gain median %.1f, cut over half of err in %d" % (
            lo, hi, len(s), st.median(p[1] for p in s), st.median(p[2] for p in s),
            st.median(p[1] / (p[2] + 3e-19) for p in s), sum(p[3] > p[1] / 2 for p in s)))
print("pinned rows with gain >= 2: %d, >= 10: %d" % (sum(p[1] / (p[2] + 3e-19) >= 2 for p in pin),
                                                   sum(p[1] / (p[2] + 3e-19) >= 10 for p in pin)))
