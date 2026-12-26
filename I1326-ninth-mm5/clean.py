import re, os, glob
D = "/Users/nathan/Source/out-1326n9"; L = D + "/raw/I1326-ninth-mm5/newton/low"
for s in (2, 3, 4, 5):
    last, bad = None, {}
    for line in open(f"{D}/w{s}.log"):
        m = re.match(r"solution \d D (\S+) M (\d+) J (\d+) a (\S+): Delta", line)
        if m: last = m.groups(); bad[last] = False
        elif "not taken" in line and last: bad[last] = True
    n = 0
    for (d, M, J, a), b in bad.items():
        if b:
            for e in ("txt", "npz"):
                p = f"{L}/w{s}/s{s}_D{d}_M{M}_J{J}_a{a}.{e}"
                if os.path.exists(p): os.replace(p, p[:-len(e)] + "rejected." + e); n += 1
    print(s, "moved", n)
