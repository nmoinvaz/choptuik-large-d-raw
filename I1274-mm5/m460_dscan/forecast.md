# m460 forecast (written 2026-12-17 13:09 UTC, before the first evaluation; ranges, then scored)

Prior: m457 (|F(z+w)| = 8.152e-6, linear in w, no quadratic part), m456 (d6 of the states 1e-11..1e-10 in c0, 3e-4 in n6.p). Not
yet measured: how F depends on D at fixed z.

| quantity | forecast (range) | P(in range) | scored |
|---|---|---|---|
| pipeline check, \|F(z; D66)\| | 2.745e-28 (2.742..2.748e-28) | 0.95 | |
| mutation `mut`: \|F\| at D66 + 2^-40 | 1e-10 .. 1e-4 | 0.70 | |
| mutation check fires | yes | 0.99 | |
| max abs F(z; D_k) at k = +-1, series a | 1e-3 .. 10 | 0.70 | |
| reading of series a (max-norm d6) | smooth 0.35, intermediate 0.15, jittering 0.50 | | |
| if smooth: d6 max | 1e-28 .. 1e-20 (rounding floor) | 0.80 | |
| if jittering: d6 max, series a | 1e-6 .. 1e-3, centre 1e-5 | 0.70 | |
| series b has the same reading as a | yes | 0.85 | |
| d6(2dD)/d6(dD), if jittering | 0.3 .. 3 | 0.80 | |
| control d6 max, both steps | 1.55e-4 .. 1.7e-4 (20 x 8.152e-6 = 1.63e-4) | 0.75 | |
| control passes the rule (>= 1e-6) | yes | 0.95 | |
| series c has the reading of series a | yes | 0.85 | |
| top 20 of d6, if jittering | one or two blocks: n6.* 0.5, c0 0.2, p1 0.1, other 0.2 | | |
| each evaluation | 45 s (35..70), 73 s user, 0.55 GB (as m457's checks) | 0.80 | |
| all 21 evaluations | 16 min wall (13..30), user cpu 1,600 s (1,200..2,600), max RSS 0.6 GB | 0.70 | |
| exit codes | all 0 | 0.90 | |

Verdict mapping I will state (written now, before the data):

| series a, b reading | what I say |
|---|---|
| jittering, ratio near 1, control ok | F is not smooth in D at fixed z and plan: candidate 8 (a D-keyed input jitters), located by the top 20 |
| smooth, control ok | F is smooth in D, so the states' d6 is not from F; the noise is in the z the solves return (candidate 7 or a plan difference), and m457's \|F(z+w)\| needs another source |
| intermediate | reported as such, with the ratio, no verdict |
| control fails | nothing is said; stop and report |

## Added after the NaN (2026-12-17 13:18 UTC; before a_p2, a_p3 and series d, e are evaluated)

Seen so far: F(z66; D_k) is finite and smooth for k = -3..+1 at dD = 2^-15 (max |F| 1.356, 0.955, 0.4945, 0.4858 at k = -3, -2, -1, +1),
NaN at k = +2.

| quantity | forecast | P | scored |
|---|---|---|---|
| a_p2 and a_p3 both contain non-finite entries | yes | 0.90 | |
| a_p2: non-finite entries | few (1..2,000 of 29,441), not all | 0.60 | |
| blocks that hold them | n6.* or n7.* (the valley segment, match node 6) 0.40; horizon (n21.*, m_h, a_h) 0.30; other 0.30 | | |
| series d, e: all 14 evaluations finite | yes | 0.85 | |
| max abs F(z66; D_k) at k = +-1, series d | 0.0625 (0.04..0.08), about \|dF/dD\| dD with \|dF/dD\| 1.6e4 | 0.75 | |
| reading of series d | smooth 0.40, intermediate 0.15, jittering 0.45 | | |
| if jittering: d6 max, series d | 1e-6 .. 1e-3 | 0.65 | |
| series e has the reading of series d | yes | 0.85 | |
| control d6 max (d and e) | 1.55e-4 .. 1.7e-4 | 0.75 | |
| 14 evaluations | 11 min wall (10..16), user cpu 1,100 s, max RSS 0.6 GB | 0.70 | |

## Added before any d6 value was read (2026-12-17 13:21 UTC; series d is evaluating, no d6 has been formed)

a_p2 and a_p3: 1280 non-finite entries = exactly the four blocks n6.a, n6.c, n7.m, n7.p, all 320 entries each (the valley segment 0.005 to 0.02,
match node 6). The finite part of F there is smooth (max 0.0806 and 0.1213). So the valley segment's integration fails outright
between D66 + 3.05e-5 (finite) and D66 + 6.10e-5 (NaN). W66r's design (meta `design.model.margin` 6.57e-5; the chart is the stored,
D-independent `h`, `hp`) names a margin of that size.

If this is a singularity of F(z66; D) at a distance rho ~ 6e-5 from D66 (a pole, or a branch point), then F is smooth but not
polynomial, and the 6th difference does not sit at the rounding floor. For a pole with the observed dF/dD = 1.6e4 at the largest entry (n6.a 169):
d6 ~ 720 (c/rho) (dD/rho)^6 with c/rho = (dF/dD) rho ~ 1, i.e. 3e-5 at dD = 3.8e-6 and 1.8e-3 at 7.6e-6, ratio 64. That would read
"jittering" by size and "smooth" by scaling. So the ratio d6(e)/d6(d) is read first, as pre-registered (smooth: 64):

| ratio d6(e)/d6(d) | meaning |
|---|---|
| 30 .. 100 | smooth in D, with a nearby singularity setting the size; not a jitter |
| 0.3 .. 3 | jitter independent of the step |
| in between | reported as such |

The verdict mapping above is amended accordingly: "jittering" requires the ratio to be below 3 as well as d6 above 1e-8.
Forecast for series d, e on this: ratio in 30..100 with P 0.45; in 0.3..3 with P 0.30; in between 0.25.

## Scored (2026-12-17 13:32 UTC, after all 21 evaluations)

First set (13:09):

| quantity | forecast | read | scored |
|---|---|---|---|
| pipeline check | 2.742..2.748e-28 | 2.7447e-28 | hit |
| mutation `mut` max abs F | 1e-10 .. 1e-4 | 1.485e-8 | hit |
| mutation check fires | yes | yes | hit |
| max abs F at k = +-1, series a | 1e-3 .. 10 | 0.4945, 0.4858 | hit |
| reading of series a | smooth 0.35, intermediate 0.15, jittering 0.50 | undefined (NaN at k = +2); series d and e: jittering | the modal reading was right, on the replacement series |
| if jittering: d6 max | 1e-6 .. 1e-3, centre 1e-5 | 5.5e-4 (d), 9.0e-4 (e) | in range, 55x above the centre |
| d6(2dD)/d6(dD), if jittering | 0.3 .. 3 | 1.63 | hit |
| control d6 max | 1.55e-4 .. 1.7e-4 | 5.3e-4 (d), 9.4e-4 (e) | MISS: the forecast assumed a smooth base; the base d6 is the jitter itself |
| control passes the rule | yes | yes | hit |
| series b, c have the reading of a | yes | not run | not scored |
| top 20 of d6, if jittering | one or two blocks: n6.* 0.5 | all 20 in n6.a (and every other block 2,600x smaller) | hit |
| each evaluation | 45 s (35..70), 73 s user, 0.55 GB | 33..49 s, 75 s user, 0.555 GB | hit |
| all 21 evaluations | 16 min wall (13..30), user cpu 1,600 s (1,200..2,600), 0.6 GB | 19.2 min with my 2.5 min pause for the deviation (16.7 without), about 1,575 s user, 0.555 GB | hit |
| exit codes | all 0 | the first a_p2 exited non-zero (my own NaN assertion) | MISS |

The first set assumed 21 finite evaluations; the NaN at k = +2 was not forecast.

Added after the NaN (13:18):

| quantity | forecast | read | scored |
|---|---|---|---|
| a_p2 and a_p3 both contain non-finite entries | yes (0.90) | yes, 1280 each | hit |
| a_p2 non-finite entries | 1..2,000, not all (0.60) | 1280 | hit |
| blocks that hold them | n6.* or n7.* 0.40 | n6.a, n6.c, n7.m, n7.p, all 320 entries each | hit |
| series d, e: all 14 evaluations finite | yes (0.85) | yes | hit |
| max abs F at k = +-1, series d | 0.0625 (0.04..0.08) | 0.0623, 0.0622 | hit |
| reading of series d | smooth 0.40, intermediate 0.15, jittering 0.45 | jittering | hit (modal) |
| if jittering: d6 max, series d | 1e-6 .. 1e-3 | 5.5e-4 | hit |
| series e has the reading of series d | yes (0.85) | yes | hit |
| control d6 max (d and e) | 1.55e-4 .. 1.7e-4 | 5.3e-4, 9.4e-4 | MISS (same reason) |
| 14 evaluations | 11 min wall (10..16), 1,100 s user, 0.6 GB | 10.4 min, about 1,050 s user, 0.555 GB | hit |

Added before any d6 was read (13:21): ratio d6(e)/d6(d) in 30..100 0.45, in 0.3..3 0.30, in between 0.25. Read 1.63: the 0.30 outcome, not the modal one. The pole explanation I
raised there is out for the max norm; the entry of largest F (n6.a 169) does read like one (ratio 37).
