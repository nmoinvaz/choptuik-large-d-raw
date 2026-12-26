# #1331 (a) report: where solution 2's growing rates meet, and the rates at D 20.043653

Branch `wip/i1331-s2-rates`, worktree `/home/nathan/Source/choptuik-1331rates`, out `/home/nathan/Source/out-1331rates`,
raw `I1331-rates-dh610` (1a8566c0a). Machine dh610-fedora, at most 4 threads.

## 1. Verdict

The meeting D is **not found**, and the three-mode premise fails at D 20.043653. At M 64 and 48 the zeros of det M there
are a real rate (2.567642), a pair 2.0679 +- 0.7149i and a pair 1.5543 +- 0.3234i: five counted modes, all judged
physical (constraint falling with M), against three at D 8, 12 and 50. The upper two real rates do follow the forecast
to D 16.2684 (g = ((l3-l2)/2)^2 = 0.232, 0.145, 0.059 at D 8, 12, 16.2684, zero near D 19, centre 2.40), but nothing
sits near 2.40 at D 20.043653. Neither pairing gives one smooth curve of g (largest leave-one-out miss 1.48 and 1.49,
bar 0.05). The box did not close. Acceptance is not met except the control and the script's mutation.

## 2. Commits

| hash | title |
|---|---|
| 4b126e955 | rt: add rt_pair_split.py for solution 2's upper rates (first version, superseded) |
| 6219cf9fe | rtshoot: add solution 2's modes at D 20.043653, M 32, 48 and 64 |
| 7b66501e9 | rt: add rt_pair_split.py for solution 2's growing rates and their pair (rewrite; its title should say "rewrite") |
| 878de75cb | rt: report solution 2's rates at D 20.043653 and the failed pair fit (NEAR_SECOND.md section 1, 25 lines added; SOFTWARE.md folder list by make_doc_index) |
| (last) | REPORT_1331rates.md |

`solver/rt/series_to_rt.py` is **not** committed: it exists only on `origin/wip/i1326-lowd-speed`; I used an untracked
copy.

## 3. Commands, exit codes, decisive lines

| step | exit | decisive line |
|---|---|---|
| build (`build.sh`, quick profile) | 0 | 12.5 min |
| control D 12 M 32 (`ctl_d12.sh`, `cmp_ctl.py`) | 0 | 1.3643211435, 2.0489209411, 2.8108949948 bit-identical to rt_modes.csv |
| series solve D 20.043653 (`ladder_newton_n` walk, M 25 J 160, 9 steps, 328 s) | 0 | Delta 2.313280324552 = `hp/delta_nodes.py 2 20.043653` to 1e-10 |
| `series_to_rt.py` M 24, 32, 48, 64 at D 20.043653; M 32 at D 16.2684 and 18.058 | 0 | resid max abs F 5e-10, constraint 1e-12; Delta 2.5100366019 and 2.4057324630 match hp |
| ellipses at M 32 (`e20_32.sh`), lift and refine at M 48 and 64 | 0 | table below |
| `rt_shoot_modes.py check` | **1** | pair 0.3807: M 64 minus M 48 is +2.1e-4 (bar 1e-6), constraint ratio 0.94 (bar 0.5); real 0.4727: +1.7e-9 |
| `rt_pair_split.py --without=1.5543` | **1** | largest miss of g 1.47554 (lower), 1.49070 (`--pair=upper`); g changes sign between D 12 and 20.0437 |
| `rt_pair_split.py --planted` | 0 | the curve finds g = 0 at D 22.0000, largest miss 0.00000 |
| `rt_pair_split.py --planted --mutate=pair` | 1 | largest miss 0.918 |
| wrap_prose --since origin/main, proof_status_lint, check_links, check_la_sites, check_csv_makers | 0 | each |
| make_doc_index.py check | 1, then 0 after `write` | pass |

Rates at D 20.043653 (rt_modes.csv; `rate` column, lambda = rate 4 pi / Delta):

| zero | M 32 | M 48 | M 64 | lambda at largest M | constraint M 32, 48, 64 |
|---|---|---|---|---|---|
| real | 0.4726654 | 0.4726643 | 0.4726643 | 2.567642 | 2.0e-2, 1.7e-3, 2.7e-4 |
| pair | 0.38085+0.13151i | 0.38080+0.13177i | 0.38067+0.13160i | 2.0679 +- 0.7149i | 9.7e-3, 8.7e-4, 8.2e-4 |
| pair | 0.28611+0.05994i | 0.28612+0.05954i | not run | 1.5543 +- 0.3234i | 1.5e-2, 4.8e-4 |

Zero-finder only at M 32 (no vectors, no constraint, not in the CSV): D 16.2684 real 2.159180, real 2.643498, pair
1.179740 +- 0.518872i; D 20.043653 a further 2.189481 -0.690101i. At D 16.2684 start 0.60 did not converge (30 steps).

## 4. Not done

- The box at D 20.043653 (rate 0.2 to 0.55, Im -0.2 to 0.25, M 32): stopped after 49 min, no result. M 24 is not
  compiled. The count of five is therefore not confirmed as complete.
- The meeting D to 0.1: not bracketed. Complex rates first appear between D 12 and 16.2684.
- Acceptance: the pair's rate is not at 1e-6 between M, the smooth curve does not exist, and the box did not close.
- M 64 of the 1.554 pair; constraint checks at D 16.2684; the 2.189 -0.690i zero.

## 5. Wrong or missing in the task text and notes

- t5's pairing of the upper two is right only up to D 16.2684. At D 20.043653 five zeros, not three, are physical.
- hp D 50 to 80 lists three growing modes; five at D 20.043653 is not explained (a pair that leaves, or hp's count is
  short).
- The RT solve of solution 2 above D 12 stalls (walk, staged newton: max abs F 1e-2 to 5e-2). The series route replaced
  it.
- `ladder_newton_n` converged only after a cubic guess in 1/(D-2) walked at M 25 J 160 (direct jumps of 0.17 in n
  diverged). `ladder_low.D_of` rounds D to 6 digits, so D 20.043653 needs `.8g`.
- The forecast's time for an ellipse (1 to 2 min) was off by 5 to 10.

## 6. Proposed findings row

numerical evidence: solution 2's upper two real rates close linearly in g to D 16.27 (g 0.232, 0.145, 0.059), but at D
20.043653 rtshoot finds five physical zeros (real 2.5676, pairs 2.068 +- 0.715i and 1.554 +- 0.323i), not three; no
smooth g curve through D 8, 12, 20, 50; meeting D not found.

## 7. Proposed issue comment

#1331 (a): not resolved. Upper two reals approach as forecast to D 16.27 (g 0.059, zero near D 19), but at D 20.043653 the rtshoot zeros are a real 2.5676 and two pairs, 2.068 +- 0.715i and 1.554 +- 0.323i (M 48 to 64; the box did not close, so the list may be incomplete). No smooth g curve joins D 8, 12, 20 and 50. Next: close a box at D 20.043653 and 16.2684, and compute D 17 to 19.
