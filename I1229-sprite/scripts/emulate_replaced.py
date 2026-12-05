"""emulate_replaced.py TREE OUT.csv: the series rows of TREE/hp/data/delta_replaced.csv rebuilt from TREE/hp/data/delta_series.csv with the
exporter's own functions (export_delta_all.build(), lines 1185-1215: full(r) for each series row). It needs no raw data: a series row
reads only delta_series.csv. Only the rows whose D is already a series row of delta_replaced.csv are rebuilt (build() decides which
series rows a ladder or direct row outranks; the same 12 here). Prints whether every column of the stored rows is reproduced from
the stored delta_series.csv when TREE's csv is the one the stored rows were made from (the control: --stored)."""
import csv
import os
import sys

tree = os.path.abspath(sys.argv[1])
out = os.path.abspath(sys.argv[2])
sys.path.insert(0, os.path.join(tree, "hp"))
os.chdir(os.path.join(tree, "hp"))
sys.argv = [sys.argv[0], "/nonexistent"]                  # export_delta_all reads RAW from argv only under __main__
import export_delta_all as X  # noqa: E402

pub = X.published()
stored = list(csv.DictReader(open(os.path.join(tree, "hp", "data", "delta_replaced.csv"))))
sdict = {r["D"]: r for r in stored if r["kind"] == "series"}
full = lambda r: {**{c: v for c, v in r.items() if not c.startswith("_")}, **X.err_columns(r), **X.published_cols(r, pub),   # noqa: E731
                  "M": X.row_M(r), "seconds": X.row_seconds(r), "Delta": X.delta_str(r)}
new = [full(r) for r in X.series_rows() if r["D"] in sdict]
cols = X.COLS + X.ERR_COLS + ["replaced_by"]
rows = []
for r in new:
    s = sdict[r["D"]]
    r = dict(r, replaced_by=s["replaced_by"])
    r = {**r, **{c: r.get(c, "").replace("\\", "/") for c in ("source", "state")}}
    rows.append(r)
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
diff = [(r["D"], c) for r in rows for c in cols if str(r.get(c, "")) != sdict[r["D"]].get(c, "")]
print(f"{len(rows)} series rows rebuilt from {tree}/hp/data/delta_series.csv; {len(diff)} cells differ from the stored delta_replaced.csv rows")
for d, c in diff[:60]:
    print("  ", d, c, "stored", sdict[d].get(c, "")[:44], "rebuilt", str(next(r for r in rows if r["D"] == d).get(c, ""))[:44])
