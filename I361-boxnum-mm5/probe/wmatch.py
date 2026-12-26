import json, sys, pathlib
home = pathlib.Path.home()
data = home / "Source/choptuik-361num/solver/inner_conv/data"
for n, dirs in ((1, ["box1", "box1b", "box1c"]), (2, ["box2", "box2b"]), (3, ["box3p", "box3t110", "box3t70"])):
    d = json.load(open(data / f"nk_box{n}.json"))
    print("box", n, {k: d[k] for k in ("J", "M", "Jc", "Mc", "M2", "nodes", "degree", "Z", "C", "R", "radius") if k in d}, "dN", d.get("dN"), "d1", d.get("d1"), d.get("code", {}).get("commit"))
    for name in dirs + [f"mm5:{n}"]:
        p = home / f"Source/out-361num/raw/mm5/box{n}.poly.json" if name.startswith("mm5") else home / f"Source/out-361/nk/{name}/poly.json"
        if not p.exists(): continue
        o = json.load(open(p))
        print("  ", name, "w equal to the record:", o["w"] == d["w"], len(o["w"]), len(d["w"]))
