# REPORT: independent review of Theorem A(7) on the 0.15 path (#360)

Started 2026-12-21 22:17 UTC (`start.txt`), report written about 23:45 UTC. Machine: Fly sprite, x86-64 Linux, python-flint 0.9.0,
FLINT 3.6.0, mpmath 1.3.0. Branch `wip/i360-review` in `~/w360r`; patches in `~/out360r/patches/`.

## Verdict

**No error found. Nothing blocks the claim** (certified, assuming Braaksma's theorem). Every hypothesis of Theorem A(M)'s proof has an M = 7 run,
every number of §6.2's table matches its log, the path lies in Ω, the sets are nested, and the reruns reproduce win2's logs (lemma 6a's B
and ρ₆ₐ ball bit for bit). Four *should fix* items (details in `proof/A7_review.md` §2):

1. c1check at h = 2×10⁻¹⁴ cannot detect a wrong derivative column (set radius 10⁻¹¹, or 10⁻¹³ with a strict tol, against a 2.8×10⁻¹⁵ signal); at h = 10⁻⁹ it does (nov fires).
2. `cover/step3b.out`, `c1check_b.log`, `c1check_far.log` cited by README and §6.2 are not in the raw folder (I reproduced both runs).
3. `corner_d2` on the fallback box uses corner points at ±10⁻¹⁴, ten times outside X_c; its bar was set after the data.
4. §6.2 does not say which commits made the runs (covering and lemma 6a: 4f5b53c6, on the unmerged `wip/i360-cert015`); I diffed them: rigorous code identical to main.

## The branch's commits

| commit | title |
|---|---|
| a0067323 | review_360: second implementation of the M = 7 sets check |
| bba781bf | review_360: run #39's independent disc check on the M = 7 inputs |
| c513b148 | proof: review of Theorem A(7) on the 0.15 path |

## Commands, exit codes, decisive lines

All from `~/w360r/solver/proof` with `CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 OPENBLAS_NUM_THREADS=1`, raw paths at `~/raw360r`. Logs in `~/out360r/`.

| command | exit | decisive line |
|---|---|---|
| `~/out360r/step5_local.sh` (win2's step5.sh): controls, recheck, recheck `--mutate`, two hier mutations, corner_d2 ×5 and `--mutate=mid`, sets, sets `--selftest` | 0,0,1,1,1,0,0,1,1,1,1,0,0 (win2's) | each log equals win2's after the path strings (`rerun/`) |
| `certify_M2.py krawczyk --shrink --hier` fallback / main | 0 / 1 | margins +1.000, +1.000, +0.990, +0.990, +0.916, +0.916, +0.931, +0.931 / +0.879 … −0.027, −0.065 |
| `certify_M2.py d2check`, `review_M2_d2mid.py` on the fallback box | 0, 0 | enclosure holds; 2.1×10⁻⁹ |
| `certify_M2.py export6a` on the main box | 0 | file equals win2's byte for byte |
| `lemma6b1_cover_M.py check`, `--mutate=droprow:21`, `--mutate=g0` | 0, 3, 3 | PASS (592 discs, Λ ≤ 0.556); bands stop at 49.62; G0 519.75 < 524.07 |
| `lemma6b1_cover_M.py recheck` (592 discs, 2 procs, 1583 s) | 1 | 592 certified; one Λ off by 2.6×10⁻⁹ > LAM_TOL 10⁻⁹ |
| `lemma6b1_cover_M.py c1check`, `--mutate=far`, `--mutate=nov` | 0, 0, 3 | as win2's (clean log identical) |
| `c1check --c1tol=1.5e-15`, and with `--mutate=nov` | 0, 0 | set radius 8×10⁻¹⁴ to 3.4×10⁻¹³; nov's centre also outside |
| `lemma6b1_cover_M.py ray --c1 --h=1e-9` (to row 11, killed there), `c1check`, `--mutate=nov` | –, 0, 0 | nov fires: excess 1.4×10⁻¹⁰, centre inside |
| `lemma6_sector_M.py --M=7 --rp=0.07 --k=20 --box=1e-6` and 3 controls | 0; 2, 2, 0 | ALL CHECKS PASS; log identical to win2's |
| `lemma6_usys_M.py --M=7`, `--mutate=sign`, `--mutate=label` | 0, 0, 0 | ALL SELF-TESTS PASS; caught |
| `lemma6_jump_M.py --M=7 --rp=0.075 --k=20 --xia=0.0625` (lemma 6a(7), 3005 s) | 0 | ρ₆ₐ = 0.14804620673275787… ± 2.56×10⁻⁹⁷; B, X and the ball equal win2's |
| `review_360/sets_m7_indep.py` clean, `null`, `shift:1.8e-14` | 0, 0, 0 | HOLD, slack +1.900×10⁻¹⁴ in A |
| `sets_m7_indep.py` `--mutate=centre`, `edge`, `hwide`, `wwide`, `gamma`, `path`, `shift:1.9e-14` | 1 each | (2) or (3) fails as listed in the review |
| `review_360/check_6b1_m7.py`, rows 15 to 21, 21 discs; `--mutate=sign`; `--r_scale=2` | 0; 3; 3 | 21 of 21 certify; both controls fail |

## Forecast scores

Lemma 6a: forecast 1500 s, got 3005 s (MISS; 4 jobs shared 4 cores; result as forecast and bit for bit). Full recheck: forecast 15 min, got 26 min (MISS, same cause).
c1check strict: both as forecast. Disc sample: as forecast. Ray at h = 10⁻⁹ to row 11: forecast 45 min, took about 45 min; c1check clean and nov as forecast.

## Not done

Rerun of the five C² box runs and the covering's ray and rows (hours); an independent integrator at M = 7; the disc lemma on 571 of 592 discs
(the covering's own `recheck` does all 592 with shared code); step (i) at M = 7 beyond "the box runs raise"; the old-path numbers in `I360-dh610/`
(not in my checkout); the hand proofs. Full list in `proof/A7_review.md` §5.

## Wrong or loose in the notes

- README step 3: "C and Γ are those of the old chart to the digits used": Γ differs in the 4th digit, C in the 9th significant digit.
- README and §6.2 cite step 3b logs that are not in the raw folder.
- §6.2 says the code is on main; the covering and lemma 6a ran at 4f5b53c6, not an ancestor of main.
- A_lemmas_M.md §1's system self-test table and `m7_stage1/usys.log` stop at M = 5 (I ran M = 7: pass).
- `theorem_A_sets_M.py` (3) does not compare the export's `path` and `xi1`.

## Proposed findings row (≤ 400 characters)

F806: Theorem A(7) on the ρ = ξ₁ = 0.15 path was reviewed independently (A7_review.md, #360): no error; 4 should-fix items. Reruns on x86-64 Linux reproduce win2 (lemma 6a's B bit for bit); a second sets check and an independent disc check (21 of 592 discs) agree. c1check at h = 2e-14 cannot test the derivative columns. Status: certified (assuming Braaksma).

(Count: 360 characters.)

## Proposed issue comment

> Independent review of Theorem A(7) on the 0.15 path done (`proof/A7_review.md`, branch `wip/i360-review`). **No error found, nothing blocks the claim.**
> Rerun on x86-64 Linux: every command of `step5.sh` gives win2's log; the covering `check` passes; lemma 6a(7) reproduces with B and the ρ₆ₐ ball
> (0.14804620673…) bit for bit; all 592 discs certify under `recheck`; an independent mpmath disc check certifies 21 sampled discs
> (controls fail); a second sets check (exact rationals, shares no code) agrees, with 8 mutations.
> Should fix: (1) c1check at h = 2e-14 cannot detect a wrong derivative column (nov does not fire; with `--c1tol=1.5e-15` it fires on the
> centre's double-precision error); at h = 1e-9 clean passes and nov fires. (2) the step 3b logs are missing from raw. (3) corner_d2's corner points
> (±1e-14) lie outside the fallback box X_c (h = 1e-15). (4) §6.2 should name the commits (4f5b53c6, 4bfd2283, 0e4f1dfd, a825e563).
> Not checked: the box runs and the covering's flows (no second integrator), step (i) at M = 7, the hand proofs, Braaksma.
