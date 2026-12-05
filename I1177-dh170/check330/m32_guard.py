#!/usr/bin/env python3
"""The M = 32 guard of form_s_lastnode.py (main 8f52b7ec) applied to the seed states before the run, as the pinned
d40a9c62 form_s_lastnode.py has none. Exit 1 when a seed is not at M = 32 or when the control (an M 48 state) is read.

    python3 m32_guard.py HP_DIR SEED.npz [SEED.npz ...] --control M48.npz
"""
import sys

hp = sys.argv[1]
sys.path.insert(0, hp)
from octo_corrector import load_o  # noqa: E402

args = sys.argv[2:]
control = args[args.index("--control") + 1]
seeds = [a for a in args if a.endswith(".npz") and a != control]
bad = 0
for p in seeds + [control]:
    z, m = load_o(p)
    got = m.get("M")
    ok = got is not None and int(got) == 32
    is_ctl = p == control
    print(f"{'control' if is_ctl else 'seed   '} {p}: M {got}, {len(z[0])} unknowns, D {m.get('D_str')} -> {'M 32' if ok else 'REFUSED'}")
    if is_ctl and ok:
        print("CONTROL FAILED: an M 48 state was read as M 32")
        bad = 1
    if not is_ctl and not ok:
        bad = 1
sys.exit(bad)
