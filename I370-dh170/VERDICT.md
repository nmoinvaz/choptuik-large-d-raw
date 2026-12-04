# I370-dh170 verdict: the sprite's #370 port on current main, and the step-5 jump reruns

Reviewed: `origin/wip/i370-sprite` (one WIP commit, e86e4013: `gslow_svd.py` added, `lemma6_jump_M.py` refactored; it was committed with
the conflict markers of the merge with #1158's guards still in `lemma6_jump_M.py`). Report = #370's newest comment.
Review branch `wip/i370-review` = 0a33b095 (two commits on origin/main 8fd4c93b), worktree `~/Source/choptuik-370`.
Everything below ran on 130ec6b3 (main when I started) and again where main's later commits could matter (rows 11 and 12).
Run on dh170, 2026-12-04 00:05 to 00:45 UTC, `~/Source/choptuik-large-d/.venv`, `nice -n 10`, python-flint 0.9.0 (FLINT 3.6.0).
The criteria were written before the runs (`README.md`). Logs and commands are in this folder.

## Verdict

The port is right. Both of its changes are identical in effect to the old code on every path I ran, #1158's guards all still fire,
and the seven step-5 steps that read `lemma6_jump_M.py` give the exit codes of the stored F3 folder and 0 differing JSON leaves.
The conflict is resolved by keeping both sides. Nothing found changes a number. Four differences from the report (D1 to D4), none a
fault of the port; two gaps the sprite itself listed (its findings 2 and 3) are not closed here.

## Checks

| # | check | expected | result | |
|---|---|---|---|---|
| 1 | M = 3 run of the port against main 130ec6b3 (`--M=3 --box=... --save-B --json`) | 0 leaves differ; B equal byte for byte once `sec` is masked | 18 and 18 leaves, 0 differ; masked B identical | OK |
| 1c | control: one leaf of the JSON changed in a copy; one digit of B changed in a copy | both reported | 1 leaf differs (exit 1); `cmp` differs at byte 3805 (exit 1) | OK |
| 2 | `centre_guards.sh` on the port | `CENTRE GUARDS ALL AS EXPECTED`, exit 0 | as expected, exit 0; log identical to the stored `centre_guards.log` | OK |
| 3 | `fixed_point_guards.sh` on the port | `FIXED-POINT GUARDS ALL AS EXPECTED`, exit 0 | as expected, exit 0; 35 OK rows; log identical to the same script on main (36 lines) | OK (D5) |
| 3c | control: guard 4 against a wrong resolution, (A) the #1155 form (a B with no `lohner_order` accepted) and (B) the `LOHNER_ORDER` mismatch refusal removed | each fires | A: row "B without lohner_order" UNEXPECTED, exit 1. B: row "B made at order 20, LOHNER_ORDER = 24" UNEXPECTED, exit 1. Every other guard-4 row OK in both | OK |
| 4 | `--load-B` reloads: M = 3 at order 24, order 32 (refused), the pilot, `--mutate=partial`, `--mutate=coords`, `--mutate=swap`, `--centre-selftest`, port against main | same exit and same log | all eight exits equal; logs equal except `pilot_swap` (D4); JSON of four runs 0 leaves differ | OK |
| 5 | `gslow_svd.py --planted --M=3`, `--M=5` | max relative error 3.66e-48 and 2.76e-48 | 3.66e-48 (σ₈), 2.76e-48 (σ₁₁); smallest pair on p(+3), C(−4) and p(+5), C(−6), weight 1.0; inverse entry 1000.0 | OK |
| 5c | `--mutate=plant`, `--plant-rad=1e-6`, `--mutate=gs`, a malformed file | exit 1, 1, 2, 3 | exit 1 (M = 3 and 5), 1, 2 (M = 3 and M = 5 1e-16), 3 | OK |
| 6 | M = 3 diagnostics on the F3 cert B | σ list 31.4981 … 0.380925, κ 82.6885, largest entry 1.5661834 | equal to the digits the report prints | OK (D2, D3) |
| 7 | M = 5 diagnostics on I97's 1e-16 B and I103's 1e-18, 1e-20w B | report's figures | κ 1468.08 and 1469.41, `inv()` 1.607849e5 and 5.918645, scaled 1.581742 and 1.538266, precond 1.777720 and 1.538940, ratio 1.20007e-3 and 0.259815, σ_min/δ 3.412; equal | OK |
| 8 | M = 3 rerun of the old tree 5519de0e | the report's rerun | ρ₆ₐ [0.04135271973 ± 1.80e-12], `Gslow_inv_max` 1.6192871108651161, `H_max` 11.571470469236374: equal to the report's rerun to every digit it quotes | OK (D3) |
| 9 | `step5_run.py` stages 2 and 3 on the port, `--only` the seven jump steps | exit codes of F3 | `jump_M3` 0, `_coords` 2, `_partial` 0, `jump_M5_swap` 0, `jump_M5` 0, `_coords` 2, `_partial` 0; all equal | OK |
| 10 | `step5_compare.py compare` stages 2 and 3 against `I1159-dh370/step5-F3`, hash 1f1945fa8089f4b1 | 0 problems | stage 2: 51 steps, 46212 leaves, 0 problems; stage 3: 58 steps, 113791 leaves, 0 problems | OK |
| 10c | control: one digit of `lemma6a_M3_cert_B.json` changed; `Gslow_inv_max` of the M = 5 cert changed by 1e-12 relative | exit 1 | 1 leaf differs, exit 1, stage 2 (`/B[3][4][0][0]`) and stage 3 (`/Gslow_inv_max`) | OK |
| 11 | `check_numbers.py --selftest` (on 130ec6b3 and again on the rebased 0a33b095) | exit 0 | 2391 of 2391 pass and 2391 of 2391 reject a one-unit shift, both times | OK |
| 12 | `check_links.py` (both) | exit 0 | 1289 links, 0 broken, both times | OK |

Rebase: main moved to 8fd4c93b while I worked (b7 IFT and lower-path point; `lemma6_jump_M.py`, `validated_int.py` and the jump
steps' inventory rows are untouched). The two commits rebased with no conflict; their `lemma6_jump_M.py` and `gslow_svd.py` are
byte-identical before and after. Rows 1 to 10 were run on 130ec6b3 and were not repeated on 8fd4c93b.

## Differences from the report

| # | item | report | rerun |
|---|---|---|---|
| D1 | the commit | one commit, conflict resolved | the WIP commit holds the unresolved `<<<<<<< ours` block in `lemma6_jump_M.py`; resolved in dfca7063 (now 29e5224d) by keeping the port's `load_B` call and #1158's refusals |
| D2 | M = 3 largest `|G_slow⁻¹|` entry | at row S(+1) | at row S(−1). The rows S(−1) and S(+1) are a conjugate pair with equal weights (0.378, 0.378 in the σ₉ vector); the value 1.5661834 is the same, and which of the tied rows is printed is not fixed |
| D3 | M = 3 numbers that depend on B's radius | `inv()` 1.619287, ρ₆ₐ [0.04135271973 ± 1.80e-12] (old tree) | on the port, `inv()` 1.618741 and ρ₆ₐ [0.04121056093 ± 2.71e-12]: main's stored record was regenerated by #1159 step 5 on 3 Dec, after the sprite's tree. The port equals that record (0 leaves differ); the old tree rerun equals the sprite's rerun, so the code moved, not the platform or the port. The stored record at 5519de0e has no `lohner_order` and gives 1.6193213034421206 and ρ₆ₐ [0.04134615071 ± 5.30e-13]: older than the code at that tree (the report's discrepancy 4 is this) |
| D4 | `pilot_swap` log | same as main | differs from main in the quoted assert line only (the `V.nrows() == nd` term); exit 1 on both |
| D5 | stored `lemmas_M_runs/fixed_point_guards.log` | not named | stale on main: 20 lines against 36 from the script now (last written 2 Dec, 11ad9176; the script gained 5 commits on 3 Dec). The 16 new lines are all OK rows. Not regenerated here |
| D6 | the sprite's reload row "B with no `lohner_order` exits 0" | exit 0 | no longer true on main: #1158 refuses it (guard 4, row 3c above) |
| D7 | pilot's coords run ρ₆ₐ | 8.916e-01 | 8.711e-01 (the pilot B was regenerated on main) |

None changes a conclusion.

## The sprite's own review findings

| # | finding | here |
|---|---|---|
| 1 | the old report's proposed text compares the run's ball (1.28e3) with the reloaded one (unscaled `inv()` 1.61e5, scaled 1.58) | holds; replacement text below |
| 2 | the planted check has no label-layout control | not implemented. Out of the port's scope; it is a new check, not a change |
| 3 | Weyl δ, the scaled inverse and the precond solve have no in-script control | not implemented, same reason. The sprite's scratch controls passed; they are not in the repository |
| 4 | "exact midpoints" are rounded to 50 digits | not tested here; wording only |
| 5, 6, 9, 10 | exit code names the first failure; planted tolerance 1e-12 against 3e-48; import side effect; `float(arb.upper())` | notes, no change |
| 7 | `V.nrows() == nd` and parse before assert | confirmed on the port |
| 8 | `POST_PREC` does not govern the 320 at three lines | confirmed (the literals are at the three lines the sprite names, now lines 241, 273, 291) |

## Commits on `wip/i370-review`

| commit | subject | note |
|---|---|---|
| 29e5224d | lemma6_jump_M: split load_B and slow_fast out of main, name POST_PREC | the conflict resolved; 51 insertions, 27 deletions |
| 0a33b095 | gslow_svd: add the singular values of lemma 6a's G_slow (#370) | new file, 479 lines, identical to the sprite's |

## Proposed text for the old report, finding 1

Replace the sentence that pairs 1.28e3 with 1.58 by: "On the reloaded 1e-16 ball (max radius 7.75e-3, wider than the run's
3.13e-3) the unscaled `inv()` gives 1.61e5, the preconditioned solve 1.78 and the power-of-two-scaled `inv()` 1.58. The 1.28e3 is
the run's own ball, not reloaded."

## What this does not show

- Not repeated: the sprite's M = 5 rerun of the exact-form 1e-16 B (it timed out at 20 minutes on the sprite). The 1.28e3 against 1.61e5
  gap is explained in kind (arb's `inv()` is an LU of an ill-scaled matrix; the scaled and precond bounds on the same ball are 1.58 and
  1.78), not by a reproduced number.
- `gslow_svd.py` is a diagnostic. Its midpoint quantities are not enclosures, and its Weyl δ is double precision, not rigorous. The error
  bars quoted for the certificate (ρ₆ₐ ± …) are rigorous enclosures from `lemma6_jump_M.py`; they were not changed by the port.
- Rows 1 to 10 ran on 130ec6b3, not on the rebased tip (rows 11 and 12 did). The rebase touches none of the files they read.
- Step 5's F3 folder was made at 2ab9d5f4, before #1158's guards. Equal output of the port shows the port and the guards leave
  these numbers alone; it does not re-test the guards (rows 2, 3, 3c do).
- Linux x86-64 only. No README or paper text written.

## Files

```
I370-dh170/
├── README.md          criteria
├── VERDICT.md         this file
├── run_step5.sh       the step-5 driver
├── step5-port/        exits.tsv, jump outputs, step logs of the port's rerun
├── m3_base/ m3_old/   M = 3 run on main 130ec6b3 and on 5519de0e
├── m3_cmp/            cmp_json.py, controls, out.txt
├── guards/            both guard scripts on the port and on main
├── guards_mut/        guard 4 against two wrong resolutions (3c)
├── reload/            reload and mutation runs, port against main
├── gslow/             gslow_svd.py runs, exits.txt
└── logs/              step-5 run and compare, selftest, links (also rebased)
```
