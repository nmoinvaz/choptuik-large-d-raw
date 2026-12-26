#!/usr/bin/env python3
"""nodes.py: ladder_nodes.run for solution 8 with this machine's solver builds and one thread per solve.
    nodes.py OUT M1,M2 J1,J2 D... [--part=i/n] [--nodes=12] [--low=56] [--walk=WALKDIR]
Each D on the command line is solved as a node (kind node) when it is one of the Chebyshev nodes of --low, as held-out otherwise."""
import os, sys
os.environ.setdefault("LADDER_THREADS", "1")
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s8/solver/inner_conv")
import ladder_low as W, ladder_nodes as N
W.EXE = "/home/nathan/Source/out-1326s8/bin/ladder_newton_e"
a = [v for v in sys.argv[1:] if not v.startswith("--")]; kw = dict((v[2:].split("=", 1) + [""])[:2] for v in sys.argv[1:] if v.startswith("--"))
out, Ms, Js, Ds = a[0], [int(v) for v in a[1].split(",")], [int(v) for v in a[2].split(",")], a[3:]
n, low = int(kw.get("nodes", 12)), float(kw.get("low", 56)); allnodes = N.nodes(low, n)
os.makedirs(out, exist_ok=True)
N.nodes = lambda Dlow, n_: [D for D in allnodes if D in Ds]
part = [int(v) for v in kw.get("part", "0/1").split("/")]
N.run("8", low, kw.get("walk", "/home/nathan/Source/out-1326s8/walk"), out, Ms, Js, n, [D for D in Ds if D not in allnodes], part)
