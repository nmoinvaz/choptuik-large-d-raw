# I370-dh170/rest verdict: #370's remaining items (findings 2 and 3, the M = 5 rerun, the stale guard log)

Task from t5 (Task D): finish #370 on a new branch from origin/main 619b84aa. Branch `wip/i370-rest` = 615b79d4 (three commits), worktree
`~/Source/choptuik-370rest`. Run on dh170, 2026-12-04 00:38 to 01:10 UTC, `~/Source/choptuik-large-d/.venv`, `nice -n 10`, python-flint
0.9.0 (FLINT 3.6.0). The criteria were written before each run (`README.md`); where a run showed a criterion to be wrong or a fixture
to be unfit, the README says what I changed and when. Logs and commands are in this folder.

## Verdict

All three items are done and every check I pre-registered passes except one that I got wrong (below). Findings 2 and 3 are now
in-script controls that each fire on an injected error, which the old script could not catch. The exact-form M = 5 rerun gives a
`Gslow_inv_max` of 1.11e3, 0.866 of I97's 1.28e3, and the reload of its saved B gives 1.11e3 again, so the 1.61e5 of the earlier
reload belongs to the old short-form B and its reload. The stored `fixed_point_guards.log` now has the 36 rows the script prints.

Three things went differently from what I wrote down first, all disclosed: the ball fixture had to be made narrower after its first
run; `--mutate=weyl` fires only one of the two Weyl tests; the reload is not bit for bit (1.7e-9 relative) and my first two
reload controls changed nothing.

## 1. Findings 2 and 3: controls seen to fire before and caught after

BEFORE: the old script (619b84aa) with each error injected by a monkeypatch driver (`ctl_before/`). AFTER: the new script.

| # | error injected | BEFORE (old script) | AFTER (new script) | fires in |
|---|---|---|---|---|
| 2 | `labels()` takes the odd harmonics in descending order, everywhere | planted M = 5 exit 0 (PASSED); real B exit 0, tie label S(−1) → S(+1) | `--planted --M=5` and `--M=3` exit 1; real B exit 1 | layout line (`labels = the slots' fields and harmonics: FAIL`) |
| 3a | scaled inverse mapped back with `dr`, `dc` exchanged | planted exit 0; real B exit 0, scaled 1.538266 → 1.281563 | `--selftest --mutate=scaled` exit 4; real B exit 4 | radius 0 (1.4630e3 against 510.2777643) and ball (1.4685e3 against ≤ 2 × 510.2777645) |
| 3b | precond bound from the solution's midpoints, not upper bounds | planted exit 0; real B exit 0, precond 1.538940 → 1.538105 | exit 4 | ball (510.27776 below the worst corner's 510.2777645) |
| 3c | Weyl δ = largest entry of R, not its 2-norm | planted exit 0; real B exit 0, δ 5.329e-4 → 1.517e-4 | exit 4 | δ against mpmath (0.1432 against 0.18081179, 0.21 relative) |
| 3d | Weyl δ halved (added after the first run, see D2) | not run | exit 4 | δ against mpmath (0.5 relative) and the corners (aligned 0.133 against δ 0.0904) |

| # | unmutated control | expected | result |
|---|---|---|---|
| 1 | `--planted --M=3`, `--M=5` | exit 0 | exit 0, exit 0 |
| 2 | `--selftest` | exit 0, every row OK | exit 0: `rad_np` 1.2e-15 above the exact radii; δ 1.808118e-1 against mpmath 0.18081179 (1.2e-15); corners 0.133, 0.045, 0.125 against δ (ratio 0.735); `inv()` radius 0 equals mpmath's 510.2777643; scaled and precond radius 0 the same; on the ball `inv()` 4.7221e4, scaled 513.18, precond 510.36, all ≥ the worst corner's 510.2777645, the last two ≤ 2 × |
| 3 | old controls: `--mutate=plant` 1, `--plant-rad=1e-6` 1, `--mutate=gs` 2, malformed 3 | unchanged | 1, 1, 2, 3 |
| 4 | real B, I103 1e-18 (`--bound=5.92`) and I97 1e-16 (`--bound=1.28e3`), figures against the first review's logs | equal to every digit | κ, `inv()`, scaled, precond, δ and the σ list equal; only the new layout and selftest lines are added |

`ctl_after/run_after.sh`: 17 runs, 17 exit as wanted (`ctl_after/exits.txt`), on the final file (sha256 2df09ed5269ccad1, a copy is
`ctl_after/gslow_svd_final.py`). Commits: 2465395d (finding 2), c56a4354 (finding 3).

## 2. M = 5 exact-form rerun at sub-box 1e-16

`m5_1e-16/`: I97's command plus `--x` = the box's `p` (the centre guard needs it) and `--save-B`, current code. Started 00:38:49, ended
00:56:20 UTC (1048 s), exit 2 (the certificate's ρ₆ₐ ≥ 1 exit, as in I97).

| quantity | I97 (older code) | this run (in memory) | reload of the saved B |
|---|---|---|---|
| start radius | 4.30e-10 | 4.30e-10 | 4.30e-10 |
| Λ | [0.4233267068 ± 6.91e-12] | [0.4233267068 ± 2.26e-11] | same |
| steps | 615 | 615 | 615 |
| max radius of B | 3.13e-3 | 3.28e-3 | 3.28e-3 |
| `Gslow_inv_max` | 1284.968 | **1112.5669785** | 1112.5669804 (+1.7e-9) |
| ρ₆ₐ | [39.22052591 ± 2.60e-9] | [33.97980556 ± 1.07e-9] | [33.97980560 ± 2.46e-9] |
| `H_max` | 16244.0 | 14056.054 | 14056.054 |
| `inv()` of I97's short-form B, reloaded | 1.61e5 (first review) | | |

| # | pre-registered | result |
|---|---|---|
| a | start radius and Λ equal I97's | equal (Λ's radius differs, see D4) |
| b | in-memory `inv()` bound within a factor 3 of 1.28e3 | 1.11e3, ratio 0.866: met. The exact-form B does not give the 1.61e5; the earlier reload's widening of the short-form B does |
| c | reload reproduces the run's bound bit for bit | **not met**, and the criterion was wrong: `enc_arb` stores a radius larger by about 1e-9 (its docstring), so a reload is a hair wider. +1.7e-9 relative, never smaller. See D3 |
| d | a changed digit of B's midpoint changes the reload's bound or fails it | the first two controls (`ctl_B34`, `ctl_B1010`) changed nothing: B[3][4] is in neither G_slow nor G_fast, B[10][10] only in G_fast. Chosen without checking, so no-ops by construction. Two entries of G_slow (`ctl_slow_a` B[0][6], `ctl_slow_b` B[18][18], 4th decimal) move `Gslow_inv_max` by −1.2e-7 and −3.4e-5 relative: fired (D3) |
| e | `gslow_svd.py --B=<its B> --bound=1.11e3` | exit 0: `inv()` 1.112567e3 (equals the run's), precond 1.6308, scaled 1.5542, midpoint's largest entry 1.5381, δ 5.143e-2, max radius of G_slow 1.61e-2 |

What this supports: with an exact-form B the run's `inv()` bound (1.11e3) and its reload (1.11e3) agree, while the scaled and precond bounds
on the same ball are 1.55 and 1.63. The 1.61e5 of I97's reloaded short-form B is then the old reload's widening (max radius 7.75e-3
against 3.13e-3), not an effect of `inv()` on this ball.

## 3. `lemmas_M_runs/fixed_point_guards.log`

`guards_regen/`: `fixed_point_guards.sh` from `solver/proof/` of the branch (code equal to main in everything the guards read), raw clone
at 3a185bf2c, 00:56:46 to 01:02:13 UTC (5 min 27 s), run twice.

| # | check | expected | result |
|---|---|---|---|
| 1 | exit and last line | 0, `FIXED-POINT GUARDS ALL AS EXPECTED` | 0, as expected |
| 2 | rows | 36, all OK, none UNEXPECTED, none skipped | 36 lines, 35 rows OK, 0 UNEXPECTED, 0 skipped |
| 3 | machine text (`/home`, `dh170`, `nathan`) | none | none |
| 4 | the stored 20 rows | reappear | 19 identical; 1 changed in wording only: the guard-4 row "ray.json 12, row_00.json 24" now lists every row's order after the colon, verdict (exit 3 wanted 3, OK) the same |
| 5 | second run | byte identical | `cmp` equal |

Commit 615b79d4: 17 lines added, 1 changed; the file is the first run's output.

## Differences from what I wrote down (D1 to D5)

| # | item | pre-registered | what happened |
|---|---|---|---|
| D1 | selftest fixture | ρ = 1e-6, `BALL_MIN_GAIN` 1e-6, `inv()` ball bounded above by 2× | first run failed on the unmutated code: `inv()` and the scaled inverse returned "not proved" on that ball (`ctl_after/selftest_first_fixture.txt`). I changed the fixture only (ρ 1e-11, gain 1e-10) and made the `inv()` ball row a soundness check, since a loose `inv()` is why the scaled inverse exists (47221 against 510). No tolerance was loosened; the README says so |
| D2 | `--mutate=weyl` | fires Weyl tests (b) and (c) | fires (b) only: the aligned corner moves σ₁ by 0.735 δ, so a δ too small by 21% stays above it. I added `--mutate=weyl_half` after seeing this, and it fires both |
| D3 | reload | bit for bit; control with one changed digit | 1.7e-9 above the run, the `enc_arb` widening; first two controls were no-ops (above). Reported, not hidden |
| D4 | ρ₆ₐ and `H_max` against I97 | not pre-registered | 33.98 against 39.22 and 1.41e4 against 1.62e4; Λ's radius 2.26e-11 against 6.91e-12. The code (Lohner order 24 now) and the centre `--x` differ from I97's; I did not isolate which moves them |
| D5 | commits | one change per commit | two for `gslow_svd.py` (layout, ball controls) and one for the log; the file's hunks were interleaved, so the first commit holds the layout control alone (tested: planted exits 0, 0, 1, 1, 1; real B 0, 1; gs 2; malformed 3) |

## Commits on `wip/i370-rest` (on origin/main 619b84aa)

| commit | subject |
|---|---|
| 2465395d | gslow_svd: check the label layout against SysXiM (#370) |
| c56a4354 | gslow_svd: add --selftest, controls for the ball bounds (#370) |
| 615b79d4 | fixed_point_guards: regenerate the stored log from the current script |

`check_numbers.py --selftest` at c56a4354: 2396 of 2396 pass and 2396 of 2396 reject a one-unit shift, exit 0. `check_links.py`: 1289
links, 0 broken. Neither reads the stored guard log (grep), so the third commit does not change them.

## Proposed text for the old report, finding 1 (replaces the one in `../VERDICT.md`)

"On the reloaded 1e-16 short-form ball (max radius 7.75e-3, wider than the run's 3.13e-3) the unscaled `inv()` gives 1.61e5. A rerun
with the current code that saves the exact-form B (max radius 3.28e-3) gives an in-memory `inv()` bound of 1.11e3 and 1.11e3 again on
reload, against 1.28e3 in I97; the preconditioned solve and the power-of-two-scaled `inv()` on that ball give 1.63 and 1.55."

## What this does not show

- `gslow_svd.py` is a diagnostic. Its midpoint quantities are not enclosures and its Weyl δ is double precision, not rigorous. The
  selftest checks the script's arithmetic on a planted ball against mpmath; it does not prove a bound on a real B.
- The Weyl corner test (c) reaches only 0.735 δ on this ball (the bound is not tight there), so it catches a δ that is wrong by more than
  about 27%, not a small one. Test (b) against mpmath catches a small one.
- The rerun's code differs from I97's (Lohner order, centre), so its ρ₆ₐ and `H_max` are not I97's. Only the question asked, the
  `inv()` bound against its reload, is answered. The short-form B was not re-saved to test the widening directly.
- The reload controls resolve changes of 1e-7 relative or more; the reload's own 1.7e-9 is below that.
- Linux x86-64 only. No README or paper text written.

## Files

```
I370-dh170/rest/
├── README.md       criteria, with the notes written after each first run
├── VERDICT.md      this file
├── ctl_before/     old script, four injected errors (exits.txt, logs)
├── ctl_after/      new script: run_after.sh, exits.txt (17 of 17), logs, selftest_first_fixture.txt, final script
├── m5_1e-16/       the rerun: run.sh, run.log, B.json, cert.json, reloads and controls, gslow.log
├── guards_regen/   run.sh, run1.log (the committed file), run2.log
└── logs/           check_numbers selftest, check_links
```
