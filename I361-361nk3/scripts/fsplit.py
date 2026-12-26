"""fsplit.py REPO_INNER_CONV CENTER.json [--blk=J,M,N] : the exact residual of an nk_second.py center, weighted l1,
split into the block, the rest of the center's box and what lies beyond the box."""
import json, sys, time
import numpy as np

sys.path.insert(0, sys.argv[1])
import nk_second as ns

args = [a for a in sys.argv[2:] if not a.startswith("--")]; kw = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--"))
d = json.load(open(args[0])); ns.S = d["S"]; ns.RHO = tuple(d["rho"]); cen = ns.load_centre(args[0]); t0 = time.time()
JB, MB, NB = (int(x) for x in kw.get("blk", "101,103,102").split(","))
e = cen.exact()
print(f"center J {cen.J} M {cen.M} ({time.time() - t0:.0f} s)")
for name, lim in (("FY", MB), ("Fc", NB)):
    F = ns.upper(e[name]); h = ns.hw(F); j = np.arange(F.shape[0])[:, None]; m = np.abs(np.arange(-h, h + 1))[None, :]
    box = (j < cen.J) & (m <= cen.M); blk = (j <= JB) & (m <= lim)
    print(f"  {name}: block {F[blk].sum():.3e}  box outside block {F[box & ~blk].sum():.3e}  beyond box in j {F[(j >= cen.J) & (m <= cen.M)].sum():.3e}  "
          f"beyond box in harmonics {F[m * np.ones_like(j) > cen.M].sum():.3e}")
print(f"  F_w {abs(float(e['Fw'].real.mid())):.3e}  ({time.time() - t0:.0f} s)")
