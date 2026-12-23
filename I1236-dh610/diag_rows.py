exec(open("diag_lu4.py").read().split("rng = ")[0])
diff = [(i, rmap[i], pos[i]) for i in range(n) if rmap[i] != pos[i]]
print("rows where complex row != column position:", len(diff), diff[:12])
bl, tail = cd.blocks(s, 32)
print("blocks", bl[:3], len(bl), "tail", tail, "n", n)
