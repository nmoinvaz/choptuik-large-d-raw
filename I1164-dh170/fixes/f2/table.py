import json, glob, re
SP = "/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f2"
rows = {}
for f in sorted(glob.glob(SP + "/audit_*.json"), key=lambda p: int(re.findall(r"audit_(\d+)", p)[0])):
    n = int(re.findall(r"audit_(\d+)", f)[0])
    for loc, name, typ, cnt, r in json.load(open(f)):
        e = rows.setdefault((loc, name, typ.split(".")[-1]), [0, None, set()])
        e[0] += cnt; e[2].add(n)
        if r is not None: e[1] = r if e[1] is None else max(e[1], r)
print("site call type calls max_radius commands")
for k, (n, r, cs) in sorted(rows.items()):
    print(*k, n, "-" if r is None else f"{r:.3g}", ",".join(map(str, sorted(cs))))
