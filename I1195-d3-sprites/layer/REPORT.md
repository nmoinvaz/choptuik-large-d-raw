# REPORT: the solution near the center as D falls to 3 (#1195, #1328)

Branch `wip/i1195-layer` from 9b5f8cc20. Started 06:29 UTC, finished 07:05 UTC (`date -u`). Note `notes/LOW_D_LAYER.md` (150 lines),
script `solver/rt/rt_d3_layer.py`, `solver/rt/data/rt_d3_layer_shape.csv` (280 rows), `solver/rt/data/rt_d3_layer_collapse.svg`,
six text changes in `notes/LOW_D_AT_3.md`. Forecast and score: `~/out1195lay/forecast.md`.

## Verdict (numerical evidence, 40 states at M = 128, eps 0.0332 to 0.00247)

- **A spot, not a strip, and not yet scale invariant.** d3 at the center is localized in t (hw 0.83 → 0.47 of 2π) and in ξ (0.084
  → 0.057). Height 4.2 → 11.8 (overall eps^−0.40, the note's −0.38 holds). Widths fall as eps^0.22 (t) and eps^0.15 (ξ) overall, with
  local exponents rising to 0.64 and 0.28. Height × hw_t is 5.33, 5.57, 5.65, 5.48 over the last four of 12 eps: flat to ±3%.
- **The layer's rows have no eps, W or μ.** Terms with eps, W² or no t-derivative are at most 5% of their row at eps 0.00247. The
  reduced rows (scale invariant, X = ξ/μ) miss the full ones by 2% to 13% (3% to 22% at eps 0.033). They have three free functions
  d_i(t, 0) and no root to name or compute by itself; no law for the exponent follows, so step 6 was not run and nothing is predicted.
- **The growth of ∫(s2 − s3) is not at the center:** 84% of its rise (0.956 from eps 0.033 to 0.00247, mean over t at ξ = 0.925)
  is at ξ 0.3 to 0.5, where W has a pulse (peak ξ 0.37 → 0.51, height 4.4 → 9.9); 9% is at ξ < 0.1. The identity holds on the fields to
  3.6 × 10⁻⁵.
- **W = a/ξ (a² = 8 μ²) appears nowhere** (no ξ interval of 0.1 with |ξW|/a within 10% of 1 at every t).
- **Forecast score:** spot right; widths exponent wrong in size; step 5's "growth at ξ < 0.3" wrong.

## Commits (patches in ~/out1195lay/patches/)

```
55f573551 notes: index LOW_D_LAYER
2c692bd4c notes: LOW_D_LAYER, the shape of the growth at the center; strip prints top modes
4d1a1cc98 notes: LOW_D_AT_3 text changes from the review, newer Delta values
d2b310f6d rt_d3_layer: overall exponents and the products of height and width
fe3e2038c rt_d3_layer: strip measurement, figure of the collapse, docstring
cc47e7c52 rt_d3_layer: collapse, terms, reduced rows, identity and outer-form checks
6bb37acfd rt_d3_layer: shape table of the layer for every state
161ae198a rt_d3_layer: integrator in xi between nodes, series at the centre, landing check
```

## Commands (root of the worktree; `( ulimit -v 4500000; nice -n 10 ~/venv/bin/python solver/rt/rt_d3_layer.py ... )`; logs `~/out1195lay/logs/`)

| command (STATES = the 38 walk states and the 2 in new/) | exit | decisive line |
|---|---|---|
| `land STATES` | 0 | worst relative miss 6.6e-9 (tolerance 1e-8; the series from node 0.05 at eps 0.0047, tail 2e-7); node to node at most 2.8e-10 |
| `land --mutate=coef` / `series` / `tol` | 1, 1, 1 | misses 2.9e-3, 7.0e-4; tolerance 1e-15 against 1.3e-12 |
| `shape solver/rt/data/rt_d3_layer_shape.csv STATES` | 0 | 280 rows; a second run is byte identical |
| `exps solver/rt/data/rt_d3_layer_shape.csv` | 0 | d3 height overall −0.396, hw_t 0.222, hw_ξ 0.148; height × hw_t 5.33 5.57 5.65 5.48 |
| `collapse STATES` | 0 | d3, the four eps 0.00502 to 0.00247: t 0.135 (rms 0.044), ξ 0.074 (0.033); the four lowest 0.039, 0.012 |
| `collapse --mutate=widths` | 1 | the test of the spread fails |
| `terms STATES` | 0 | each dropped term below 0.06 of its row at eps 0.00247 |
| `reduce STATES` | 0 | largest miss at the lowest eps 0.143 (< 0.25); d3's rows' miss 0.222 → 0.132 |
| `reduce --mutate=reduced` | 1 | s2's miss 0.62 |
| `identity STATES` | 0 | max \|L − R\| 3.57e-5 (< 1e-4) |
| `identity --mutate=identity` | 1 | max difference 8.03 |
| `outer STATES` | 0 | longest interval at every t 0.000; at one t 0.300 |
| `outer --mutate=outer` | 1 | planted interval 0.300 found |
| `strip STATES` | 0 | Im t of the nearest singularity of d3(t, 0) 0.49, 0.32, 0.23 (eps 0.021, 0.005, 0.00247); top modes 5e-11 → 8e-7 |
| `plot solver/rt/data/rt_d3_layer_collapse.svg STATES` | 0 | the figure (3 panels: raw t-profile, scaled t, scaled ξ) |
| `wrap_prose.py --since 9b5f8cc20` | 0 | 0 of 201 files gained prose lines over 120 |
| `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check` | 0, 0, 0 | 0 broken of 1850 links; check: pass |
| `solver/proof/check_la_sites.py` | 0 | 0 left, 0 stale exemptions |
| `check_csv_makers.py` | 0 | 333 tracked CSVs, 278 named by a script |

Seven mutation controls, each exit 1 (above). The script needs no 80-bit `np.longdouble`. Maximum 4 processes at once, 4.5 GB cap,
no run over 2 minutes except `reduce` (about 2.5 minutes). The SVG parses (xml) but I could not render it here: no renderer on the
sprite, so the layout was checked only from the text coordinates. The graph-data rule of a "better" arrow was not applied: no axis
has a better direction.

## Not done

- Step 6 (a prediction of Δ): not run, no derived exponent (note, section 6).
- No M = 192 shapes (the 192-point states are not on the sprite); W's pulse (hw_t 0.44, top modes 8 × 10⁻⁷) is the least resolved.
- The identity stops at ξ = 0.925 (the last node); nothing was integrated into the light cone.
- No derivation of the matching between the spot and W's pulse, so the width exponents are measured, not derived.
- The collapse control is weak in ξ: d3 scaled with W's ξ-widths is as good as with its own (1.01×).

## Anything wrong in the notes (reported, not fixed except the six text changes)

1. LOW_D_AT_3_review.md section 4 says the log growth "is carried by a layer": on the fields 84% of it sits at ξ 0.3 to 0.5, 9% at ξ < 0.1.
   The text I put in LOW_D_AT_3.md (bullet 3) says only that the integral grows like 2 μ ln(1/eps), and points to LOW_D_LAYER.md.
2. LOW_D_AT_3.md section 6 "a centre layer of width about eps^0.3": the measured widths are eps^0.15 (ξ) and eps^0.22 (t) overall.
   I wrote it as "a reading, not a result" as the review asked; the measurement is in LOW_D_LAYER.md.
3. The review's "W is 2.1 at ξ = 0.3 (eps 0.0026)": my largest |W| over t at ξ = 0.3 is 1.9 at eps 0.00247 (another eps; not a clash).
4. The review's rows of 9 newer solves (eps 0.002559, Δ 2.3175) and the 192-point values of the task text are not in the repository; the
   values quoted in LOW_D_AT_3.md for them come from those messages. My M = 128 states give Δ 2.18570 (0.003122, against the 192-point
   2.18570 at 5e-12), 2.357413679087 (against 2.357413678009 at 192) and 2.387329921883.
5. The rt_d3_profile.csv "node1" is 0.05 for eps ≥ 0.0047 and 0.02 below; the series of the first node does not converge at 80 terms for
   0.0047 to 0.0057 (tail 2e-7): relevant to anyone using that node.
6. The task text names eps^−0.38 as "max |d3(t, 0)|": it holds (overall −0.396 on the 12-eps selection).

## Proposed findings row (389 characters; numerical evidence)

#1195/#1328 growth near the center, 40 M 128 states, eps 0.033 to 0.00247: d3's spike at xi = 0 is a spot (t half-width 0.83 -> 0.47, xi 0.084 -> 0.057, height 4.2 -> 11.8, eps^-0.40); height x t-width flat to 3% over eps 0.005-0.0025. Rows reduce to a scale-invariant system without eps, W, mu (misfit 2-13%). Growth of int(s2-s3) sits at xi 0.3-0.5. Numerical evidence; no law for Delta.

## Proposed issue comment

Branch `wip/i1195-layer` (notes/LOW_D_LAYER.md, solver/rt/rt_d3_layer.py, solver/rt/data/rt_d3_layer_shape.csv, rt_d3_layer_collapse.svg).

- **Fields between nodes.** My own integrator (spectral in t, DOP853 in ξ, the series at ξ = 0) lands on the stored nodes of all 40 states to 2.8e-10 at most (1.3e-12 at the lowest eps; tolerance 1e-8 fixed first; 3 controls exit 1).
- **Shape (numerical evidence, M 128, eps 0.033 to 0.00247).** The growth of d3 at the center is a spot in (t, ξ), not a strip: half-width in t 0.83 → 0.47 of 2π, in ξ 0.084 → 0.057, height 4.2 → 11.8 (eps^−0.40 overall). The widths fall slower than the height rises (eps^0.22 and eps^0.15 overall; local exponents 0.08 → 0.64 and 0.09 → 0.28). Height × t-width is 5.33, 5.57, 5.65, 5.48 over the last four of 12 eps (flat to ±3%); height × ξ-width keeps rising (0.58 → 0.67). Collapse of d3 over eps 0.005 to 0.0025: spread 13.5% in t, 7.4% in ξ; with W's or s2's widths it is 2.4× and 3.0× worse in t, but not worse in ξ.
- **Terms.** In the spot, eps terms, W² terms and the terms without t-derivative are at most 5% of their row; the reduced rows (X = ξ/μ, W = 0, eps = 0) miss the full rows by 2% to 13% at eps 0.00247 (3% to 22% at 0.033), slowly falling. They are scale invariant and have three free functions d_i(t, 0): no solution to name, no derived exponent, so no prediction of Δ was made.
- **The identity** ∫(s2 − s3) = 2 μ ln(H/μ) holds on the fields to 3.6e-5. Its growth with falling eps (0.80 → 1.76 at ξ = 0.925) sits at ξ 0.3 to 0.5 (84%), where W has a pulse; 9% is at ξ < 0.1. This differs from the review's "carried by a layer".
- **W = a/ξ, a² = 8 μ², appears nowhere** (no interval of ξ of 0.1 with |ξ W|/a within 10% of 1 at every t).
- LOW_D_AT_3.md has the review's six text changes with the newer Δ values. Not done: Δ(3), a turn or a blow-up (none claimed); M 192 shapes; the identity up to ξ = 1.
