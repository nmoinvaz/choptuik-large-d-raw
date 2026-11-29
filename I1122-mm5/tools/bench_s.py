#!/usr/bin/env python3
"""Runtime of form S's hot calls at one state (#1122): one warm-up, then --reps timed calls; a json line per call into OUT.

    HP_DIR=<hp> PYTHONPATH=<site> python3 bench_s.py OUT.jsonl STATE --variant V [--threads 4] [--reps 5] [--what qdr,odr,qdj]
qdr/odr: residual_s in quad- and octo-double; qdj: the full quad-double jacobian_s (minutes); qdc/ddc: jacobian_sub_s of the
horizon rows at six columns (hash_s.py's), quad- and double-double; hz: the horizon block, quad- and octo-double.
The load average and the other jobs' state go in each line (the caller adds its own notes).
"""
import json
import os
import statistics
import sys
import time


def main(argv):
    out, state = argv[0], argv[1]
    opt = lambda k, d: argv[argv.index("--" + k) + 1] if "--" + k in argv else d  # noqa: E731
    thr, reps, var, what = int(opt("threads", "4")), int(opt("reps", "5")), opt("variant", "?"), opt("what", "qdr,odr,qdj").split(",")
    sys.path.insert(0, os.environ["HP_DIR"])
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
    import numpy as np
    import mpmath as mp
    import hpkernel
    from form_s import make_solver_s
    from octo_corrector import load_o
    z8, m = load_o(state)
    with mp.workdps(60):
        D = mp.mpf(m["D_str"])
    s = make_solver_s(D, int(m["M"]), list(m["nodes"]), kfreeze=int(m.get("kfreeze", 3)), kt=int(m["kt"]),
                      kc=int(m["kc"]), ks=int(m["ks"]), threads=thr, segs=m["segs"], mob=float(m["hmob"]))
    z8c = [np.ascontiguousarray(z8[q]) for q in range(8)]
    z4 = z8c[:4]
    fh = open(out, "a")

    def rec(name, fn):
        fn()
        ts = []
        for _ in range(reps):
            t0 = time.perf_counter()
            fn()
            ts.append(time.perf_counter() - t0)
        r = dict(variant=var, state=os.path.basename(state), name=name, threads=thr, reps=reps, median=statistics.median(ts),
                 min=min(ts), max=max(ts), times=[round(t, 4) for t in ts], load=os.getloadavg()[0],
                 utc=time.strftime("%F %T", time.gmtime()), hpkernel=hpkernel.__file__)
        fh.write(json.dumps(r) + "\n")
        fh.flush()
        print(f"{var} {name}: median {r['median']:.3f} s (min {r['min']:.3f}, max {r['max']:.3f}) load {r['load']:.1f}", flush=True)

    for w in what:
        if w == "qdr":
            rec("qd residual_s", lambda: s.residual_s(z4))
        elif w == "odr":
            rec("od residual_s", lambda: s.residual_s(z8c))
        elif w == "qdj":
            rec("qd jacobian_s", lambda: s.jacobian_s(z4))
        elif w in ("qdc", "ddc"):
            if "s3" not in globals():
                M, K = int(m["M"]), len(m["nodes"])
                globals()["s3"] = make_solver_s(D, M, list(m["nodes"]), kfreeze=3, kt=int(m["kt"]), kc=int(m["kc"]), ks=int(m["ks"]),
                                                threads=thr, segs=m["segs"], mob=float(m["hmob"]))
                globals()["rows"] = list(range(K * 3 * M, (K + 1) * 3 * M))
                mh0, L = 2 * M + 3 * M * K, 3 * M * (K + 1) + 1
                globals()["cols"] = [mh0, mh0 + 17, mh0 + M - 1, 3 * M * (K - 1) + 4, 3 * M * (K - 1) + 40, L - 1]
            zz = z4 if w == "qdc" else z8c[:2]
            rec(("qd" if w == "qdc" else "dd") + " J horizon rows, 6 columns", lambda: globals()["s3"].jacobian_sub_s(zz, globals()["rows"], globals()["cols"], 0))
        elif w == "hz":
            rec("qd horizon block", lambda: s.horizon_s(z4))
            rec("od horizon block", lambda: s.horizon_s(z8c))
        else:
            raise SystemExit("unknown --what " + w)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
