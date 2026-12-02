"""#1107: a copy of a stored state with Delta shifted, the planted start of the free solve's return test.
usage: mkshift.py IN.npz OUT TAG SHIFT   (OUT holds config.json; the copy goes to OUT/pts/TAG_0001_z0.npz)"""
import sys, argparse
sys.path.insert(0, "/home/nathan/Source/choptuik-1107-pin0/hp/i1107")
import mpmath as mp
import ddarr as Q
from negn_march import load_state, make, save_state
mp.mp.dps = 40
src, out, tag, shift = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
prob, cfg = make(out, argparse.Namespace(mutate=None))
z, e, kr = load_state(src)
iD = prob.iD
d0 = prob.delta(z)
d = Q.add((z[0][iD], z[1][iD]), Q.dd(shift))
z[0][iD], z[1][iD] = d
save_state(out, tag, 1, 0, z, e, kr)
print("%s -> %s/pts/%s_0001_z0.npz: e %.9f kr %s Delta %s -> %s" % (src.rsplit("/", 1)[-1], out, tag, float(e[0]), kr,
      mp.nstr(d0, 22), mp.nstr(prob.delta(z), 22)))
