#!/usr/bin/env python3
"""Each new 1e-9 step's output against the committed file it regenerates.

    python3 cmp_committed.py PROOF_DIR RAW_DIR

PROOF_DIR is solver/proof of the commit under test, RAW_DIR the step5_run.py folder. A step log is compared with its first line (the
command) removed. `bytes` is the exact comparison; `norm` masks the wall-clock text as step5_compare.py does. The controls change one
character of a committed file, or pair a log with another step's file: each must be reported as different.
"""
import json
import os
import sys

proof, raw = sys.argv[1:3]
sys.path.insert(0, proof)
import step5_compare as C  # noqa: E402

PAIRS = [("c1kr_M3_1e-9", "logs/A_M_krawczyk_M3_1e-9.log"), ("c1ctl_M3_1e-9", "logs/A_M_controls_M3_1e-9.log"),
         ("c1hier_M3_1e-9", "logs/A_M_hier_M3_1e-9.log"), ("c1hier_M3_1e-9_mut", "logs/A_M_hier_M3_1e-9_mutate.log"),
         ("c1rc_M3_1e-9", "logs/A_M_recheck_M3_1e-9.log"), ("sc_M3_1e-9_rerun", "logs/start_cover_M3_1e-9.log")]


def body(path):
    return open(path, "rb").read().split(b"\n", 1)[1]


def same(a, b):
    """(bytes equal, normalized text equal)"""
    n = lambda t: C.norm_str(t.decode("utf-8", "replace").replace("\r", ""))   # noqa: E731
    return a == b, n(a) == n(b)


ok = True
ex = {r.split("\t")[0]: r.split("\t") for r in open(os.path.join(raw, "exits.tsv")).read().splitlines()[1:]}
for sid, f in PAIRS:
    a = body(os.path.join(raw, "step_logs", sid + ".log"))
    b = open(os.path.join(proof, f), "rb").read()
    e = ex.get(sid, ["", "?", "?"])
    eb, en = same(a, b)
    ok &= en and e[1] == e[2]
    print(f"{sid:20s} exit {e[1]} (expected {e[2]})  {f:42s} bytes {'equal' if eb else 'DIFFER'}, norm {'equal' if en else 'DIFFER'}  ({len(b)} bytes)")
# the box: its own log and the two JSON leaves (wall-clock keys ignored)
for f in ("logs/A_M_box_M3_1e-9.log",):
    a, b = open(os.path.join(raw, f), "rb").read(), open(os.path.join(proof, f), "rb").read()
    eb, en = same(a, b)
    ok &= en
    print(f"{'c1box_1e-9':20s} exit {ex['c1box_1e-9'][1]} (expected {ex['c1box_1e-9'][2]})  {f:42s} bytes {'equal' if eb else 'DIFFER'}, norm {'equal' if en else 'DIFFER'}")
f = "data/A_M_box_M3_1e-9.json"
a, b = C.load_leaves(os.path.join(raw, f)), C.load_leaves(os.path.join(proof, f))
d = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
ok &= not d
print(f"{'c1box_1e-9':20s} {f}: {len(a)} leaves, {len(d)} differ {d[:3]}")
# controls
a = body(os.path.join(raw, "step_logs", "c1kr_M3_1e-9.log"))
b = open(os.path.join(proof, "logs/A_M_krawczyk_M3_1e-9.log"), "rb").read()
i = b.index(b"+0.9")
mut = b[:i + 4] + (b"1" if b[i + 4:i + 5] != b"1" else b"2") + b[i + 5:]
c1 = not same(a, mut)[1]
c2 = not same(body(os.path.join(raw, "step_logs", "c1ctl_M3_1e-9.log")), open(os.path.join(proof, "logs/A_M_hier_M3_1e-9.log"), "rb").read())[1]
c3 = not same(body(os.path.join(raw, "step_logs", "c1hier_M3_1e-9.log")), open(os.path.join(proof, "logs/A_M_hier_M3_1e-9_mutate.log"), "rb").read())[1]
print(f"control (one digit of a margin changed in the committed krawczyk log): {'fires' if c1 else 'DOES NOT FIRE'}")
print(f"control (controls log against the hier file): {'fires' if c2 else 'DOES NOT FIRE'}")
print(f"control (hier log against the hier-mutation file): {'fires' if c3 else 'DOES NOT FIRE'}")
ok &= c1 and c2 and c3
print("CMP " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
