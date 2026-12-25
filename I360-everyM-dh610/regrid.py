import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360close/solver/inner_conv")
import numpy as np
import nk_cut_second as N
src, dst, S2, steps, Jw = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
d = json.load(open(src)); sh = 1 << (S2 - d["S"])
g = lambda k: np.array([[int(x) * sh for x in row] for row in d[k]], dtype=object)
N.S = S2
cen = N.Centre(d["M"], (g("Yre"), g("Yim")), (g("cre"), g("cim")), int(d["w"]) * sh)
cen = N.polish(cen, 4.0, steps, True)
N.save(cen, dst)
r = N.verify(cen, 4.0, 16.0, Jw, probe=3, out=dst.replace(".json", "_verify.json"))
print("S", S2, "ok_all", r["ok_all"], "rmin", r.get("rmin"), "Y0", r["Y0"], "Z", r["Z"]["Z"], "rmax", r.get("rmax"))
