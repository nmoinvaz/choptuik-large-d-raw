#!/usr/bin/env python3
"""chart_same.py A.npz B.npz ... [--no_segs] [--mutate] : the states are on one chart, bit for bit.

The chart of a state is what the tilted solver reads from its meta besides the unknowns: M, the nodes, the valley, the
series orders kt, kc and ks, h, h' and the plan of every segment (segs). Exit 0 and print "same <fingerprint> <n> states"
when every state's chart equals the first one's bit for bit; exit 1 and name the first state that differs and the field
otherwise. The unknowns and D are not compared: the states of one chart sit at different D. The fingerprint is the sha256
of the chart's fields as JSON (floats by repr), its first 16 hex digits. --no_segs leaves the plans out: the h and h' of a
chart with plans that differ by lane (the walk's lanes since R4 replanned the valley each at its own state).
--mutate moves the first state's h[0] by one ulp before comparing, the control: with two or more states it must exit 1.
"""
import hashlib
import json
import sys

import numpy as np

FIELDS = ("M", "nodes", "valley", "kt", "kc", "ks", "h", "hp", "segs")


def chart(path):
    meta = json.loads(str(np.load(path)["meta"]))
    if "h" not in meta:
        raise SystemExit(f"{path}: not a state of a designed chart (no h in its meta)")
    return {k: meta.get(k) for k in FIELDS}


def fingerprint(c):
    return hashlib.sha256(json.dumps(c, sort_keys=True).encode()).hexdigest()[:16]


def main():
    mutate = "--mutate" in sys.argv
    fields = tuple(k for k in FIELDS if not (k == "segs" and "--no_segs" in sys.argv))
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not paths:
        print("no states given")
        return 1
    charts = [{k: v for k, v in chart(p).items() if k in fields} for p in paths]
    if mutate:
        charts[0]["h"] = [float(np.nextafter(charts[0]["h"][0], np.inf))] + list(charts[0]["h"][1:])
    for p, c in zip(paths[1:], charts[1:]):
        for k in fields:
            if c[k] != charts[0][k]:
                print(f"differ {p} {k} (first {paths[0]}){' mutate' if mutate else ''}")
                return 1
    print(f"same {fingerprint(charts[0])} {len(paths)} states{' (no plans)' if 'segs' not in fields else ''}"
          f"{' mutate' if mutate else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
