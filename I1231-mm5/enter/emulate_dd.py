"""the dd rows of delta_all.csv and delta_err_terms.csv as export_delta_all.build() forms them (dd_rows, err_columns, published_cols,
row_M, row_seconds, delta_str), without the other kinds, for the D where the committed table holds a dd row.
usage: emulate_dd.py <hp dir> <out.csv>"""
import csv, os, sys
hp = os.path.abspath(sys.argv[1])
sys.path.insert(0, hp)
os.chdir(hp)
import export_delta_all as E
E.RAW = "/nonexistent"
pub = E.published()
tab = {round(float(r["D"]), 9): r for r in csv.DictReader(open(os.path.join(hp, "data", "delta_all.csv")))}
errt = {round(float(r["D"]), 9): r for r in csv.DictReader(open(os.path.join(hp, "data", "delta_err_terms.csv")))}
rows = []
for r in E.dd_rows():
    k = round(float(r["D"]), 9)
    if k in tab and tab[k]["kind"] == "dd":
        full = {**{c: v for c, v in r.items() if not c.startswith("_")}, **E.err_columns(r), **E.published_cols(r, pub),
                "M": E.row_M(r), "seconds": E.row_seconds(r), "Delta": E.delta_str(r)}
        rows.append(full)
cols = E.COLS + E.ERR_COLS
with open(sys.argv[2], "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
# control: against the committed table, column by column
bad = 0
for r in rows:
    k = round(float(r["D"]), 9)
    for c in E.COLS:
        if c in tab[k] and tab[k][c] != r.get(c, ""):
            bad += 1
            if bad <= 5:
                print("  differs", r["D"], c, repr(tab[k][c]), "->", repr(r.get(c, "")))
    for c in E.ERR_COLS:
        if errt[k][c] != r.get(c, ""):
            bad += 1
            if bad <= 5:
                print("  differs", r["D"], c, repr(errt[k][c]), "->", repr(r.get(c, "")))
print(f"{len(rows)} dd rows of the table emulated; {bad} cells differ from the committed delta_all.csv / delta_err_terms.csv")
