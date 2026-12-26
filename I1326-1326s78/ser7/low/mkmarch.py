import re, sys
rows = {}
for log, lo in (("march7g.log", 19.0), ("march7i.log", 0)):
    for ln in open(f"/home/nathan/Source/out-1326s78/ser/{log}"):
        m = re.match(r"MARCH ([\d.]+) a ([\d.]+) J (\d+) Delta ([\d.]+) guess miss ([-+\d.e]+) slope [-\d.]+ res [-\d.e+]+ (\d+)s", ln)
        if not m: continue
        D = float(m.group(1))
        if log == "march7g.log" and D < lo: continue
        rows[D] = (m.group(2), m.group(3), m.group(4), m.group(5), m.group(6))
out = ["solution,D,M,J,a,Delta,guess_miss,seconds"]
for D in sorted(rows, reverse=True):
    a, J, d, g, s = rows[D]; out.append(f"7,{D:g},33,{J},{a},{d},{g},{s}")
print("\n".join(out))
