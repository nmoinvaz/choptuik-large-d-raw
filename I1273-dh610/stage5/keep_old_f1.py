"""write the new table with each old row's stored F1 text where the regenerated one differs by at most 4e-15 relative"""
import csv, sys
old = {r["D"]: r for r in csv.DictReader(open(sys.argv[1]))}
lines = open(sys.argv[2]).read().splitlines()
hdr = lines[0].split(",")
out = [lines[0]]
for row in csv.reader(lines[1:]):
    r = dict(zip(hdr, row))
    o = old.get(r["D"])
    if o and r["F1"] != o["F1"]:
        assert abs(float(r["F1"]) / float(o["F1"]) - 1) <= 4e-15, r["D"]
        row[hdr.index("F1")] = o["F1"]
    out.append(row)
w = csv.writer(open(sys.argv[3], "w", newline=""), lineterminator="\n")
w.writerows(csv.reader(out[:1])); w.writerows(out[1:])
