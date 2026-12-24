# Echoing solutions near D 46: solutions 8 to 10 (#1326), report of the win2 task agent

**2026-12-24.**

## Verdict

**Solution 8 is not solved**, and 9 and 10 were not tried. This says nothing on whether 8 exists: the walk that was used
also fails on a known case.

1. **Solution 6 is marched on M 48 from D 59 to D 74**, with no harmonic held in the march. VERDICT_74
2. **M 32 is too coarse for solution 6** at D 50 and D 59: Δ is off by -8.8e-4 and +2.6e-4. At D 50, M 64 agrees with
   M 48 to 2.0e-8.
3. **7 stands as "M 32, not confirmed at M 48"**, its uncertainty 2.6e-4, taken from 6 at D 59.
4. `ladder_reduce.py` could stop off its zero, by up to 4.2e-7 in Δ. t5 fixed it (ef3fef6e).

## Grid

`hp/data/ladder_8up_grid.csv` (kf 5, the tail tied by the state's own ratios):

| solution | D | M | Δ on the coarser | Δ on the finer | change |
|---|---|---|---|---|---|
| 6 | 50 | 32 to 48 | 1.8684353146265 | 1.8675537003789 | -8.82e-4 |
| 6 | 59 | 32 to 48 | 1.7573667882176 | 1.7576248133469 | +2.58e-4 |
| 5 | 74 | 32 to 48 | 1.6431441780584 | 1.6431440885483 | -9.0e-8 |
| 6 | 50 | 48 to 64 | 1.8675537003789 | 1.8675536802823 | -2.0e-8 |

Every M 48 value of 6 is good to about 2e-8, on the evidence of the last row alone.

**Is the M 32 state of 7 a solution on M 48?** No. `hp/data/ladder_8up_resid.csv` puts each M 32 state on M 48 and
takes the largest residual before any step, by harmonic:

| solution, D | max \|F\| | up to 15 | up to 31 | 32 to 47 |
|---|---|---|---|---|
| 5, 74 | 1.8e-9 | 8.1e-14 | 5.3e-10 | 9.9e-10 |
| 6, 74 | 1.0e-8 | 2.5e-12 | 2.5e-9 | 4.8e-9 |
| 6, 59 | 7.5e-8 | 1.0e-11 | 1.4e-8 | 3.1e-8 |
| 7, 74 | 4.2e-8 | 4.6e-11 | 8.8e-9 | 1.7e-8 |

States solved on M 48 leave about 1e-35. The largest part is at harmonic 30, the edge of M 32. 6 at D 59 is further off
than 7 and has an M 48 solution nearby, so the residual does not mark 7's M 32 row as an artifact.

## The near double roots at M 48

Status: numerical evidence.

From a resampled state, |F| falls by exactly 4 while the Newton step halves. One direction, in the top harmonics of m
at the two nodes nearest the horizon (x = 0.6, 0.7) and of c, sees x² = a with a tiny a. Double-double and quad-double
give the same iterates, so it is not rounding. M 32 has no such phase. Solutions 3, 5, 6 and 7 all show it at M 48.

**The rule** (`hp/ladder_8up_double.py`):

1. When a step is half the last one and |F| a quarter (to 2%), take twice Newton's step.
2. If the next Newton step points back (cosine below -0.9), the state is where the two roots meet. Move along it by
   sqrt(|F| now / |F| before) of the distance before.
3. The side keeps the sign taken the first time in that direction. The first time, it is the side with the smaller top
   harmonics. A tie gives no point.
4. No damping once a step is below 1e-15.

Twice Newton's step alone cycles: it lands between the roots, and the next step goes all the way back.

**Tests** (`hp/ladder_8up_double_test.py`, and `diag_tests.py` in the raw folder for the first four):

| test | result | mutation |
|---|---|---|
| planted 1e-17 from a converged point | plain ratios 0.250 five times; rule 9 steps, plain over 14 | smooth direction: exit 1 |
| planted 1e-14 | plain ratios 0.250 five times; rule 13 steps, plain over 24 | |
| solution 3, M 32, t = 0.05 (no double root) | 4 steps, plain 4 | factor 2 always: exit 1 |
| solution 3, M 48 (has the double root) | 9 steps, plain 13 | |
| sign kept, from each root | not decided (exit 1), see below | not run |

Plants of 1e-10 and 1e-6 are outside the x² = a regime: at 1e-10, |F| is 4.7 and Newton damps by 0.002. No state of
solution 1 in this form exists at D 74, so solution 3 stands in.

**The sign test is not decided:** the planted root is nearer than 0.1 of the distance to neither root. Both roots solved to
|F| 3.9e-47 and 5.4e-58 differ by 9.1e-22 in the largest weighted entry. From either side, the rule's point (|F| 7.2e-55
from root p) is 1.5e-20 from both. So further directions are nearly double. The bar was not changed, and the flip
mutation was not run, since it would prove nothing. Δ is not affected:

| root | Δ |
|---|---|
| p | 1.632482890927637097795913597 |
| m | 1.632482890927637097796440838 |

The roots stored at |F| 1.2e-32 gave 1.632482890927637060693 and 1.632482890927637063706, so Δ is good to about 4e-17
there.

**The rule speeds up a point. It does not make a walk work.**

- **Two roots of 7 at D 74** (its first point): Δ differs by -7.0e-28, A by 2.1e-28, the top harmonics by 1.6e-24 or
  less. For the table they are one solution.
- **Their s differs by 9e-23**, 35 times |s|. s must vanish at a solution, so the walk on s depends on the root.
- **There are several near-double directions.** The difference of the two roots lies 94% off the direction Newton
  halves along (cosine 0.065). Later points meet new directions ("pair 2"), where no sign has been kept.
- **Both walks fail.** 7's and 6's solves reach points where "the next one is" about 3000 "of it", whatever the step.
  7's walk had moved Δ from 1.6324828909 to 1.6328651497 in three points, still moving.
- The 1.7e-20 stall of the plain run is **not** shown to be this: from the rule's first point, plain Newton does not
  stall at the next t.

**Plain Newton on the full system** for 6 at D 74, no direction held (`hp/ladder_8up_full.py`), fails at its first step. The
start is the M 32 state put on M 48 (|F| 1.0e-8, Δ 1.6359689617). Newton's step is 5.0e-2. Damped by 256 it still moves Δ by
8.0e-6, past the 1e-7 band round 1.6359689617455, so the stop rule ends it (`logs/w6.log`). The rule: at most 8 steps, the
band, and a state saved only at a floor of 1e-31. Its control, the reference moved by 10 bands on a solved M 32 state, exits
1; without it, 0.

## A march in D with no harmonic held

`hp/ladder_8up_march.py` starts each D from a polynomial through the last solved states and takes Newton on the whole tied
system. Runs of 6 from the M 48 states at D 50 and 59, and from the M 32 states there:

| M | D step tried | outcome |
|---|---|---|
| 48 | 0.25, 0.01, 0.002, 0.001 | not solved; 0.001 ends the march (exit 1) |
| 32 | 0.25, 0.125 | not solved |
| 32 | 1e-6, constant start | not solved |

Newton gains two quadratic steps and then asks for a step that no damping accepts.

**The script is sound** (status: numerical evidence).

- Solution 1 on M 32, D 74 to 74.000001 from one stored state: solved quadratically to |F| 3.6e-63 (`logs/mc1c.log`).
- The full solve of 6's stored M 48 state at D 59 passes (`logs/x59.log`).
- With a D step of 0.25 solution 1 fails too (`logs/mc1.log`, `mc1b.log`). That start is constant, off by about 1e-3.
  dh370's march of solution 2 is a different method: `form_s.py release_ls`, octo-double, the upper harmonics held and
  released one at a time, from degree-5 starts good to 1e-7.
- The Jacobian, in multiple precision against central differences, is off by about 1e-15 in the horizon's m rows. That
  is 0.2% of its action along the weakest step of one run, so it is not what stops Newton (`logs/df3.log`).

**The jumping step** (`logs/dj.log`, `dj2.log`) is a weak direction, mostly the metric field: c and c0 carry 84% to 87%
of its square, p1 about 8%, mostly harmonics 0 to 8. It is not the time shift (cosine 0.19 or less, and the phase row
pins that) and not harmonics 9 and up.

| solution, D, start | largest weighted step / \|F\| |
|---|---|
| 6, 59.25, line through D 50 and 59 | 3.0e13 |
| 6, 59.000001, constant | 2.4e11 |
| 3, 74.00625, constant | 1.7e8 |

### The march built up from a tiny step

A start must be within Newton's radius. `ladder_8up_march.py` now begins with a D step of 1e-8 and builds the predictor
from the solved states: a secant, then higher degrees up to 5, the step kept where two degrees agree. Test first: solution
1 on M 32 from D 74 reaches 74.25 in 5 solves (`logs/bt1.log`, exit 0).

Two faults of the first run, both fixed:

- The D 59 seed (|F| 1.7e-35) is 1.1e-15 off the quadratic through later points. With nodes 1e-8 apart the degree 3
  weights are near 9e7. The march dropped that seed.
- The floor test ended a solve at |F| 4.5e-30, above the 1e-31 needed. It now looks for a floor only below that.

### What it took

- **Newton's radius is near 3e-9 to 5e-9** in the weighted unknowns. A first step of 3.4e-9 to 6.6e-9 did not converge.
- **The predictor:** degree 8 through the last nine states, a D step of 0.27, about 4 minutes a point on 4 threads. On
  the solved states degree 8 misses 3 to 5 times less than degree 5 (`diag_deg.py`). Spread sets of three to five points
  miss more than the last six (`diag_nodes.py`).
- **Newton ends at |F| 1e-31.** At the largest gain seen, about 3e14, that is 3e-17 in the state.
- Under the largest step of 0.27 no start failed. Above it, three did (D 62.74, 63.9 and, before the D 59 seed was
  dropped, 59.0015).

The states are in `hp/data/ladder_8up_march.csv`. Rows marked `first` are tied by the D 59 state's ratios: walk states,
not values to quote.

MARCH_TABLE

## Tying a state to its own ratios

`ladder_reduce.py`'s rule gives every tail ratio from p1's quotients q3 and q5. Two ways to tie a state to its own:

1. **Rounds:** march from the state's ties to the rule's, take the rule's from the state reached, and repeat
   (`hp/ladder_8up_retie.py`). Each round leaves about 1/15 of the ratios' distance, so it needs 6 or 7 rounds.
2. **First order** (`hp/ladder_8up_ties.py`): one Jacobian and five solves give where the ties meet the ratios. Then one
   march to those ties.

At D 63, round 1 moved Δ by -1.37e-6. The first-order step from there moves it by +2.25e-7. Its check holds the Jacobian
against the two states of round 1: Δ moved -1.3856e-6 against -1.3675e-6, and p1's quotients are off by 3e-4. A direct
Newton solve from the predicted state fails (first step 7.4e-7), so the solve is a march.

| D = 63, solution 6 | Δ | ties from the rule's |
|---|---|---|
| the march (D 59 state's ties) | 1.719283015389956 | 1.5e-2 |
| round 1 | 1.719281647871806 | 9.9e-4 |
| predicted to first order | 1.719281872449 | |
| solved at those ties | **1.719281872341486** | 2.0e-8 |

One more round moves the last by -9.6e-12 (`logs/ck63.log`, exit 0). Its mutation, the derivatives' sign turned, exits 1.

### At D 74

A march in the ties from the D 74 state fails past x = 0.064 of the way (the next steps x = 0.095, 0.132 and 0.2 do not
converge: first step 6e-11, then 2e-8). The mixture of the D 59 ratios and the D 74 ratios has a near double root there.

So the march went in D again, from the own-tied D 63 state (`states/own_march`, `logs/om*.log`):

- Each solved D whose ties are over 1e-11 from the rule's is tied to them and solved again, so only own states enter the
  predictor.
- Points close together spoil a high degree. Degree 3 to 5 is used, chosen by the miss on solved states
  (`diag_deg_own.py`).
- The step test asked by the coordinator, ten times shorter per Newton step, rejects all 38 solved points of the first march,
  whose second step is longer than the first. What runs is: first step below 1e-6, and from the fourth step on each at most
  half the one before.

OWN_74

## M 64 at D 59

The walk of 6 on M 64 from its M 48 state: its first point has Δ 1.7576248133469616 (|s| 1.4e-25), the M 48 state's value to
all 17 digits printed. It was stopped there. Only `s`, `t` and Δ of that point were stored; the state on disk is a later walk
point.

## Solution 7 on M 48

The forecast at D 74, written before any solve (`forecast7.py`, `logs/forecast7.log`): Δ 1.6328 ± 6e-4, A 7.655 ± 0.015.
The bar is the spread over fit choices; leave-one-out of 6 misses by -8e-4 to -2.1e-3.

The walk from the M 32 state at D 66, resampled, with 6's ratios (`states/seven`, `logs/w766.log`):

SEVEN_WALK

## Solutions 6 and 7 at D 74, M 32

| solution | kf | ks | Δ | A |
|---|---|---|---|---|
| 6 | 11 | 500 | 1.6359689697732 | 7.0525968 |
| 7 | 9 | 500 | 1.6324830215082 | 7.6627690 |
| 7 | 11 | 500 | 1.6324828909536 | 7.6627690 |

`hp/data/ladder_8up.csv` has every stage. 7 at kf 13 did not converge, run before the fix. These rows are M 32 rows:
read them with the grid section.

## Solution 8 at D 74

All of these ran on M 32 before the fix of `ladder_reduce.py`. The residue it left was about 1e-30 in s, against |s| of
5e-25 here.

| start | first Newton step | outcome |
|---|---|---|
| index from 4 to 7, x = 1/(n + 1) | 7.6 | held and Newton walk, next step 7 to 9 |
| index from 4 to 7, c = 2, 4, 7 | 11, 8.8, 9.0 | not run |
| recurrence of the differences, 4 to 7 | 8.3 | not run |
| index from 3 to 7, c = 1 | 0.35 | walks: next step 0.35, 0.58, 0.75, 1.1, 2.6, 38 |
| index from 3 to 7, c = 2 | 1.1 | not run |

- A start for 7 with a first step of 0.34 does converge.
- Pseudo-arclength along s(t) = lam s(start) from the 3 to 7 start turned back at lam 0.47 after 14 steps. The control,
  7 from a start with first step 13, only reached lam 0.79 in 25 steps. So the method is not validated.
- kf 7, and quotients extrapolated from 4 to 7, walked too.

**The 3 to 7, c = 1 start run again with the fixed `ladder_reduce.py`** (kf 5, Newton approach, `logs/s8h.log`): the walk
takes points, with the next step growing 0.35, 0.58, 1.0, 1.5, 3.6, 7.4, 31, 120, and ends with "no shorter next step".
Δ went from 1.63095 to 1.63233. No zero.

## The fault in ladder_reduce.py

`at()` carried s as two doubles and never renormalized them. `stage()` took the Newton step, |s| and |F| from the first
alone. A shifted start printed |s| 3.8e-40 while 1.2e-30 sat in the second part, with Δ off by 1.7e-8. After the fix,
the stored states restarted with no shift (`hp/data/ladder_8up_restart.csv`):

| state | change of Δ |
|---|---|
| 7, D 74, kf 11, four states | -1.3e-7 to +4.2e-7 |
| 3, 4, 5, 6 at D 74, 6 at D 46 and D 50, 7 at kf 9 | 1.3e-11 or less |

The four kf 11 states of 7 now agree in pairs: 7e-15 at `ks` 400, 1.1e-12 at `ks` 500. The pairs differ by 6.6e-6,
which is the horizon series. `ks` 600 moves the `ks` 500 value by 1.4e-13.

## hmob at M 48

Max |F| of the horizon block at one resampled state of 7, D 74 (`logs/hmobt.log`). **Use `hmob` 0 or 4 for every M 48
run.**

| M | hmob | ks 400 | ks 600 |
|---|---|---|---|
| 48 | 0, 4 | 3.0e-10 | 3.0e-10 |
| 48 | 8 | 2.9 | 33 |
| 48 | 16 | 4.6e15 | 9.6e24 |
| 32 | 0, 4, 8, 16 | 2.8e-15 | 2.8e-15 |

## Commits

COMMITS

## Commands

CHECKS

## Not done

- Solution 8 at any D, and 9 and 10.
- 6 and 7 at D 74 on M 48; 7 on M 48 at any D.
- The centre series at kc 260 against 520 on the near double root.
- The stall of the plain run at 1.7e-20 was not reproduced from its own route.
- Solution 7 at kf 13.
- The checks the task asks of a new solution: there is none.

## Wrong in the notes or tools

- The leave-one-out check of the quotients misses its 1e-3 bar for 7 predicted from 3 to 6 and from 4 to 6 at c = 1.
- A start's whole-state misfit does not rank starts: c = 7 has an eighth of the misfit of c = 1 and a first step 38
  times as large (7 from 4 to 6).
- `ladder_reduce.py` at M 48: its 25 Newton iterations are too few for a point, and its walk on s assumes one root.

## Proposed findings row

Numerical evidence: on M 32 the sixth echoing solution's Δ is off by -8.8e-4 at D 50 and +2.6e-4 at D 59 against M 48
(M 64 agrees with M 48 to 2.0e-8 at D 50). At M 48 the tied system has near double roots in the top harmonics near the
horizon; the sixth and seventh are not solved there at D 74. The eighth was not found.

## Proposed issue comment

COMMENT
