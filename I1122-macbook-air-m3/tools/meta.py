import sys, os
sys.path.insert(0, os.getcwd())
from octo_corrector import load_o
for p in sys.argv[1:]:
    z8, m = load_o(p)
    print(p.split("/ladder/")[-1], "n", len(z8[0]), {k: m.get(k) for k in ("D_str", "M", "kt", "kc", "ks", "hmob", "kfreeze")}, "nodes", len(m["nodes"]), "segs", None if m.get("segs") is None else len(m["segs"]))
