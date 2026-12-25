# Reiterer–Trubowitz's equations at large D: the lost digits and the cure (#1328)

The shooting solver `rtshoot` (solver/rt/shoot; equations and tests in [RT_FORMULATION.md](RT_FORMULATION.md)) refused its
first Newton step at D 30, 40 and 100, even from a state that solves the equations to 1e−10.

**Verdict: cured. The solver walks from its own solutions at D 4, 6 and 10 to @TOP@, with no state of ours.** Every Δ on
the way agrees with hp/data/delta_all.csv to 6e−15 or better, which is within that table's own errors.

- **What loses the digits.** ω₄ at the center (`d4(0)`), harmonic by harmonic. A wave that comes in is focused there by a
  factor G, so the equations at the first node see `d4(0)` only through 1/G. At M 32 the smallest singular value of the
  Jacobian is 6e−4 at D 4, 3e−18 at D 15.5, 9e−40 at D 40 and 1e−57 at D 69.
- **A second loss was a defect.** The quad-double solves rounded the constants made from D, such as 1/(D − 3), to
  double-double. The error 1e−33, times G, moved `d4(0)` by 1.8e−12 at D 40 and Δ by 5.7e−16.
- **What cures it.** Newton without the weak directions: a truncated singular value decomposition (P. C. Hansen, BIT 27
  (1987) 534). The singular directions below a cut keep the start's values. The cut comes down in stages, each from the
  solution of the last. The constants now have the precision of the solve.
- **What the cure leaves open.** The directions left out are the high harmonics of `d4(0)`, 3.5 and up at D 100. They come
  from the start, that is, from the predictor. The table gives their number at each D and how far they can move Δ.

## The solve

    rtshoot predict START STATE... --to=D --by=D^-1/2 --taper=7
    rtshoot newton START OUT --prec=q --weak=72 --iter=4 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --chord=1e-20 \
        --cut=1e-10,1e-14,1e-18,1e-22,1e-26,1e-30,1e-34,1e-36,1e-20 --dirs=dirs.csv

Four choices matter. Each was found from a failure, recorded in forecast.md of the raw folder.

1. **The first cut is high.** The first step's error is the square of the start's error over the smallest singular value
   kept. With a first cut of 1e−20 it was 1e−12, and the constraint ended at 1e−14. From 1e−10 it is 5e−16, and the
   constraint ends at 1e−17.
2. **A new Jacobian near the solution** (`--chord=1e-20`). One formed at a start with error e shows no singular value
   below about e², so nothing seems to be left out.
3. **The last cut is high again.** The stages at 1e−34 and 1e−36 raise |F|. A last step at 1e−20 takes it from 1.9e−37
   to 1.35e−53 at D 40.02 and does not move Δ in 28 digits.
4. **The predictor uses fewer states for the high harmonics** (`--taper=7`). All 14 states multiplied the noise in the
   directions left out by 60 at each point.

## The constants of D

An independent program checked the correction at D 40.020065: 192-bit arithmetic, equations from the paper, no code shared
with `rtshoot`. For the state of the corrected build its largest mismatch is 3.4e−47, in every block. For the state of the
old build it is 1.0e−33 at the light cone and 3.9e−34 at the center, and nothing in the blocks between. That is where 1/(n + D − 2) and 1/(D − 3) enter.

The same walk with both kinds of constants, M 32 (solver/rt/data/rt_constants.csv; change = first minus second):

| D | Δ, constants in double-double | Δ, constants in quad-double | change |
|---|---|---|---|
@CONSTANTS@

At D 40.020065 hp without its pinned harmonics has 1.88845166449061539504027635 (folder `I610-mac`), 3e−23 from the
corrected value. delta_all.csv carries the bias of those pins there, 1.56e−15.

## The walk

M 32, start from the last 14 states of the walk itself, 4 threads of a machine shared with other jobs. *Left out* counts the
directions below the lowest cut. *Can move Δ by* sums, over them, residual / singular value × pull on Δ: a first-order
estimate, not an enclosure. The constraint is not imposed. Points at other D are in solver/rt/data/rt_large_D.csv.

| D | Δ | Δ − delta_all.csv | its err | left out | can move Δ by | constraint | s |
|---|---|---|---|---|---|---|---|
@WALK@

## Checks

@CHECKS@

## The forecast, scored

The reading of 2026-12-24 treated ω₄ as a free wave on a frozen background, a Bessel function of order (D − 3)/2.

| forecast | result |
|---|---|
| the loss is a focused wave, in `d4(0)` | right: the weak directions are harmonics of `d4(0)` at every D |
| it is in the top harmonics only; at 5.5 the factor stays below 1e4 | wrong: at D 58.5 harmonic 5.5 has 4e−40, harmonic 1.5 has 5e−30 |
| smallest singular value 1e−15 at D 20, 1e−19 at 30, 1e−21 at 40, 1e−23 at 60 (± 3 digits) | wrong: 6e−23, 1e−31, 9e−40, 1e−52 |
| falsified if it keeps falling at 1.1 digits per unit of D past 40 | it falls at 0.6 digits per unit from 40 to 69 |
| cure: solve for harmonics up to 10 of 16 only, smallest value 1e−15 or more | wrong: 1e−21 at D 30, and what the cut leaves in the equations, divided by that, is 1e6 and more |

The first measurement, on the mapped starts in double-double, seemed to fit better (6e−25 at D 30, 4e−27 at D 40). Those
starts' own errors had lifted the small values, as in point 2 above. The frozen background leaves out the blueshift of the
ingoing wave, which probably makes up the difference (not tested).

## Reproduce

Logs, states and the job files are in folder `I1328-large-dh610` of the raw-data repository.

    python3 solver/rt/rt_large_D.py ../choptuik-large-d-raw/I1328-large-dh610/log --write

It exits 0. With `--mutate=ref` (the reference moved by 2e−12) and `--mutate=dirs` (the controls read as solves) it exits 1.
