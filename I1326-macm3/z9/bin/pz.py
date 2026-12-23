import json, sys, mpmath as mp
mp.mp.dps = 80
d = json.load(open(sys.argv[1]))
mid = lambda s: mp.mpf(s.strip('[]').split('+/-')[0])
print(",".join(mp.nstr(mid(p) + mid(s), 60) for p, s in zip(d["p_final"], d["sH"])))
