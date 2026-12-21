# I1324-win2: counts of the complex growth rates of the D = infinity inner models, M = 1, 3 and 5

Machine: win2 (Windows 11, Python 3.14, numpy 2.5.4, scipy 1.18.1), 2026-12-21.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1324
Code: `solver/inner_pert/growth_count.py`, branch wip/growth-count d798db2f (`checks/`: 3d87710f and b5491b0b; `readout/`: b5491b0b).

- `cM_PARITY_XI1.{json,log}`: `count M --box=-0.5,8,0.5` at xi1 0.2 and `--box=-0.5,11.5,0.5` at 0.17, `--n=32`.
- `plM.{json,log}`, `pl5e`: the same with a planted pair at 3 +- 0.7i.
- `rM_XI1`: `root`, lam*; `e1_XI1`: the decaying pair of the opposite parity at M = 1.
- `n1_XI1`: the jump's nodes, which move with xi1 and are no rates.
- `{odd,even}{3,5}w.json`: boxes to Re lam 16 at xi1 0.2; the even ones count two nodes each.
- `readout/`: roots at more xi1. At 0.12 and 0.14 the start 11.9 is far from the node (near 20 and 17) and Muller did not
  converge.
- `checks/`: `check M`. M = 3 passes and its `--mutate=reflect` (`check3r`) fails. At M = 5 |det S(0)| misses its bar of
  1e-4 in all but one of the settings (`check5`, `c5a` to `c5d`). `c7`: M = 7, out of double precision's reach.
