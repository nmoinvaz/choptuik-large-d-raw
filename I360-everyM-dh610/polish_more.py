import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-360close/solver/inner_conv")
import nk_cut_second as N
src, dst, steps = sys.argv[1], sys.argv[2], int(sys.argv[3])
cen = N.load(src)
cen = N.polish(cen, 4.0, steps, True)
N.save(cen, dst)
r = N.verify(cen, 4.0, 16.0, int(sys.argv[4]), probe=3, out=dst.replace(".json", "_verify.json"))
print("ok_all", r["ok_all"], "rmin", r.get("rmin"), "Y0", r["Y0"], "Z", r["Z"]["Z"])
