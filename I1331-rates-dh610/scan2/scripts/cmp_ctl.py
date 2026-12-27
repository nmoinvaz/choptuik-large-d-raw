import csv
def rows(p):
    return [r for r in csv.DictReader(open(p)) if r["solution"]=="2" and float(r["D"])==12 and r["M"]=="32" and r["kind"]=="physical"]
a=rows("/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv"); b=rows("ctl_modes.csv")
for r in a:
    q=min(b,key=lambda s:abs(float(s["rate"])-float(r["rate"])))
    print(r["rate"], q["rate"], "diff %.2e"%abs(float(r["rate"])-float(q["rate"])), "lambda diff %.2e"%abs(float(r["lambda"])-float(q["lambda"])), q["constraint"], q["kind"])
