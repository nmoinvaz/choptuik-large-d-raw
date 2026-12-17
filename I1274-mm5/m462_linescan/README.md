# I1274-mm5/m462_linescan: F(z66; D_j) on a fine D line, j = -20..20 (check only, no solve)

Machine mm5 (Mac mini M5 Pro). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (t5 order m462, beside the m455 gamma run).
Written 2026-12-17 13:37 UTC, before any kernel evaluation of this folder. The protocol and `forecast.md` are pushed before the first evaluation; `lscan.py`
(the analysis, with its selftest) is written during the evaluations and pushed before any new vector is read (the evaluation lines show only max abs F).
Held by t5, not run: (1) the NaN-edge bisection, (3) the decimals series.

## Question (t5, m462)

m460: d6 of the residual vector at fixed z and plan reads 5.5e-4 (step 2^-18) and 9.0e-4 (step 2^-17), ratio 1.63, where a smooth F gives 64. But the
stencils reach +2.3e-5 toward a NaN edge at D66 + (3e-5..6e-5), the size of W66's chart margin (6.57e-5): a smooth F that bends fast there would also
read badly. Steps 2^-20, 2^-19 and 2^-18 on one line of 41 vectors separate steep-but-smooth (ratios near 64) from non-smooth (ratios near 1).

## Protocol

| item | value |
|---|---|
| state z, plan, chart, match node | as m460: W66r's npz bit for bit (sha256 c44820ac6ae2c656b62377877a0345fcaa7ab02c99bf2e7ef7399a087c6c8281, checked at every evaluation), stored plan, designed chart, match node 6, through `rii.build()` unchanged |
| D_j | D66 + j 2^-20, j = -20..+20 (dD = 9.5367e-7, span -1.9e-5..+1.9e-5, inside the finite range of m460: +3.05e-5 finite, +6.10e-5 NaN); every D_j is exactly a double |
| evaluations | 42: `k0` (j = 0, pipeline check), `ctl` (z + w late at D66, the control), then j = -1, +1, -2, +2, ..., -20, +20 (`run.sh`), 4 threads, nice 10, about 47 s each |
| glue | `dscan.py` here = m460's (sha256 prefix 5ebcdd44c57125da) plus series f and the default vecdir; sha256 prefix 5483c87ea9388285; the walk's code is untouched |
| vectors | `~/Source/i1274-scratch/m462_vectors/<name>.npz` (hi, lo; sha256 in `evals.jsonl`) |
| pipeline check | max abs F at j = 0 within 2e-3 of 2.745e-28, else `run.sh` stops (its mutation, D + 2^-40, was shown to fire in m460) |
| stop rules | an evaluation with a non-finite entry, a missing EVAL line, or a failed pipeline check |

### d6 (the analysis, `lscan.py`, exact)

| item | value |
|---|---|
| d6 at stride s | -F(c-3s) + 6 F(c-2s) - 15 F(c-s) + 20 F(c) - 15 F(c+s) + 6 F(c+2s) - F(c+3s), exact (integers of hi + lo), per entry |
| strides, steps | s = 1, 2, 4: steps 2^-20, 2^-19, 2^-18 |
| centre | c = 0 (the stencils span +-2.9e-6, +-5.7e-6, +-1.1e-5). The s = 4 stencil is m460's series d, so its d6 must equal `m460_dscan/d6_d.npz` exactly |
| blocks | n6.a, n6.c, n7.p, n7.m, and the largest other block (by max d6 at s = 1, and the next four listed) |
| per block | max and 2-norm of d6 at s = 1, 2, 4; ratios R21 = d6(s=2)/d6(s=1) and R42 = d6(s=4)/d6(s=2) |
| floor | a ratio is not read when the numerator or the denominator is below 1e-24 ("at the floor") |

### Reading rule (t5's, with the bands written now)

| R21 on the max-norm and on the 2-norm (R42 read the same way for the next scale) | reading at the smallest steps |
|---|---|
| both in 30..100 | smooth at that scale (steep, not jittering) |
| both in 0.3..3 | non-smooth at that scale |
| anything else, or the two norms disagree | between: reported with the numbers, no verdict |

### Jumps

For each of the 320 entries of block n6.a: the first difference D_j = F(j+1) - F(j), j = -20..19. An interior step (j = -19..18) is flagged
when \|D_j\| >= 1e-10 and \|D_j\| > 10 \|D_(j-1)\| and \|D_j\| > 10 \|D_(j+1)\| (the edge steps have one neighbour and are flagged on it). Reported: the count, where in j, which entries.
Because white noise also produces such flags (the ratio of two noise differences is heavy-tailed), the same rule is run on a planted white-noise block of the same size
(selftest): the null count N0. Observed flags at most 2 N0 and spread over j = no jump; flags clustered at one j (at least 5 times the mean per j) or one step with ratio at least 100 = a jump there.

### Control (t5's)

The same d6 with the j = 0 vector replaced by `ctl` (z + w late at D66; the z + w state of m457 / m460, re-evaluated here). As ordered: the whole-vector max-norm d6 at s = 1 must
rise by at least 10x over the base, else the measurement says nothing. The d6 change equals 20 (F(z+w) - F(z)) exactly, so I also read the rise at the entry of its
largest increment (n5.a 29, 1.6e-4 in m460): that entry's d6 at s = 1 must rise by at least 10x over its base. If the as-ordered rule fails while the entry rule passes (a
jittering base is larger than 1.6e-5), I report both and stop.

### Cross-checks that can fail (`lscan.py`)

- vectors at j = -12, -8, -4, 0, 4, 8, 12 are bit-identical (hi and lo) to m460's d_m3..d_p3 and `k0`, and `ctl` to m460's `ctl`;
- the s = 4, c = 0 d6 equals m460's `d6_d.npz` entry for entry;
- every vector is finite and has 29,441 entries.

Any failure: rc non-zero, no verdict.

### Selftest (no kernel; `lscan.py --selftest`, mutations `--mutate=nostride|nojump|noctl|nobit`)

Planted: a degree-6 monomial in j (R21 = R42 = 64 exactly), white noise (ratios near 1; also gives N0), a step at one j of one entry (flagged at its j), a control on a smooth and on a noisy
base, and a one-bit change in a low part (the bit-identity check must fire). Each mutation makes its own check fail.

### Supplementary, not part of the order (labelled post-hoc in the results)

d6 at s = 1 over every allowed centre c = -17..17 (whole-vector max norm and block 2-norms: is the jitter uniform in D or localized?), and the first differences of entries n6.a 29 and 169 over j.

## Evaluations

(`eval.log`, `chk_<name>.log`, `evals.jsonl`; filled after the run.)
