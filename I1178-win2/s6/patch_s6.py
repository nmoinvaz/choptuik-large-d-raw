# patch_s6.py: add the err_terms columns to hp/data/delta_all.csv for the rows that need no raw data (dd, qd, series); run from hp/.
# The pinned, chain_fit and direct rows keep empty columns until update_delta.py runs where the raw-data clone is (#1178 section 6).
import csv
import io
import os
import sys

sys.path.insert(0, 'D:/choptuik-i1178g/hp')
os.chdir('D:/choptuik-i1178g/hp')
import export_delta_all as e

e.RAW = 'D:/choptuik-large-d-raw-743p'
e.qd_state = lambda src: "INDEX.md"          # the err columns need no state
_q = e.kf21_rows.qd_rows
e.kf21_rows.qd_rows = lambda: {d: dict(r, state="INDEX.md") for d, r in _q().items()}
built = {}
for f in (e.dd_rows, e.qd_rows, e.series_rows):
    for r in f():
        r["D"] = str(r["D"])
        built[(r["kind"], r["D"])] = (r, e.err_columns(r))

p = 'data/delta_all.csv'
raw = open(p, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
rows = list(csv.DictReader(io.StringIO(raw)))
n = dict(filled=0, blank=0, err_differs=0)
for r in rows:
    hit = built.get((r["kind"], r["D"]))
    if hit and (r["err"], r["err_kind"]) == (hit[0]["err"], hit[0]["err_kind"]):
        r.update(hit[1])
        n["filled"] += 1
    else:
        if hit:
            n["err_differs"] += 1
            print("DIFFERS", r["kind"], r["D"], (r["err"], r["err_kind"]), (hit[0]["err"], hit[0]["err_kind"]))
        r.update({c: "" for c in e.ERR_COLS})
        n["blank"] += 1
out = io.StringIO()
w = csv.DictWriter(out, fieldnames=e.COLS, lineterminator=nl)
w.writeheader()
w.writerows(rows)
open(p, 'w', encoding='utf-8', newline='').write(out.getvalue())
print(n)
