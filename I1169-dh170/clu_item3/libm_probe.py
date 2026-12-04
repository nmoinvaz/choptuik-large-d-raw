"""How this platform's libm compares with the correctly rounded value, for the three functions clu_logdet took from it.

    python3 -I libm_probe.py [N=20000] [SEED=1] [--out=FILE.json] [--against=FILE.json]

N pivots (parts x, y of random sign and mantissa, exponents within 4 of each other over 2^-27..2^13; built with ldexp, so no
libm call makes them and every platform gets the same inputs). For each: hypot of the parts (numpy.hypot), ln of that
modulus (math.log) and atan2 of the parts (math.atan2), all the platform's libm. The reference is mpmath at 200 bits,
rounded once to f64. Prints, per function, how many of the N differ from it and the most ulps by which one does, and the
sha256 of the N outputs. --out stores the outputs, --against compares them with a stored file (another platform's): the count
of points where they differ. The controls are formulas that round twice (sqrt(x*x+y*y), and ln and atan2 times 1 + 2^-52):
they must differ from the reference, and the comparison, run on the probe's own outputs, must report 0 differing and, with
one output moved by an ulp, 1, or the run exits 1.
"""
import hashlib
import json
import math
import platform
import random
import struct
import sys

import mpmath
import numpy as np


def key(x):
    i = struct.unpack("<q", struct.pack("<d", x))[0]
    return i if i >= 0 else -(i & 0x7FFFFFFFFFFFFFFF)


def ndiff(a, b):
    return sum(key(x) != key(y) for x, y in zip(a, b))


def points(n, seed):
    rng = random.Random(seed)
    pts = []
    for _ in range(n):
        e = rng.randint(-27, 13)
        x = math.ldexp(rng.choice((-1.0, 1.0)) * (1.0 + rng.random()), e)
        y = math.ldexp(rng.choice((-1.0, 1.0)) * (1.0 + rng.random()), e + rng.randint(-4, 4))
        pts.append((x, y))
    return pts


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
    n = int(args[0]) if args else 20000
    seed = int(args[1]) if len(args) > 1 else 1
    mpmath.mp.prec = 200
    e = 1.0 + 2.0**-52
    hyp = lambda x, y: float(np.hypot(x, y))
    funcs = {
        "hypot": (hyp, lambda x, y: math.sqrt(x * x + y * y),
                  lambda x, y: mpmath.sqrt(mpmath.mpf(x) ** 2 + mpmath.mpf(y) ** 2)),
        "ln": (lambda x, y: math.log(hyp(x, y)), lambda x, y: math.log(hyp(x, y)) * e,
               lambda x, y: mpmath.log(mpmath.mpf(hyp(x, y)))),
        "atan2": (lambda x, y: math.atan2(y, x), lambda x, y: math.atan2(y, x) * e,
                  lambda x, y: mpmath.atan2(mpmath.mpf(y), mpmath.mpf(x))),
    }
    pts = points(n, seed)
    other = json.load(open(opt["against"])) if "against" in opt else None
    if other and (other["n"], other["seed"]) != (n, seed):
        sys.exit(f"{opt['against']} is N {other['n']} seed {other['seed']}, not N {n} seed {seed}")
    print(f"{platform.platform()}, numpy {np.__version__}, python {platform.python_version()}, N {n} seed {seed}")
    out, dead = {}, False
    for name, (libm, control, ref) in funcs.items():
        vals = [libm(x, y) for x, y in pts]
        out[name] = [v.hex() for v in vals]
        d = c = worst = 0
        for (x, y), v in zip(pts, vals):
            want = float(ref(x, y))
            u = abs(key(v) - key(want))
            d += u > 0
            worst = max(worst, u)
            c += key(control(x, y)) != key(want)
        sha = hashlib.sha256("".join(out[name]).encode()).hexdigest()[:16]
        line = (f"{name:6s} differs from the correctly rounded value at {d} of {n} (at most {worst} ulp); "
                f"control {c} of {n}; outputs sha256 {sha}")
        if other:
            o = [float.fromhex(h) for h in other["out"][name]]
            line += f"; differs from {opt['against']} at {ndiff(vals, o)} of {n}"
        print(line)
        dead |= c == 0
    # the comparison must be able to fail: the outputs against themselves, and against themselves with one moved by an ulp
    own = [float.fromhex(h) for h in out["ln"]]
    moved = list(own)
    moved[0] = struct.unpack("<d", struct.pack("<q", struct.unpack("<q", struct.pack("<d", own[0]))[0] + 1))[0]
    c0, c1 = ndiff(own, own), ndiff(own, moved)
    print(f"control of the comparison: own outputs against themselves {c0} differ (must be 0); one moved by an ulp {c1} (must be 1)")
    dead |= (c0, c1) != (0, 1)
    if "out" in opt:
        json.dump({"n": n, "seed": seed, "platform": platform.platform(), "out": out}, open(opt["out"], "x"))
    if dead:
        print("a control did not differ: the probe cannot see a difference")
        sys.exit(1)


main()
