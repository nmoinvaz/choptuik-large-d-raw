import sys, numpy as np
for p in sys.argv[1:]:
    d = np.load(p, allow_pickle=True)
    keys = list(d.keys())
    import json
    m = json.loads(str(d["meta"])) if "meta" in keys else {}
    z = (d["zh"] + d["zl"]) if "zh" in keys else None
    if z is None:
        print(p, keys); continue
    M = int(m["M"]); th = np.pi*np.arange(M)/M
    c = {n: 2/M*complex(z[:M]@np.cos(n*th), z[:M]@np.sin(n*th)) for n in range(1,24,2)}
    print(p.split("/")[-1], m.get("D_str","")[:6], len(m["nodes"]), m["nodes"][0], m.get("kc"), m.get("ks"), "A %.6f" % (abs(c[1])*np.sqrt(float(m["D"])-2)),
          " ".join("%d:%.6f%+.6fj" % (n, (c[n]/c[n-2]).real, (c[n]/c[n-2]).imag) for n in range(3,16,2)))
