import json
R = "/home/sprite/out1328res/"
rows = [("s1_d4_M48", "D4"), ("s2_d8_M48", "D8"), ("s1_d3003_M48", "D3.003"), ("d40_new", "new"), ("d40_old", "old")]
for n, lab in rows:
    d = json.load(open(R + n + ".json")); b = d["blocks"]; mx = lambda x: max(x["mismatch"])
    print(f"{lab:7s} M{d['M']} centre {mx(b[0]):.1e} interior {max(mx(x) for x in b[1:-1]):.1e} cone {mx(b[-1]):.1e} constraint {d['constraint']:.1e} om5 {d['omega5']:.1e} far {d['far']:.1e} largest {d['largest']:.1e} nyq {d['nyquist']:.1e} ok {d['ok']}")
import glob
for n in ("s1_d4_M48_vary", "s2_d8_M48_vary", "d40_new_vary", "d40_old_vary", "s1_d3003_M48_segs_vary", "d3003_ends384"):
    d = json.load(open(R + n + ".json"))
    print(n, "vary max %.1e" % max(x["vary"] for x in d["blocks"] if "vary" in x))
