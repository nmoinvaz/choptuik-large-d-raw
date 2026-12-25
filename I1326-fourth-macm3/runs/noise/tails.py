"""tails.py STATE.npz... : each field's largest harmonic from 3M/4 up over its largest harmonic each in its own parity (the one of
cos(n theta) with n odd or even whose tail is smaller)"""
import json, sys
import numpy as np

for path in sys.argv[1:]:
    with np.load(path) as d:
        meta = json.loads(str(d["meta"]))
        z = sum(np.asarray(d[k]) for k in ("z3", "z2", "zl", "zh") if k in d)
    M, K = int(meta["M"]), len(meta["nodes"])
    th = np.pi * np.arange(M) / M

    def tail(v):
        out = []
        for first in (0, 1):
            size = {n: abs(complex(v @ np.cos(n * th), v @ np.sin(n * th))) for n in range(first, M, 2)}
            out.append(max(s for n, s in size.items() if n >= 3 * M / 4) / max(size.values()))
        return min(out)

    node = lambda k, f: z[2 * M + 3 * M * k + f * M:2 * M + 3 * M * k + (f + 1) * M]  # noqa: E731
    out = dict(p1=tail(z[:M]), c0=tail(z[M:2 * M]), p=max(tail(node(k, 0)) for k in range(K)),
               m=max(tail(node(k, 1)) for k in range(K)), c=max(tail(node(k, 2)) for k in range(K)), mh=tail(z[-1 - M:-1]))
    print(path, M, " ".join(f"{k} {v:.1e}" for k, v in out.items()))
