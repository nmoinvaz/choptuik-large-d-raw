#!/usr/bin/env python3
"""lt_equiv.py OLD.py NEW.py N [--mutate] : two copies of lane_tools.py in one folder give the same answers with no chart map.

Both files must sit in the walk's folder (lane_tools.py takes its folder from its own path). For every point K < N it compares
jpath (json and npz), ok, dstr and tag, and d0 for 4 <= K <= N + 1, with LANE_MAP pointed at a file that does not exist.
Exit 0 and "same ..." when all agree, 1 and the first difference otherwise. --mutate shifts NEW's d0 by 1e-40, the control.
"""
import importlib.util
import os
import sys
from decimal import Decimal

old_p, new_p, N = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), int(sys.argv[3])
mutate = "--mutate" in sys.argv
if os.path.dirname(old_p) != os.path.dirname(new_p):
    raise SystemExit("OLD and NEW must be in one folder")
H = os.path.dirname(old_p)
os.environ["LANE_MAP"] = os.path.join(H, "no_map_read_by_lt_equiv.txt")
if os.path.exists(os.environ["LANE_MAP"]):
    raise SystemExit(f"{os.environ['LANE_MAP']} exists")
sys.path.insert(0, H)


def mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


a, b = mod("lt_old", old_p), mod("lt_new", new_p)
n = 0
for k in range(N):
    for f in ("jpath", "ok", "dstr", "tag"):
        x, y = getattr(a, f)(k), getattr(b, f)(k)
        n += 1
        if x != y:
            print(f"differ {f}({k}): {x} vs {y}")
            sys.exit(1)
for k in range(4, N + 2):
    x, y = a.d0(k), b.d0(k) + (Decimal("1e-40") if mutate else 0)
    n += 1
    if x != y:
        print(f"differ d0({k}): {x} vs {y}")
        sys.exit(1)
print(f"same {n} answers for points 0..{N - 1} and d0 4..{N + 1}")
