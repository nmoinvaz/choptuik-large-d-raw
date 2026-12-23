# Forecast (#1128 weak block)

## Step 3: powers, written 2026-12-23 before any weak block was computed
Seen before writing: section 16's sigma_min table of FACTORED_FORM_S.md (the task quotes it). Not seen: any S(n).

Fast mode at x_l: U = p + m = sigma/sqrt(n), sigma = z Q, Q ~ Phi ~ e^(-1/(2z)) z^G k, z = x^2/n, so U ~ E n^(-G - 3/2).
Scaled U rows carry sqrt(n), scaled p1 and Delta columns are O(1) in k. So S ~ E n^(-G - 1) Dk.
Forecast: M + 1 weak directions; each sigma_j(S/E) falls like n^-(Re lambda_j + 1):
  M = 3: 3.218 and 3.237 (two pairs)
  M = 5: 3.197, 3.207, 3.216 (three pairs)
approached like 1/n from above. Re lambda lie within 0.04, so the log-periodic part (periods pi/|Im lambda| in ln n)
moves singular values without moving the mean power. The M = 3 pairs' size ratio is a constant, not a power.

## Runs
- 15:35 block, 32 points, 6 processes: forecast 15 min, all points ok.
- Score, block (15:35): all points ok was wrong: the run took about 11 min (forecast 15) and ten points do not separate (gap under 10: grid points, D 700, D 1000).
- 17:44 compare, its three mutations (4 processes), then block and block --mutate=rows (6 processes): forecast 30 min. compare exit 0; second, lambda, grid exit 1; block exit 0 with the unseparated points not counted; rows exit 1.
- Score (19:34), the run of 17:44: forecast 30 min wrong, compare alone took 107 min (the second radius was 0.22 in the script, not 0.18), and compare and block then failed on an undefined constant of mine. No result from it.
- 19:34 the same chain plus exponents and exponents --mutate=coupling: forecast 35 min; exit codes as before, exponents 0, coupling 1.
- Score (21:00): the chain of 19:34 took 86 min (forecast 35; block, rows and exponents about 2 to 8 times slower than alone, the machine loaded); every exit code as forecast.
