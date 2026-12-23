# runs a mutated in-memory copy of the repo's b5_flow.py (the repo file is not changed). usage: run.py NAME [b5_flow args]
import sys, os
name = sys.argv[1]
P = "/home/sprite/w366r/solver/proof/"
src = open(P + "b5_flow.py").read()
if name == "jacCC":          # the C <- C block of dF/dY dropped, both in the series and in the cell matrix
    a = src.count("A[IDX[(\"C\", k)], IDX[(\"C\", j)]] = col[k]")
    b = src.count("A[IDX[(\"C\", k)]][IDX[(\"C\", j)]] = col[k]")
    assert a == 1 and b == 1, (a, b)
    src = src.replace("A[IDX[(\"C\", k)], IDX[(\"C\", j)]] = col[k]", "pass").replace("A[IDX[(\"C\", k)]][IDX[(\"C\", j)]] = col[k]", "pass")
elif name == "junction":     # the ray ends at 0.1% beyond u*, the arc starts at u*
    old = "self.Ua, self.Uu, self.u = 1 / arb(z0), 1 / arb(ustar), arb(ustar)"
    assert old in src
    src = src.replace(old, "self.Ua, self.Uu, self.u = 1 / arb(z0), 1 / (arb(ustar) * arb('1.001')), arb(ustar)")
elif name == "dropP":        # P <- Phi coupling dropped
    old = "A[IDX[(\"P\", j)]][IDX[(\"F\", j)]] = iz / 2"
    assert old in src
    src = src.replace(old, "pass")
elif name == "sym":          # the tail ratio of the series disc: Rc = 0.5 h (inside the panel)
    pass
elif name != "none":
    sys.exit("unknown")
sys.argv = ["b5_flow.py"] + sys.argv[2:]
g = {"__file__": P + "b5_flow.py", "__name__": "__main__"}
sys.path.insert(0, P)
os.chdir(P)
exec(compile(src, P + "b5_flow.py", "exec"), g)
