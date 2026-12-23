exec(open("diag_lu4.py").read().split("rng = ")[0])
rows = sorted(rmap.values())
rg = []; a = rows[0]; p = a
for r in rows[1:]:
    if r != p + 1: rg.append((a, p + 1)); a = r
    p = r
rg.append((a, p + 1))
print("re row ranges", rg)
cl = sorted(pos); rg = []; a = cl[0]; p = a
for r in cl[1:]:
    if r != p + 1: rg.append((a, p + 1)); a = r
    p = r
rg.append((a, p + 1))
print("re col ranges", rg)
