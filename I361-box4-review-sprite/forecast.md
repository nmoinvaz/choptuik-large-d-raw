# Forecast (written 2026-12-25 12:2x UTC, before any run)

Z = 0.9589 leaves 4.1%. Two places an error is most likely:

1. **High harmonics, 0.9499, largest near D = 200.2.** It is a sup over e of a bound built from norms raised by `grow`
   for the node's neighborhood and from weighted norms Op_sigma. Two ways to be wrong: the weights (sigma, x, y)
   chosen at a node are valid only if the raised norms contract with them over the whole neighborhood, and the
   per-node maximum is a bound between nodes only if the neighborhood raise is applied to every norm in the formula
   (including e itself, which in the formula min(1, (2p+1)/x) is at its largest end of the neighborhood). At the first
   node, e is largest/smallest of the box; a quantity monotone in e must be taken at the end of the neighborhood.
   Forecast: finds a number below 1 (I expect the bound to stand), but the margin of the formula for the "e" term at
   the end of the neighborhood is where a smaller number than mine would show.
2. **The join: factor of the near columns (1.148) and the nodes' rounding.** d = 18 against N = 55 gives cos(pi 18/110);
   the rounding of the nodes costs dN 2^-30 on the cosine only if the rounding is of s, not of e. If it is of e
   (h = 8.4e-4) the cost is 1/h larger. Also the eps from the ellipse bound B: B comes from `grow` on the ellipse of
   half-axis sum 5, where the poles/contraction conditions are closest (e' near the ends); and the 2% margin on q
   (`nk_box.py margin`, "running; no result yet" in A_all.md) which the 4% of Z does not obviously cover.
Expected: my own join gives Z within 1e-3 of 0.9589 or above it only through the rounding or the margin; verdict: stands
for every D in [200, 299.6]; findings are wording/gap rather than wrong bound. Score at the end.

## Forecast 2 (12:40 UTC), before the runs of this part
- wide (my own bound, 18 points at nodes 0-4 and 54, 4 procs, ~10 min): expect mine below the program's at every point, by 0.5-4%; the program takes its weights from a smaller set.
- curv (finite differences of G = cZ, 5 directions, 11 solves, ~4 min): expect |X'A| times my estimate between 1e8 and 3e9, below C = 5.66e9 (the program's C is a Cauchy bound with a free radius, so larger than a diagonal second difference).
- margin (author's nk_box.margin on node 0, 1 process, unknown time, forecast 2-10 min): expect the largest rise at 1.0000x, far below 1.02 (E's ball has radius <= 1e-9).

## Score (13:20 UTC)
- Forecast 1: the near-column join reproduced the program's 0.9589 exactly (mine 0.9589; X'F mine 1.253e-14 with each node's tau, 1.460e-14 with the
  largest, the program's 1.46e-14): hit. The rounding of the nodes is of s: no cost. The 2% margin was the open item: no log for range 4; closed by the
  assert eps < 1e-9 and the bound of `review_box4.py margin` (rise 1 + 1e-12): hit as a place of doubt, not as an error. The high harmonics stand: hit.
- Forecast 2: wide, mine below the program's by 0.3% to 3.3% at all 33 points: hit (I had said 0.5-4%). curv: 1.7e6 to 5.0e6 after times |X'A|,
  below the 1e8-3e9 I forecast: miss by a factor 20 (the program's C is a Cauchy bound, three orders above a second difference). margin (author's
  program, node 0): forecast 2-10 minutes, not finished at 18 minutes: miss; stopped.
