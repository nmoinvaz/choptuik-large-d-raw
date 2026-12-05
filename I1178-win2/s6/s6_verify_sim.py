# s6_verify_sim.py: verify()'s err_terms comparison on the dd, qd and series rows, with and without the two mutations
import csv, os, sys
sys.path.insert(0, 'D:/choptuik-i1178g/hp'); os.chdir('D:/choptuik-i1178g/hp')
import export_delta_all as e
e.RAW = 'D:/choptuik-large-d-raw-743p'
e.qd_state = lambda src: "INDEX.md"
_q = e.kf21_rows.qd_rows
e.kf21_rows.qd_rows = lambda: {d: dict(r, state="INDEX.md") for d, r in _q().items()}
again = {}
for f in (e.dd_rows, e.qd_rows, e.series_rows):
    for rr in f():
        again.setdefault((rr["kind"], str(rr["D"])), e.err_columns(rr))
def differs(rows):
    n = 0
    for r in rows:
        if r["kind"] not in ("dd", "qd", "series"):
            continue
        w = again.get((r["kind"], r["D"]))
        if w is None or any(r[c] != w[c] for c in e.ERR_COLS):
            n += 1
    return n
rows = list(csv.DictReader(open('data/delta_all.csv', encoding='utf-8')))
print("unmutated:", differs(rows))
r = next(r for r in rows if r["kind"] == "dd" and r["err_terms"])
name, cls, v = r["err_terms"].split(";")[0].rsplit(":", 2)
r["err_terms"] = r["err_terms"].replace(f"{name}:{cls}:{v}", f"{name}:{cls}:{float(v) * 10:.1e}", 1)
print("columns mutation:", differs(rows))
rows = list(csv.DictReader(open('data/delta_all.csv', encoding='utf-8')))
r = next(r for r in rows if ";missing:" in r["err_terms"])
r["err_terms"] = r["err_terms"].partition(";missing:")[0]
print("missing mutation:", differs(rows), r["kind"], r["D"])
