# s6_build.py: the err_terms columns of the rows that need no raw data (dd, qd, series), built and checked (C10-C12)
import os
import sys
import collections

sys.path.insert(0, 'D:/choptuik-i1178g/hp')
os.chdir('D:/choptuik-i1178g/hp')
import export_delta_all as e
import err_classes

e.RAW = "D:/choptuik-large-d-raw-743p"
e.qd_state = lambda src: "INDEX.md"      # the err columns need no state
_q = e.kf21_rows.qd_rows
e.kf21_rows.qd_rows = lambda: {d: dict(r, state="INDEX.md") for d, r in _q().items()}
rows = []
for name, f in (("dd", e.dd_rows), ("qd", e.qd_rows), ("series", e.series_rows)):
    try:
        rs = f()
    except Exception as ex:
        print(name, "FAILED", type(ex).__name__, str(ex)[:200])
        continue
    for r in rs:
        r["D"] = str(r["D"])
        r.update(e.err_columns(r))
        rows.append(r)
    print(name, len(rs), "rows")
bad = err_classes.check_columns(rows, e.REGISTRY)
print(len(bad), "problems")
for b in bad[:15]:
    print(" ", b[:200])
c = collections.Counter((r["kind"], r["err_kind"], r["err_rule"], r["err_class"]) for r in rows)
for k, v in sorted(c.items()):
    print(v, k)
