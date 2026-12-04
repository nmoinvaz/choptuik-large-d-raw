"""modecount_cx's determinants and matrices at a stored state, as bits, for one hp checkout's module.

    python3 -I cx_equal.py HPDIR STATE.npz OUT.json [--M=N] [--ulp]
    python3 -I cx_equal.py --compare A.json B.json     (exit 0 when every item is equal, 1 otherwise)

HPDIR is an hp checkout with its modecount_cx built (hp/modecount_build.sh). At each growth rate lambda of RATES (zero,
real, complex, so the three kinds of horizon factors of PeriodicLu: lu, lu_t, lu_c) the items are the four floats of
CSolver.mode_det, of test_det in the test field (mode 1) and in its control (mode 2), and the SHA-256 of the bytes of the
four arrays of mode_matrix and of test_matrix (mode 1), so one differing bit shows. Floats are written as hex. --ulp is
the control: every nonzero part of lambda one ulp up, which must make the items at those lambda differ from an
unperturbed run (--compare then exits 1).
"""
import hashlib
import json
import math
import os
import sys

import numpy as np

RATES = [(0.0, 0.0), (0.3, 0.0), (-0.1, 0.0), (0.3, 0.2), (-0.1, 1.17), (1.7, -0.5)]


def sha(arrs):
    h = hashlib.sha256()
    for a in arrs:
        h.update(np.ascontiguousarray(a).tobytes())
    return h.hexdigest()


def run(hp, state, out, opts):
    hp, out = os.path.abspath(hp), os.path.abspath(out)
    sys.path.insert(0, hp)
    os.chdir(hp)
    from modecount_common import setup
    import modecount_cx

    st = setup(state, M=int(opts["M"]) if "M" in opts else None, threads=1, kf=None, fmax=1e-15, log=print)
    zh, zl = st.zh, st.zl
    items = {}
    for lr, li in RATES:
        if "ulp" in opts:
            lr = math.nextafter(lr, math.inf) if lr != 0.0 else lr
            li = math.nextafter(li, math.inf) if li != 0.0 else li
        key = f"{lr!r}{'+' if li >= 0 else ''}{li!r}i"
        items[key + " mode_det"] = [x.hex() for x in st.c.mode_det(zh, zl, lr, li)]
        items[key + " test_det"] = [x.hex() for x in st.c.test_det(zh, zl, lr, li)]
        items[key + " test_det_control"] = [x.hex() for x in st.c.test_det(zh, zl, lr, li, 0.0, 0.0, 2)]
        items[key + " mode_matrix"] = sha(st.c.mode_matrix(zh, zl, lr, li))
        items[key + " test_matrix"] = sha(st.c.test_matrix(zh, zl, lr, li))
        print(key, items[key + " mode_det"][0], items[key + " test_det"][0], flush=True)
    json.dump(dict(hp=hp, module=modecount_cx.__file__, state=os.path.abspath(state), state_sha256=hashlib.sha256(
        open(state, "rb").read()).hexdigest(), M=st.M, ulp="ulp" in opts, items=items), open(out, "w"), indent=1)


def compare(a, b):
    ja, jb = (json.load(open(p)) for p in (a, b))
    same = ja["items"].keys() == jb["items"].keys()
    bad = [k for k in ja["items"] if ja["items"][k] != jb["items"].get(k)]
    print(f"{len(ja['items']) - len(bad)} of {len(ja['items'])} items equal bit for bit; state sha256 "
          f"{ja['state_sha256'][:12]} / {jb['state_sha256'][:12]}")
    for k in bad:
        print("  differs:", k)
    sys.exit(0 if same and not bad and ja["state_sha256"] == jb["state_sha256"] else 1)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
    if "compare" in opts:
        compare(*args)
    else:
        run(args[0], args[1], args[2], opts)
