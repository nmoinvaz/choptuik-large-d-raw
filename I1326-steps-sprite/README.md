# I1326-steps-sprite: the growing-mode counts of growth_count.py again in finer steps

Machine: Fly sprite (x86-64 Linux, 8 cores), 2026-12-25 03:35 to 03:41 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`solver/inner_pert/growth_count.py count M --box=-0.5,8,0.5 --xi1=0.2 --procs=2` at main 1f523d62, with `--dmax=0.2` for m1odd, m1even, m3odd,
m3even (first zero) and m3z2odd, m3z2even (second zero, A and omega rounded to 9 decimals). The files `exact_*` have the second zero's input
`--x=3.770594580562508,1.12859250461275,0.28036654628721996,0.010353516673120233` at `--dmax` 0.7 (coarse), 0.2 (fine) and 0.1 (finer);
`rounded_coarse` has the rounded input at 0.7.

Result: every count repeats, and the rounded input turns the second zero's count in the opposite parity from 0 to 3.
