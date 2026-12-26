import csv, glob
for p in glob.glob("/Users/nathan/Source/out-1326n9/raw/I1326-ninth-mm5/newton/nodes/s*/nodes.csv"):
    rows = list(csv.reader(open(p)))
    for r in rows:
        if r[1] != "inf": r[1] = f"{float(r[1]):.6g}"
    csv.writer(open(p, "w"), lineterminator="\n").writerows(rows); print(p, len(rows))
