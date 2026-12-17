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
