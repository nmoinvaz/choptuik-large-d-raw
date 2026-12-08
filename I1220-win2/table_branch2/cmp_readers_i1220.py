import csv
import importlib.util
import sys

SP = r"C:\Users\nathan\AppData\Local\Temp\claude\s\728019880394\scratchpad\t3b"
MAIN = r"C:\Users\nathan\AppData\Local\Temp\claude\s\728019880394\scratchpad\t3b\c1\tree_main"
CUR = r"D:\choptuik-i1220t"


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8", newline="")))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


res = {}
for tag, root in (("main", MAIN), ("cur", CUR)):
    sys.path.insert(0, root + r"\hp")
    m = load(root + r"\solver\quadform\algfit.py", "algfit_" + tag)
    res[tag] = [(p[0], str(p[1]), p[2], p[3]) for p in m.load_points()]
    sys.path.pop(0)
print("algfit load_points: main", len(res["main"]), "cur", len(res["cur"]), "equal:", res["main"] == res["cur"])

KEEP = {("chain_fit", "fits d10"), ("chain_fit", "fits d6"), ("chain_fit", "fits d10 interp"), ("chain_fit", "fits d6 interp")}


def sing(rows):
    out = []
    for r in rows:
        keep = (r["kind"], r["err_kind"]) in KEEP or (r["kind"] == "dd" and r["err_kind"].startswith("check"))
        if r["kind"] != "qd" and not keep:
            continue
        out.append((r["D"], r["kind"], tuple(r["Delta_q%d" % i] for i in range(4)), r["err"], r["source"]))
    return sorted(out)


main_rows = rd(MAIN + r"\hp\data\delta_all.csv") + rd(MAIN + r"\hp\data\delta_replaced.csv")
cur_rows = rd(CUR + r"\hp\data\delta_all.csv") + rd(CUR + r"\hp\data\delta_replaced.csv")
print("sing_data points equal:", sing(main_rows) == sing(cur_rows), len(sing(main_rows)), len(sing(cur_rows)))
FRONT = 245.6366177558899


def lam(rows):
    return sorted((r["D"], r["state"]) for r in rows if r["kind"] == "chain_fit" and float(r["D"]) <= FRONT + 1e-9 and r["state"])


print("lam_frontier backbone states equal:", lam(main_rows) == lam(cur_rows), len(lam(main_rows)), len(lam(cur_rows)))
