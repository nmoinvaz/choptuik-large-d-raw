import json, sys
import numpy as np
for p in sys.argv[1:]:
    d = json.load(open(p)); M = d["M"]; n = d["D"] - 2
    z = np.array([float(x) for x in d["z"]])
    th = np.arange(M) * np.pi / M
    print(p.split("/")[-1], "Delta", d["Delta_M"][:18], "n(Delta-2pi/3.8192) %.3f" % (n * (float(d["Delta_M"]) - 2 * np.pi / 3.81918674582)))
    for name, y, odd in (("p1 sqrt n", z[:M] * n ** .5, 1), ("(c0-1) n", (z[M:2*M] - 1) * n, 0), ("m_h sqrt n", z[2*M:3*M] * n ** .5, 1)):
        ks = [k for k in range(odd, M + 1, 2)]
        cols = []
        for k in ks:
            cols.append(np.cos(k * th))
            if 0 < k < M: cols.append(np.sin(k * th))
        c = np.linalg.solve(np.array(cols).T, y)
        it = iter(c); out = []
        for k in ks:
            a = next(it); b = next(it) if 0 < k < M else 0.0
            out.append("k%d %.4g (cos %.4g sin %.4g)" % (k, np.hypot(a, b), a, b))
        print("  ", name, "; ".join(out))
