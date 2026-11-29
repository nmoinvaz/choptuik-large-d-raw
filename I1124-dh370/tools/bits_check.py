"""#1124 check 1: the bits of form S's residual and of the Jacobian's horizon rows, hashed.

    python3 bits_check.py run OUT.jsonl STATE [STATE ...] [--threads=4] [--what=od,qd,jac] [--ks=N] [--control]
    python3 bits_check.py cmp A.jsonl B.jsonl

run: for each state, one json line into OUT: the sha256 (first 16 hex digits) of each part of the octo-double residual
(od: 8 parts), the quad-double residual (qd: the first 4 parts of the same state) and the quad-double Jacobian's horizon
rows at 6 columns (jac: jacobian_sub_s on the horizon block's 3M rows and the columns of m_h points 0, 7, 15, 23, 31
and of Delta), and the wall seconds of each. --control: the same with one ulp added to the first part of m_h's point 5
(the state's own value, nextafter toward +inf); its hashes go in the line's "control" and must differ from the clean
ones. --ks replaces the state's horizon order (the hashes are then of that ks, as ks_resid.py's).

cmp: the lines of A and B by state; each hash list must be identical, and each file's control must differ from its own
clean hashes. Exit 0 only if both hold for every line; 1 otherwise.

Run from hp/: it imports form_s and octo_corrector. HP_HORIZON_RELAXED=1 as the ks 100600 runs.
"""
import hashlib
import json
import os
import sys
import time

import numpy as np

M = 32


def hashes(parts):
    return [hashlib.sha256(np.ascontiguousarray(np.asarray(p)).tobytes()).hexdigest()[:16] for p in parts]


def run(out, paths, opt, control):
    sys.path.insert(0, os.getcwd())
    import form_s
    from octo_corrector import load_o
    what = opt.get("what", "od,qd,jac").split(",")
    thr = int(opt.get("threads", "4"))
    for path in paths:
        z8, meta = load_o(path)
        K = len(meta["nodes"])
        ks = int(opt.get("ks") or meta["ks"])
        s = form_s.make_solver_s(float(meta["D"]), int(meta["M"]), list(meta["nodes"]), kt=int(meta.get("kt", 36)),
                                 kc=int(meta["kc"]), ks=ks, threads=thr, kfreeze=int(meta.get("kfreeze", 3)),
                                 segs=meta["segs"], mob=float(meta.get("hmob", 0.0) or 0.0))
        L = s.size_s
        off_mh = 2 * M + 3 * M * K
        rows = list(range(K * 3 * M, (K + 1) * 3 * M))
        cols = [off_mh + j for j in (0, 7, 15, 23, 31)] + [L - 1]
        rec = dict(state=os.path.basename(path), D=float(meta["D"]), ks=ks, threads=thr, M=int(meta["M"]), steps=sum(len(g) - 1 for g in meta["segs"]),
                   relaxed=os.environ.get("HP_HORIZON_RELAXED", ""), cols=cols, rows=[rows[0], rows[-1]])
        for tag, z in [("clean", z8)] + ([("control", None)] if control else []):
            zz = [np.ascontiguousarray(np.array(p, dtype=float)) for p in z8] if z is None else [np.ascontiguousarray(p) for p in z]
            if z is None:
                i = off_mh + 5
                zz[0][i] = np.nextafter(zz[0][i], np.inf)
            res, secs = {}, {}
            for w in what:
                t0 = time.time()
                if w == "od":
                    res[w] = hashes(s.residual_s(zz[:8]))
                elif w == "qd":
                    res[w] = hashes(s.residual_s(zz[:4]))
                elif w == "jac":
                    res[w] = hashes(s.jacobian_sub_s(zz[:4], rows, cols))
                else:
                    raise SystemExit(f"--what: od, qd or jac, not {w}")
                secs[w] = round(time.time() - t0, 2)
                print(f"{rec['state']} {tag} {w}: {res[w][0]} .. {res[w][-1]} ({secs[w]} s)", flush=True)
            rec[tag if tag == "control" else "hashes"] = res
            rec[("secs_" + tag)] = secs
        rec["utc"] = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
        with open(out, "a") as fh:
            fh.write(json.dumps(rec) + "\n")


def cmp(a, b):
    la = [json.loads(x) for x in open(a)]
    lb = {(r["state"], r["ks"]): r for r in map(json.loads, open(b))}
    ok = True
    for r in la:
        o = lb.get((r["state"], r["ks"]))
        if o is None:
            print(f"{r['state']} ks {r['ks']}: not in {b}")
            ok = False
            continue
        for w, h in r["hashes"].items():
            same = o["hashes"].get(w) == h
            ok &= same
            print(f"{r['state']} ks {r['ks']} {w}: {'identical' if same else 'DIFFERS'}")
        for name, rr in ((a, r), (b, o)):
            for w, h in rr.get("control", {}).items():
                fired = h != rr["hashes"].get(w)
                ok &= fired
                print(f"{r['state']} ks {r['ks']} {w} control of {os.path.basename(name)}: {'differs (fires)' if fired else 'SAME, DID NOT FIRE'}")
    print("PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    pos = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = dict(x[2:].split("=", 1) for x in sys.argv[1:] if x.startswith("--") and "=" in x)
    if pos[0] == "run":
        run(pos[1], pos[2:], opt, "--control" in sys.argv)
    elif pos[0] == "cmp":
        sys.exit(0 if cmp(pos[1], pos[2]) else 1)
    else:
        raise SystemExit(__doc__)
