# Forecast (#1326, solution sheets), written 2026-12-24 13:25 UTC, before any method was run on real data

Known before (read from the repository):
- #1098: Delta_1's 1/(D-2) series has radius 0.053-0.059; the nearest singularity is on the negative real axis
  (Hermite-Pade: e = -0.0547), type not determined (pole string and square root both match).
- #1233 (F494): Taylor discs see only the cut below D = 3. #1236 (F937): Delta_1 at 13 complex D near 4 and 5 agrees
  with the cut formula.
- Data: Delta_1 on e in [1e-5, 0.96] at 1e-15 or better. Delta_2 on e in [1.25e-4, 0.0294], about 1e-10.
  Delta_3 on e in [7.8e-4, 0.0222], about 1e-8.

Where a joint branch point could lie and still be invisible:
- Any pair with solution 1: nothing with |e*| < 0.054 (Delta_1's series radius). Beyond it, invisibility is set by
  Delta_1 alone. Estimate from coefficient sizes (strength 0.07, error 1e-15, ~40 usable orders, rho >= 2.2):
  points with |e*| of order 1 or more, or close to the cut e >= 1, are likely invisible; inside about 0.3 visible.
- From Delta_2 or Delta_3 alone (interval of half-length 0.015, 10 usable orders or fewer): only |e*| < about 0.05 is
  visible. That is inside solution 1's radius, so the reverse forecasts (Delta_2 -> Delta_1) will mostly fail even on
  plants.
- Pair (2,3): only their two narrow tables; invisible beyond about |e*| = 0.04.

Forecast of results:
- Plants (a): the quadratic approximant fitted to Delta_1 alone finds e* for |e*| up to 0.1-0.3, not for |e*| >= 1.
- Real (1,2), (1,3): no second sheet matching Delta_2 or Delta_3; "no joint branch point in a stated region".
  Chance of "joined" at the real e = -0.055: 10%. Chance of "joined" anywhere else: under 5%.
- Real (2,3): undecided.
- Run time: each script under 10 minutes; all work within 4 hours.

## Pass criteria, written 2026-12-24 13:35 UTC, before any plant or real run of the methods

Plants (same D values and per-row errors as the real tables, noise added):
- (a) two sheets of one function, branch point(s) at a known e*: -0.0547 (real), -0.03+0.05i, 0.02+0.03i, 0.05+0.10i,
  0.10+0.30i, 0.30+0.80i.
- (b) two unrelated functions with the same cut e >= 1. (c) two functions with branch points at different places.

M1 (quadratic approximant fitted to one solution alone, second root read at the other's D). A fit is accepted when its
weighted rms residual is at most 3. R = rms(forecast - target) / rms(source - target).
- "joined": at least 3 accepted fits at consecutive degrees of one window with R < 0.01.
- "no": at least 3 accepted fits, none with R < 0.1. Otherwise "undecided".
M2 (poles of rational approximants of each solution, and of s and p): "joined" when both solutions have a pole within
10% of one point z at 3 or more degrees and neither s nor p has one there.

Pass: (a) "joined" with e* within 10% of |e*|; (b) and (c) never "joined". A method's region is the set of planted e*
it passes. A real-data "no" is claimed only inside that region. If a plant in (b) or (c) reads "joined", the method is
void. Any later change of a rule is recorded below as post-plant.

## Post-plant changes, written 2026-12-24 13:32 UTC, before any method was run on the real rows

What the plants showed (synthetic data only):
- The registered M1 rule (the second root forecasts Delta_2) fails: on plants with the real cut formula as shared
  part the second sheet is never recovered (R about 1 or more), although the branch point is found. It recovers it
  only for a plain rational shared part without noise. The rule's "no" also read "no" on a joined plant (a_fold,
  simple base), so it is withdrawn: no verdict uses R.
- M1 changed: variable with both cuts mapped away (left end e = -0.1 and -0.054), degree triples (n,n,n) and
  (k, m+k, 2m+k), k = 0, 2.
- New M1 rule: a "branch point of Delta_i" is a zero of Q^2 - 4PR with |Im e| >= 0.1|e| that recurs within 5% of
  |e| in at least 5 accepted fits of at least 3 degrees (zeros paired within 5% in one fit left out), at either left
  end. Seen on the first eight plants: found at a_03, a_04, a_11, a_32 and c; none for b; missed at a_85.
- Verdict logic: a joint branch point of (1, j) is a branch point of Delta_1. So "no joint branch point in region G"
  needs Delta_1's real rows to show none in G, where G is where planted ones are found. A found point is "joined"
  only if the other solution is shown to share it.
- Region grid, registered now: |e*| = 0.05, 0.1, 0.2, 0.3, 0.45 at angles 20, 60, 90, 130, 160 degrees, jump as the
  real difference (factor 1); then factors 1e-2, 1e-4, 1e-6 at |e*| = 0.1, 0.3. Found = within 10% of |e*|.
  Real negative e* is outside the rule; it is reported as undecided unless a plant there is found.

## Method 2's rule and the grid runs, written 2026-12-24 13:44 UTC, before the grids and any real run

- M2: poles off the real axis of [m/m] approximants in the variable with both cuts mapped away, residue above 1000
  median sigmas, recurring within 10% at 3 or more degrees; a point must appear with both left ends (a = 0.1 and
  0.054) within 10%. Seen on the plants: without the second condition the unrelated control gave a point.
- Both methods are judged by the same test: a point within 10% of |e*| from the planted e*.
- Grids: strong about 8 min, weak about 8 min, sparse about 3 min (4 processes). Expected: M1 finds factor 1 out to
  |e*| about 0.3, factor 1e-2 to 0.1, little below; M2 less; sparse tables see nothing beyond |e*| = 0.02.

## Grid scores and the reading of the real run, written 2026-12-24 14:07 UTC, before the real run

- Scores: M1 finds factor 1 at every angle for |e*| 0.01 and 0.02, at 20 to 90 degrees for 0.05 to 0.2, at 20 and 60
  degrees to 0.45; weaker factors reach less. M2 reaches less than M1. The 25-row tables (solution 2, and p) find
  none of 12 planted points. So the "out to 0.3" forecast was right on the right half plane and wrong on the left.
- A forecast I missed: the grids took 9.0 and 9.5 minutes, not 8.
- Reading, pairs (1,2) and (1,3): no recurring point of solution 1 inside the grid region = "no joint branch point in
  that region". A point of solution 1 inside it = "undecided" (solution j's table cannot confirm or refute it); a
  point within 10% of the #1098 singularity near e = -0.055 is solution 1's own and lies outside the region.
- Pair (2,3): "undecided", whatever the 25-row tables give.

## After the first real run, written 2026-12-24 14:22 UTC: two changes made after seeing real data

- The first real run gave two recurring points of solution 1 by M1, about 0.0272+0.0057i and 0.0142+0.0019i. Noise of
  1e-14 added to the rows removes both, and planted points at the same places survive noise of 1e-10. So a point now
  counts only if it recurs both without and with added noise of 1e-14, for plants and real rows alike.
- Added a third test, on the real axis: the polynomial degree of Delta_i - Delta_j on the rows of solution j. A join
  near those rows makes the difference singular there. A planted join is excluded if it does not fit at 2 degrees
  above the real difference's. Real degrees: 10, 8, 7 for (1,2), (1,3), (2,3).
- Reruns of the plant grids, 4 processes: ten runs of 3 to 9 minutes, about 45 minutes in all. Expected: the same
  region as without noise, smaller for the weak factors.

## Runs still to do, written 2026-12-24 15:11 UTC

The runs forecast at about 45 minutes took 48 (14:22:51 to 15:11:04, grids.log), as forecast. Left: the named grid and the near and strong grids
with bare plants (no pole at -|e*|), each without and with noise, and the difference test with both shapes. Forecast:
about 35 minutes; the bare plants are found at about the same places as the others, so the region does not change.

## The difference run again, written 2026-12-24 15:54 UTC

The second run computed and then failed writing its CSV (a column missing from the real rows; difference.log). The same
run again: about 11 minutes, as the failed one took. Bare plants should be excluded out to at least the same |e*|.
The runs before this one: 43 minutes (15:11:14 to 15:53:58, grids2.log) against 35 forecast. The bare near and strong
grids changed none of M1's angles.

## The (1,3) jump, written 2026-12-24 15:55 UTC

The grids planted the (1,2) jump only. Now the near and strong grids with the (1,3) jump, 1.7 times larger, each without
and with noise. Forecast: about 22 minutes; solution 1's branch point is found at every place it was for (1,2).

Scored 2026-12-24 16:38 UTC: 29 minutes (16:08:46 to 16:38:03, grids3.log) against 22. The quadratic
approximants find solution 1's branch point with the (1,3) jump at the same angles as with the (1,2) jump, out to 0.2.

Scored 2026-12-24 17:05 UTC, the 15:54 entry: the run took 14.3 minutes (15:54:21 to 16:08:40) against 11, over the
10-minute limit of one script, so it was split by pair (the three runs took 4.3, 4.2 and 4.2 minutes and give the same
rows as the one run). The second forecast was wrong: bare plants are excluded less far than the others (at |e*| 0.03
for (1,2), 2 angles of 5 against 4; at 0.02 for (1,3), 2 against 4; at 0.01 for (2,3), 3 against 5). The note quotes
the angles excluded in both shapes.

Scored 2026-12-24 17:14 UTC, the 13:25 entry: no pair reads "joined"; (1,2) and (1,3) read "no joint branch
point in a stated region" and (2,3) "undecided", as forecast. The plants on Delta_1 are found further than forecast on
the right half plane (0.45, against 0.1 to 0.3) and much less far on the left (0.02). The second root never recovers
a planted second sheet, worse than "mostly fail". All work within 4 hours was wrong: more than 4 hours from 13:15.
