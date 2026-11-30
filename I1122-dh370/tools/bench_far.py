#!/usr/bin/env python3
"""Runtime of form S's residual and exact jvp at one state (#1122, far-point kernels): per call, the wall and the process CPU
time, and the sha256 of the call's parts. A line of json per call into OUT.

    HP_DIR=<hp> PYTHONPATH=<site> python3 bench_far.py OUT.jsonl STATE --variant V [--threads 4] [--calls 2] [--what qdr,odr,qdv,odv]

qdr, odr: residual_s at four and eight parts. qdv, odv: Solver.jvp_s (wip/i1117-jvp-s) at four and eight parts, v = default_rng(1117)
uniform(-1, 1) as jvp_s_check.py. The first call of each is the warm-up, the later ones are timed. A control (one ulp in v) must change qdv's hash.
"""
import hashlib
import json
import os
import sys
import time

import numpy as np


def h(parts):
    m = hashlib.sha256()
    for p in parts:
        a = np.ascontiguousarray(np.asarray(p, dtype=np.float64))
        m.update(str(a.shape).encode())
        m.update(a.tobytes())
    return m.hexdigest()


def main(argv):
    out, state = argv[0], argv[1]
    opt = lambda k, d: argv[argv.index("--" + k) + 1] if "--" + k in argv else d  # noqa: E731
    thr, calls, var, what = int(opt("threads", "4")), int(opt("calls", "2")), opt("variant", "?"), opt("what", "qdr,odr,qdv,odv").split(",")
    sys.path.insert(0, os.environ["HP_DIR"])
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    import mpmath as mp
    import hpkernel
    from form_s import make_solver_s
    from octo_corrector import load_o
    z8, m = load_o(state)
    with mp.workdps(60):
        D = mp.mpf(m["D_str"])
    s = make_solver_s(D, int(m["M"]), list(m["nodes"]), kfreeze=int(m.get("kfreeze", 3)), kt=int(m["kt"]), kc=int(m["kc"]),
                      ks=int(m["ks"]), threads=thr, segs=m["segs"], mob=float(m["hmob"]))
    z8c = [np.ascontiguousarray(z8[q]) for q in range(8)]
    z4 = z8c[:4]
    L = s.size_s
    v = np.random.default_rng(1117).uniform(-1.0, 1.0, L)
    vp = lambda n, w=v: [w] + [np.zeros(L) for _ in range(n - 1)]  # noqa: E731
    fh = open(out, "a")
    fn = {"qdr": ("qd residual_s", lambda: s.residual_s(z4)), "odr": ("od residual_s", lambda: s.residual_s(z8c)),
          "qdv": ("qd jvp_s", lambda: s.jvp_s(z4, vp(4), 0)), "odv": ("od jvp_s", lambda: s.jvp_s(z8c, vp(8), 0))}
    hashes = {}
    for w in what:
        name, f = fn[w]
        for i in range(calls):
            l0 = os.getloadavg()[0]
            t0, c0 = time.perf_counter(), time.process_time()
            r = f()
            wall, cpu = time.perf_counter() - t0, time.process_time() - c0
            hashes[w] = h(r)
            rec = dict(variant=var, state=os.path.basename(state), name=name, call=i, warmup=(i == 0), threads=thr, wall=round(wall, 3),
                       cpu=round(cpu, 3), load_before=l0, load_after=os.getloadavg()[0], sha=hashes[w],
                       utc=time.strftime("%F %T", time.gmtime()), hpkernel=hpkernel.__file__)
            fh.write(json.dumps(rec) + "\n")
            fh.flush()
            print(f"{var} {name} call {i}: wall {wall:.3f} s cpu {cpu:.3f} s load {l0:.1f}->{rec['load_after']:.1f} {hashes[w][:16]}", flush=True)
    if "qdv" in what:
        zw = np.nextafter(v[-1], np.inf)
        v2 = v.copy()
        v2[-1] = zw
        hc = h(s.jvp_s(z4, vp(4, v2), 0))
        fired = hc != hashes["qdv"]
        fh.write(json.dumps(dict(variant=var, control="one ulp in v's last entry", fired=bool(fired))) + "\n")
        print(f"control one-ulp v: {'FIRED' if fired else 'DID NOT FIRE'}", flush=True)
        return 0 if fired else 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
