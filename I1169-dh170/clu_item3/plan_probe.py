"""The Taylor-segment plan hpkernel computes for a stored state, and how a one-ulp change of one segment end moves det M.

    python3 -I plan_probe.py HPDIR STATE.npz OUT.json [--M=N] [--kf=K|none] [--pypath=DIR]

Prints the plan `build_solver` sets (`s.plan(z, 1e-32, 0.05)`, whose steps come from libm `powf` in `plan_path`): segments per
node, a SHA-256 over the segment ends' 8-byte words, and the first and last ends. OUT.json holds every end as hex. Run with
two hpkernel builds (the venv's, and an unpacked wheel via --pypath) to compare their plans bit for bit; exits 1 if
OUT.json already exists. Needs the stored state only (the plan is not stored with any evaluation file).
"""
import hashlib
import json
import os
import struct
import sys

import numpy as np

# the paths are taken before the chdir below
sys.argv[1:] = [os.path.abspath(a) if not a.startswith("--") else a for a in sys.argv[1:]]
hp = sys.argv[1]
sys.path.insert(0, hp)
for a in sys.argv[1:]:
    if a.startswith("--pypath="):
        sys.path.insert(0, os.path.abspath(a[9:]))
os.chdir(hp)
import hpkernel  # noqa: E402
import modecount_common as mc  # noqa: E402


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
    state, out = args[1], args[2]
    if os.path.exists(out):
        print(out, "exists")
        sys.exit(1)
    kf = opts.get("kf", "default")
    kf = None if kf == "none" else (kf if kf == "default" else int(kf))
    zh, zl, meta, kf, _ = mc.prepare(os.path.abspath(state), int(opts["M"]) if "M" in opts else None, 1, kf, print)
    s = mc.build_solver(meta, zh, zl, meta["M"], kf, 1)
    segs = [[float(x) for x in node] for node in s.get_segs()]
    flat = [x for node in segs for x in node]
    h = hashlib.sha256(b"".join(struct.pack("<d", x) for x in flat)).hexdigest()
    print(f"hpkernel {hpkernel.__file__}\nnodes {meta['nodes']}, kt {meta.get('kt')}, kc {meta.get('kc')}, ks {meta.get('ks')}")
    print(f"segments per node {[len(n) for n in segs]}, ends {len(flat)}, sha256 {h[:16]}")
    print(f"first {flat[0]!r}, last {flat[-1]!r}")
    json.dump(dict(hpkernel=hpkernel.__file__, nodes=meta["nodes"], sha256=h, segs=[[x.hex() for x in n] for n in segs]),
              open(out, "w"))


main()
