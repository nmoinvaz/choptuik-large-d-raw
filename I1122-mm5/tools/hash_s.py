#!/usr/bin/env python3
"""Bit hashes of form S's kernel outputs at one state (#1122): sha256 of every part of the quad-double residual_s, the
octo-double residual_s and the quad-double jacobian_s, with the controls inside the run.

    HP_DIR=<hp> PYTHONPATH=<site> python3 hash_s.py OUT.json STATE [--threads 4] [--jac full|cols|none] [--variant V]
    python3 hash_s.py --compare BASE.json OTHER.json      (exit 1 on any difference; prints each hash's verdict)

--jac full: the whole quad-double jacobian_s. cols: jacobian_sub_s of the horizon rows at six columns (the last node's
three kinds of unknowns and Delta; kfreeze 3 as the form S column tasks), quad- and double-double. Cost: full is hours at
ks 7000+, cols about a minute.

Controls (each must change the hash, else the run exits 1): one ulp added to the last entry of z[0] (input sensitivity),
and residual_s's own mutation 57 (the kernel's split control; reported, not required to fire when the kernel has none).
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


def compare(a, b):
    A, B = json.load(open(a)), json.load(open(b))
    bad = 0
    for k in sorted(A["hashes"]):
        if k not in B["hashes"]:
            print(f"{k}: missing in {b}")
            bad += 1
            continue
        same = A["hashes"][k] == B["hashes"][k]
        bad += not same
        print(f"{k}: {'IDENTICAL' if same else 'DIFFERS'} {A['hashes'][k][:16]} {B['hashes'][k][:16]}")
    for k in B["hashes"]:
        if k not in A["hashes"]:
            print(f"{k}: missing in {a}")
            bad += 1
    print(f"{a.rsplit('/', 1)[-1]} ({A.get('variant')}) against {b.rsplit('/', 1)[-1]} ({B.get('variant')}): "
          f"{'ALL IDENTICAL' if not bad else str(bad) + ' DIFFER'}")
    return 1 if bad else 0


def main(argv):
    if argv[0] == "--compare":
        return compare(argv[1], argv[2])
    out, state = argv[0], argv[1]
    opt = lambda k, d: argv[argv.index("--" + k) + 1] if "--" + k in argv else d  # noqa: E731
    thr, jac, var = int(opt("threads", "4")), opt("jac", "full"), opt("variant", "?")
    sys.path.insert(0, os.environ["HP_DIR"])
    os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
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
    H, T = {}, {}

    def run(name, fn):
        t0 = time.perf_counter()
        r = fn()
        T[name] = round(time.perf_counter() - t0, 3)
        H[name] = h(r)
        print(f"{name}: {H[name][:16]} {T[name]} s", flush=True)
        return r

    run("qd residual_s", lambda: s.residual_s(z4))
    run("od residual_s", lambda: s.residual_s(z8c))
    if jac == "full":
        run("qd jacobian_s", lambda: s.jacobian_s(z4))
    elif jac == "cols":
        M, K = int(m["M"]), len(m["nodes"])
        s3 = make_solver_s(D, M, list(m["nodes"]), kfreeze=3, kt=int(m["kt"]), kc=int(m["kc"]), ks=int(m["ks"]),
                           threads=thr, segs=m["segs"], mob=float(m["hmob"]))
        rows = list(range(K * 3 * M, (K + 1) * 3 * M))
        mh0 = 2 * M + 3 * M * K
        L = 3 * M * (K + 1) + 1
        cols = [mh0, mh0 + 17, mh0 + M - 1, 3 * M * (K - 1) + 4, 3 * M * (K - 1) + 40, L - 1]
        run("qd J horizon rows, 6 columns", lambda: s3.jacobian_sub_s(z4, rows, cols, 0))
        run("dd J horizon rows, 6 columns", lambda: s3.jacobian_sub_s(z8c[:2], rows, cols, 0))
    ok = True
    # control 1: one ulp in z[0]'s last entry
    zp = [a.copy() for a in z4]
    zp[0][-1] = np.nextafter(zp[0][-1], np.inf)
    hc = h(s.residual_s(zp))
    fired = hc != H["qd residual_s"]
    ok &= fired
    print(f"control one-ulp input: {'FIRED (hash differs)' if fired else 'DID NOT FIRE'}", flush=True)
    # control 2: the kernel's own mutation 57
    try:
        h57 = h(s.residual_s(z4, 57))
        print(f"control mutate 57: {'FIRED' if h57 != H['qd residual_s'] else 'no effect (kernel has none here)'}", flush=True)
    except Exception as e:  # noqa: BLE001
        h57 = None
        print(f"control mutate 57: not available ({str(e)[:80]})", flush=True)
    json.dump(dict(variant=var, state=state, hpkernel=hpkernel.__file__, threads=thr, hashes=H, seconds=T,
                   control_ulp_fired=bool(fired), env={k: os.environ.get(k) for k in ("HP_EXACT_RECIP", "HP_EXACT_DMAT", "HP_HORIZON_RELAXED")},
                   utc=time.strftime("%F %T", time.gmtime())), open(out, "w"), indent=1)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
