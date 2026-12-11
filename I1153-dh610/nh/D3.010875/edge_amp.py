#!/usr/bin/env python3
"""#1153: per segment, its x range and length and the largest harmonic amplitude at k >= 0.9 M of each of the node's fields, from a saved state (no solve).

    python3 -I edge_amp.py STATE.npz [--blocks 5,6,7,8] [--edge 0.9] [--hp DIR]
    python3 -I edge_amp.py --selftest [--mutate=edge|node]

Block b is the segment nodes[b-1] -> nodes[b] (block 0 the centre series, 1 .. K the segments up to the last node, K+1 the horizon block, which is not listed).
The node's unknowns p, m, a, c of block b are those at nodes[b-1] in near_null.layout's order; layout's node_i holds the state at nodes[i], so block b reads node b-1 and its end
node b. Both are printed: the start node's and the end node's amplitudes. The selftest plants a harmonic of known amplitude in one node's c and requires it to be found there
and nowhere else; --mutate=edge moves the edge to 0.5 and node reads the neighbouring node: each fails.
"""
import json
import os
import sys

import numpy as np

arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
HP = os.path.expanduser(arg("--hp", "~/Source/choptuik-1153-nh/hp"))
sys.path.insert(0, HP)
from near_null import harmonics, layout  # noqa: E402


def amps(z, M, K, edge, mutate=""):
    """{(node, field): (largest amplitude at k >= edge M, its k)} over the nodes' p m a c"""
    if mutate == "edge":
        edge = 0.5
    out = {}
    for name, st, par in layout(M, K):
        if not name.startswith("node"):
            continue
        i = int(name[4:].split(".")[0])
        h = {k: a for k, a in harmonics(np.asarray(z[st:st + M], float), par).items() if k >= edge * M}
        k = max(h, key=h.get)
        out[(i, name.split(".")[1])] = (h[k], k)
    return out


def selftest(mutate):
    M, K = 64, 6
    z = np.zeros(4 * M * (K + 1) + 1)
    th = np.pi * np.arange(M) / M
    st = {n: s for n, s, _ in layout(M, K)}
    z[st["node3.c"]:st["node3.c"] + M] += 3e-7 * np.cos(60 * th)
    z[st["node3.c"]:st["node3.c"] + M] += 5e-3 * np.cos(40 * th)          # between 0.5 M and 0.9 M: must not count
    z[st["node4.p"]:st["node4.p"] + M] += 1e-9 * np.sin(61 * th)
    a = amps(z, M, K, 0.9, mutate)
    if mutate == "node":
        a = {(i + 1, f): v for (i, f), v in a.items()}
    ok = abs(a[(3, "c")][0] - 3e-7) < 1e-12 and a[(3, "c")][1] == 60 and abs(a[(4, "p")][0] - 1e-9) < 1e-14 and a[(4, "p")][1] == 61
    ok &= max(v[0] for key, v in a.items() if key not in ((3, "c"), (4, "p"))) < 1e-12
    print("selftest", "passed" if ok else "FAILED", f"(mutate {mutate or 'none'}): node 3 c {a[(3, 'c')][0]:.2e} at k {a[(3, 'c')][1]}, node 4 p {a[(4, 'p')][0]:.2e} at k {a[(4, 'p')][1]}")
    return 0 if ok else 1


def main():
    mutate = next((a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")), "")
    if "--selftest" in sys.argv:
        return selftest(mutate)
    path = sys.argv[1]
    z = np.load(path, allow_pickle=True)
    meta = json.loads(str(z["meta"]))
    M, nodes = int(meta["M"]), meta["nodes"]
    zf = np.asarray(z["zh"], float)
    K = (len(zf) - 1) // (4 * M) - 1
    edge = float(arg("--edge", 0.9))
    blocks = [int(b) for b in arg("--blocks", "5,6,7,8").split(",")]
    a = amps(zf, M, K, edge, mutate)
    segs = meta["segs"]
    print(f"{os.path.basename(path)}: M {M}, K {K}, edge k >= {edge} M = {edge * M:g}; amplitudes are max over the harmonics at or above the edge")
    print("| block | x range | length | ratio | plan steps | start node (field: amp at k) | end node |")
    print("|---|---|---|---|---|---|---|")
    for b in blocks:
        xa, xb = nodes[b - 1], nodes[b]
        f = lambda i: ", ".join(f"{fl} {a[(i, fl)][0]:.2e}@{a[(i, fl)][1]}" for fl in "pmac") if i <= K - 1 else "-"  # noqa: E731
        print(f"| {b} | {xa:g}-{xb:g} | {xb - xa:g} | {xb / xa:g} | {len(segs[b - 1]) - 1} | node {b - 1}: {f(b - 1)} | node {b}: {f(b)} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
