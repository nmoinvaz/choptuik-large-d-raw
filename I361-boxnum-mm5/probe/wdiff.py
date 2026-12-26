import json, pathlib, lzma
from fractions import Fraction
home = pathlib.Path.home()
data = home / "Source/choptuik-361num/solver/inner_conv/data"
for n, names in ((1, ["box1c"]), (2, ["box2", "box2b"]), (3, ["box3t110", "box3p"])):
    d = json.load(open(data / f"nk_box{n}.json"))
    ps = {name: home / f"Source/out-361/nk/{name}/poly.json" for name in names}
    if n == 2: ps["rebuilt"] = home / "Source/out-361num/raw/joins/poly_box2.json"
    print("box", n, "record w0", d["w"][0], "keys", sorted(d))
    for name, p in ps.items():
        o = json.load(open(p))
        diff = max(abs(Fraction(a) - Fraction(b)) for a, b in zip(o["w"], d["w"]))
        print("  ", name, "w0", o["w"][0], "max |w - record| %.2e" % float(diff))
