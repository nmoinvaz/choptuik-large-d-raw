# REPORT: independent review of the second solution's growing modes with every harmonic (#361, #1326)

Branch `wip/i361-modes-s2-review` (from 70b6a49bd), worktree `~/w361ms2rev`. Started 2026-12-24 22:12 UTC, report 2026-12-25 02:25 UTC.

## Verdict

**The count of five stands**, as *numerical evidence* for the Hill block (powers j <= 60 to 80, odd harmonics |mu| <= 31 to 45).
My own program, `solver/inner_conv/mode_s2_check.py`, shares only the stored center with the author's. It takes no eigenvalues: it
finds the zeros of det S(lambda), where S maps a start h_0 to h_(J+1) in a Taylor recursion in the radius, in python-flint balls
(320 to 512 bits). Results:

* zeros 0, 1, 2 within 4e-17 (60, 31), the pair 2.206976486157476 +- 1.187381881067320 i (60, 31), the same to 1.4e-19 at (60, 45) and
  1.2e-20 at (80, 31); next eigenvalue -1.126154891307188 +- 3.939185411618 i (stable to 3e-14);
* winding count 5.00000 on -0.1 <= Re <= 5, |Im| <= omega at (60, 31); 0 zeros on 5 <= Re <= 15; the first solution 3.00000 at (40, 21);
* the finding of step 2: `--tj` is an exact similarity of the truncated matrix; the answer does not depend on 0.7; the miss of the
  bar of 1e-6 without it (1.3e-5 at (60, 31)) is float64's: the exact block has 0, 1, 2 to 4e-17;
* step 4: the pair is right. The imaginary part 0.004 above the finite-D "range" is not a disagreement (range = fits of rising order,
  increments +0.267, +0.0228, +0.0058, all one sign); the inner problem's M = 3, 5, 7 approach the pair by a factor 0.15 each.

Ranked findings (none is "wrong"): gap 1: no float64-free count existed (now done for the block (60, 31), Re <= 15, not rigorous);
gap 2: no bound on Re lambda for the infinite operator; gap 3: the tail j > 80 and harmonics > 121 unbounded (the note says so);
wording 4: "the blocks above cut beyond that" (`blocks` and `floquet` were not run on the second solution); wording 5: `--tj`
was picked after the first runs missed the bar; wording 6: "0.004 above" reads as a disagreement; wording 7: the next eigenvalue
and the "float64's floor" are right and can be given exactly. Details: `proof/A_all_modes_s2_review.md`.

## Commits (git log 70b6a49bd..HEAD, oldest last)

| commit | title |
|---|---|
| 5080a5fd0 | `mode_s2_check: add a Taylor recursion in the radius with ball arithmetic` |
| e79f8482d | `mode_s2_check: add the limit command and a safer Newton stop` |
| ad6d8dd2a | `mode_s2_check: print zeros with 22 digits, skip polishing on request` |
| 95a898424 | `mode_s2_check: add the vector command and an expected-zero test` |
| 683b8585f | `mode_s2_check: retry the Newton width, add --left, fix --mutate=prec` |
| 9c0fcdf4f | `mode_s2_check: check the mode 2 closed form and the centre in own fields` |
| b1fca6492 | `mode_s2_check: add the float64 comparison against the exact zeros` |
| 95dd4c164 | `mode_s2_check: read field coefficients safely in check` |
| ca3e4c17e | `mode_s2_check: add the moments command` |
| 53bf437b8 | `proof: review the second solution's modes in ball arithmetic (#361)` |
| 4091e18c8 | `SOFTWARE.md: count mode_s2_check.py in the inner_conv folder` |
| 440a25bdd | `mode_s2_check: add the det command for the ball radius of det S` |

Patches: `~/out361ms2rev/patches/`. Raw output: `~/out361ms2rev/I361-s2review-sprite/` (README.md, logs, res); it is not pushed, since I have
no credentials: t5 copies it to the raw-data repository. The scratch clone of the raw-data repository (sparse, three folders) is
`~/out361ms2rev/raw/rawc`; in the existing `~/choptuik-large-d-raw` I ran only `git fetch origin` (its remote-tracking branches moved, its files did not).

## Commands, exit codes, decisive lines (logs in the raw folder; all with `nice -n 10`, at most 4 processes)

| command (CENTRE = second, FIRST = first solution's center) | exit | decisive line |
|---|---|---|
| `FIRST check --J=10 --M=31` | 0 | modes 0, 1, 2 from the recursion: 2.3e-10, 1.8e-10, 1.1e-10 (cut); center in my fields 7.6e-26 |
| `CENTRE check --J=10 --M=95 --fc=250` | 0 | modes 0, 1, 2: 4.4e-23, 3.9e-26, 5.4e-25; center 4.6e-32; reflection 3e-62 |
| `FIRST zeros --J=40 --M=21` | 0 | 3.6e-15, 1 - 7.7e-16, 2 + 2.9e-17 |
| `CENTRE zeros --J=40 --M=21` (4 starts) | 0 | 9.446242e-6, 1.0000134889, 2.0000001058, 2.206976677789 + 1.187381915336 i |
| `CENTRE zeros --J=60 --M=31` (+ polish) | 0 | -3.4e-17, 1 + 7.8e-18, 2 - 2e-19, 2.206976486157476 + 1.187381881067320 i |
| `CENTRE zeros --J=60 --M=45` and `--J=80 --M=31 --prec=512` (pair, next) | 0 | pair equal to 1.4e-19 and 1.2e-20; next -1.126154891307177, -1.126154891307162 |
| `CENTRE count --J=60 --M=31 --re=5 --claim=5` | 0 | count 5.00000; zeros from the moments 0, 1, 2, 2.20698 +- 1.18738 i; 1924 s, radius 1.8e-23 |
| `CENTRE count --left=5 --re=15 --claim=0` | 0 | count -0.00000, 3663 s, radius 1.7e-32 |
| `FIRST count --J=40 --M=21 --re=5 --claim=3` | 0 | count 3.00000 |
| `CENTRE vector --J=60 --M=31 --prec=640` | 0 | h_j / h_0: 2.7e-2 (j = 10) to 1.0e-10 (j = 60) |
| `limit`, `float64` (two blocks), `moments` | 0 | increments +0.2672, +0.0228, +0.0058; float64 errors 1.3e-5 / 3.1e-7 at (60, 31) |
| `CENTRE det --J=80 --M=31 --prec=384` / `512` | 1 / 0 | relative radius of det S 2.83 (FAIL) / 1.45e-33 |
| `moments` with 2.2 for 2.20698 in the list | 1 | difference 6.4 |
| mutations: `check` omega, scale, drop, rho, swap, prec | 1 each | modes off by 7e-2 .. 79; prec: radius 2.8 |
| mutations: `zeros --expect=0,1,2` omega, scale, drop, rho | 1 each | 4.6e-4 .. 0.81 |
| mutations: `count` line, claim, swap, drop | 1 each | count 2, 3 (claim 4), 1, 1 |
| `mode_second.py CENTRE tail --J=80` (the note's) | 1 | J0 = 0, 10, 20, 30, 40, 60: +14.41, +12.15, +4.51, -5.63, -17.19, -42.84 (as the note; exit 1 is its bar) |
| `wrap_prose.py --since 70b6a49bd`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py`, `check_csv_makers.py` | 0 each | |

Forecasts: `forecast.md` (F1 22:20, F2 22:47, F3 00:49); scored in the note's §3 text and in F3. F1 item 1 (the center may limit modes
0, 1, 2) was wrong: the center's 6e-15 does not enter at 1e-16.

## What is not done

* No certificate: my count is a quadrature (96 nodes), not an enclosure; the block is a truncation; the infinite tail, a bound on Re
  lambda for the infinite operator and the center's enclosure are open (the note's section 5 lists what a proof needs).
* Shared with the note, so not checked: the center, rho, omega, the self-similar system (not re-derived from Einstein-scalar), the
  truncation. So I confirm the eigenvalues of the same matrix, not the infinite operator.
* Not run: modes 0, 1, 2 separately at (60, 45) and (80, 31) (only the pair and the next eigenvalue); a block (80, 45); the third solution
  (no D = infinity center); a test of why `--tj` helps float64 (the mechanism in the note's section 1 is a guess).
* Every run is x86-64 Linux, python-flint 0.9.0 (FLINT 3.6.0); no 80-bit longdouble is needed.

## Anything wrong in the notes

Nothing wrong. Wording: see findings 4 to 7 of the note.

## Proposed findings row

Second solution, D = infinity, every harmonic: five modes with Re lambda >= -0.1, |Im lambda| <= omega: 0, 1, 2 and 2.206976486157 +- 1.187381881067 i. Counted again in ball arithmetic (zeros of a Taylor-recursion determinant, no eigenvalue routine): 5.00000 on -0.1 <= Re <= 5, none to Re 15, at blocks to power 60 and harmonic 31. *Numerical evidence* for the block; the tail and a bound on Re lambda are open.

## Proposed issue comment

Review of #361 P2, second solution (branch `wip/i361-modes-s2-review`, note `proof/A_all_modes_s2_review.md`). The count of five stands (*numerical
evidence*). An independent program in ball arithmetic (zeros of det S, the h_(J+1) map of a Taylor recursion in the radius; it shares only the
center) gives 0, 1, 2 within 4e-17 and the pair 2.206976486157 +- 1.187381881067 i at (60, 31), the same to 1e-19 at (60, 45), (80, 31); a
winding count of 5.00000 on -0.1 <= Re <= 5 (none on 5 to 15) and 3.00000 for the first solution. `--tj` is an exact similarity; the float64
miss of the bar without it (1.3e-5) is float64's. The pair's imaginary part is not 0.004 off: the finite-D range is a spread of fits of rising order
(+0.267, +0.023, +0.006) and the inner problem's M = 3, 5, 7 approach it by 0.15 each. No wrong number found; gaps: no bound on Re lambda or the tail
j > 80 for the infinite operator; wording: the "blocks above" sentence, the origin of 0.7. Raw: `I361-s2review-sprite/`.
