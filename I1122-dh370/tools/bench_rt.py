#!/usr/bin/env python3
"""Runtime of hp's hot paths for one build (#1122 check 3): seconds of each call, one warm-up then --reps timed
calls at --threads threads; one json line per measurement into OUT.

    PYTHONPATH=site_<v> python3 bench_rt.py OUT.jsonl RAW --variant <v> [--threads 4] [--reps 5] [--what s8000,o32,dd80]

s8000: the D 8000 h5 state (RAW/I1098-dh370/ladder/D8000ph/rls/release_ls_h5_D8000.0000.npz, form S, M 32, ks 8600):
       residual_s in quad-double and octo-double, the horizon block in both, and one horizon column task of the
       quad-double and the double-double Jacobian (jacobian_sub_s; the full Jacobian runs 33 of them).
o32:   the octo-double kernel at M 32 (ST = I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz):
       residual_o, jacobian_o with one and two tangents, and the series by order to N 6 (series_o).
dd80:  the double-double kernel at the D 3.7 state, M 80: residual, newton_mixed in block storage, residual_jet.
"""
import json
import os
import statistics
import sys
import time

HERE = os.path.dirname(os.path.abspath(sys.argv[0]))
HP = os.environ["HP_DIR"]
sys.path.insert(0, HP)
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ST = "I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz"
S8000 = "I1098-dh370/ladder/D8000ph/rls/release_ls_h5_D8000.0000.npz"


def main(argv):
    out, raw = argv[0], argv[1]
    o = dict(variant="?", threads="4", reps="5", what="s8000,o32,dd80")
    for k in o:
        if "--" + k in argv:
            o[k] = argv[argv.index("--" + k) + 1]
    thr, reps = int(o["threads"]), int(o["reps"])
    import hpkernel
    fh = open(out, "a")

    def rec(group, name, fn):
        fn()  # warm-up
        ts = []
        for _ in range(reps):
            t0 = time.perf_counter()
            fn()
            ts.append(time.perf_counter() - t0)
        r = dict(variant=o["variant"], group=group, name=name, threads=thr, reps=reps, median=statistics.median(ts),
                 min=min(ts), max=max(ts), times=[round(t, 5) for t in ts], load=os.getloadavg()[0],
                 utc=time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), hpkernel=hpkernel.__file__)
        fh.write(json.dumps(r) + "\n")
        fh.flush()
        print(f"{o['variant']} {group} {name}: median {r['median']:.4f} s (min {r['min']:.4f}, max {r['max']:.4f}) load {r['load']:.2f}",
              flush=True)

    for what in o["what"].split(","):
        if what == "s8000":
            import mpmath as mp
            from form_s import make_solver_s
            from octo_corrector import load_o
            z8, meta = load_o(os.path.join(raw, S8000))
            with mp.workdps(60):
                Dt = mp.mpf(meta["D_str"])
            M, K = int(meta["M"]), len(meta["nodes"])
            s = make_solver_s(Dt, M, list(meta["nodes"]), kfreeze=3, kt=int(meta["kt"]), kc=int(meta["kc"]),
                              ks=int(meta["ks"]), threads=thr, segs=meta["segs"], mob=float(meta["hmob"]))
            rows = list(range(K * 3 * M, (K + 1) * 3 * M))
            mh0 = 2 * M + 3 * M * K
            z8c = [np.ascontiguousarray(z8[q]) for q in range(8)]
            z4, z2 = z8c[:4], z8c[:2]
            rec("s8000", "qd horizon block", lambda: s.horizon_s(z4))
            rec("s8000", "od horizon block", lambda: s.horizon_s(z8c))
            rec("s8000", "qd residual_s", lambda: s.residual_s(z4))
            rec("s8000", "od residual_s", lambda: s.residual_s(z8c))
            rec("s8000", "qd J horizon column task", lambda: s.jacobian_sub_s(z4, rows, [mh0], 0))
            rec("s8000", "dd J horizon column task", lambda: s.jacobian_sub_s(z2, rows, [mh0], 0))
        elif what == "o32":
            from anm_run import coefficients_o
            from octo_corrector import truth_system
            z, meta, (s, _, _, _), info = truth_system(raw, ST, threads=thr)
            zo = [np.ascontiguousarray(np.asarray(p)) for p in z]
            rec("o32", "residual_o", lambda: s.residual_o(list(zo)))
            rec("o32", "jacobian_o tangents 1", lambda: s.jacobian_o(list(zo), tangents=1))
            rec("o32", "jacobian_o tangents 2", lambda: s.jacobian_o(list(zo), tangents=2))
            rec("o32", "series_o N 6", lambda: coefficients_o(s, zo, 6, by_order=True))
        elif what == "dd80":
            from highm_check import solver_at
            s, zh, zl, m = solver_at(80, thr)
            v = 1e-3 * np.random.default_rng(7).uniform(-1, 1, len(zh))
            v[-1] = 0.0
            z0 = np.zeros(len(zh))
            rec("dd80", "residual", lambda: s.residual(zh, zl))
            rec("dd80", "newton_mixed block", lambda: s.newton_mixed(zh, zl, block=True))
            rec("dd80", "residual_jet nout 20", lambda: s.residual_jet([zh, v], [zl, z0], 20, 0))
        else:
            raise SystemExit(f"unknown --what {what}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
