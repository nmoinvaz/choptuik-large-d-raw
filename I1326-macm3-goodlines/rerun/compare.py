import csv
import glob

O = "/Users/nathan/Source/out-1326gl/"
final = {r["state"]: r for r in csv.DictReader(open("/Users/nathan/Source/choptuik-1326gl/choptuik-large-d/hp/data/ingoing_ray.csv"))}
rows = [r for f in glob.glob(O + "rerun/*.csv") for r in csv.DictReader(open(f))]
print("rows", len(rows), "identical in every column:", sum(final[r["state"]] == r for r in rows))
for col in ("kappa", "drop", "drop09", "ratio", "join", "drop_err", "drop09_err", "ratio_err", "kappa_diff", "slope_rel"):
    d = [r for r in rows if final[r["state"]][col] != r[col]]
    print(col, "differs in", len(d), *[(r["state"].split("/")[0], r["D"], final[r["state"]][col], r[col]) for r in d[:3]])
