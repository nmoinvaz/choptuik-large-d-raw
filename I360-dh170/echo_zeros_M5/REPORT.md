# REPORT: Theorem A(5) at the second echoing solution's zero (#360, #1326)

Machine dh170-fedora, branch `wip/i360-echo-m5` (made from `origin/wip/base-echo-m5`), raw folder `I360-dh170/echo_zeros_M5/`.
Start about 23:15 UTC 23 Dec. Finished by the cap, 21:15 UTC 24 Dec; times below are from `date -u` or file mtimes.

## Verdict

At (A, ω/ω∞) = (3.661910241, 1.102974183), M = 5, the parts of a certificate that the task names all hold:
the box (Krawczyk, full box and sub-box), H0, H1, H2 (covering), H3, the sets check, and the frame test (6 of 6).
Theorem A(5) is *certified* at this zero, conditional on Braaksma's theorem, with the trusted code named in
proof/A_lemmas_M.md 7.3. Two checks that are not on the task's list did not give a result and are reported below:
the independent `crosscheck 5` (see the open items) and `d2check`.

## Commits (tip: see the last line of the hc message)

```
5674af375 proof: add section 7.3, the second echoing zero at M = 5
40639760e proof: name both tables' files in the echo-zeros maker
ad1bdaf57 proof: add the M = 5 table of the second echoing zero
f748b95ea .. 7c0268e3f  proof: store frame-test runs 6 .. 1
a2e005d42 proof: store the H2 mutate and wrong-centre runs
cbb298cd6 proof: store covering and sets checks
39d5ee070 proof: store H1 run
3e2022b58 proof: store H0 and H3 runs
90f00f02a proof: add --M=5 to excited_echo_zeros_M3.py
6a9c6737a proof: add theorem_A_sets_M5_s2.py
94d103e08 review_1079: add perturb_box_M2.py
fd53fb00a, db9b52a9a, 78b57b237 data: refinements, finite differences, chart, box run, Krawczyk test
5527be23c, 25f8aa90c lemma6b1_cover_M5_discs
```

## Commands, exit codes and decisive lines

| Step | Command | rc | Decisive line |
|---|---|---|---|
| refine twice | `certify_M.py refine 5` (second with `--p --iters=2`) | 0 | moved A by −3.2×10⁻⁴⁶ the second time |
| box | `certify_M2.py box` at h 10⁻¹⁶, w (10⁻²⁴, 10⁻²⁵) | 0 | Krawczyk margins +0.969, +0.985, +0.991, +0.991, +0.989, +0.990 |
| sub-box | `krawczyk` at (10⁻²⁴, 10⁻³⁰, 10⁻³¹) | 0 | margins +1.000 in all six |
| controls | C0–C8 of `certify_M.py` | 0 | expected results |
| recheck | `certify_M_recheck.py`; with `--mutate` | 0; 1 | same margins; fires |
| system | `certify_M_sys.py selftest`; `--mutate=coupling` | 0; 1 | |
| start check | `startcheck 5`; `startcheck_p.py`; each `--mutate` | 0; 1 | |
| H0 | `h0M5.py 1e-9`; `--mutate=widen` | 0; 1 | N 135, contraction 0.4356; "fixed point not verified" |
| H1 | `lemma6_sector_M.py --M=5 --rp=0.08` | 0 | ALL CHECKS PASS, lemma S 0.9155 |
| H2 | covering, 22 rows, 476 discs; `check` | 0 | PASS |
| H2 controls | `check --drop=5,6`; `--mutate=droprow:0`; wrong centre | 3; 3; 3 | b₁ = 392.76 < g₀ = 402; "C1 centre: FAIL" |
| H2 planted | `c1check`; `--mutate=far`; `mutate --j=11` | 0; fires; 0 | largest excess 8.1×10⁻¹⁵; certifies 0 of 12 discs |
| H3 | `lemma6_jump_M.py --M=5` at the sub-box | 0 | ρ₆ₐ 0.12675, ‖I − R G_slow‖ ≤ 3.98×10⁻⁴ |
| H3 mutations | partial; swap | fail as they must | "G_slow is 13 x 17: not square"; "step size underflow" |
| sets | `theorem_A_sets_M5_s2.py`; `--mutate=centre`; `--selftest` | 0; 1; 0 | HOLD |
| frame | `perturb_box_M2.py` seeds 1–6 | 0 each | margins as the record; 10356 perturbed calls; 6249 to 6254 leaves differ |
| maker | `excited_echo_zeros_M3.py --M=5`; `--check` | 0; 0 | 1 row equals the rebuild |
| maker mutations | `--M=5 --check --mutate=` each of margin, sha, frame, rho | 1 each | |
| M = 3 maker | `--check`; four mutations | 0; 1 each | 3 rows equal, table unchanged |
| lints | `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `check_la_sites.py` | 0 each | |

## Not done, or no result

- `d2check` at M = 5 fails (exit 1). The midpoint ratio is 122 at h = 10⁻²⁰, 10⁻¹⁸ and 10⁻¹⁶, and `--mutate=fd` also
  exits 1. The rigorous Krawczyk test does not use the finite-difference step it checks.
- `krawczyk --hier` exits 1: `HIER[5]` is the fundamental zero's point.
- `crosscheck 5`, the independent comparison of J against `inner_np`: CROSSCHECK_PLACEHOLDER
- The zero has not been rerun on another machine or build. No Windows or arm64 comparison was made.

## Wrong or stale in the notes

- proof/A_lemmas_M.md 7.2, the closing paragraph "What the same certificate needs at M = 5 for the second zero", says
  "Nothing here has been run beyond the start data" and gives estimates (1000 to 1500 discs, 25 to 50 h, a box near
  10⁻²³). Measured: 476 discs, 19.5 h of process time, box (10⁻¹⁶, 10⁻²⁴, 10⁻²⁵). I did not edit 7.2; 7.3 says so.
- `start_cover_M2.py --rerun` and `theorem_A_sets_M.py --M=5` compare against the fundamental zero's stored runs, so they
  report NOT COVERED or the wrong inputs at this zero. AGENTS.md describes both as applying at M = 5.
- `lemma6b1_cover_M.py`'s `c1check --mutate=nov` does not fire at h = 10⁻¹⁶ (smallest excess 4.8×10⁻¹⁶ is below the
  inflation 10⁻¹¹). Its help says so for h below 10⁻¹³; `--mutate=far` is the control that fires.
- `h0M5.py --mutate=shift` (centre moved by 0.5 in A) still verifies, so it is not a control; `widen` is.
- `excited_echo_zeros_M3.py` built its output name from an f-string after my `--M` change, which made
  `check_csv_makers.py` fail for both CSVs. Fixed in 40639760e by naming both files as literals.
- My own errors: forecast headings written with guessed times twice (fixed with `date -u`), and the first
  wrong-centre control run without `COVH` and `COVD` set (rerun, rc 3).

## Design notes

- The point certificate is the full box (10⁻¹⁶, 10⁻²⁴, 10⁻²⁵). Lemma 6a needs a much smaller state box at ξ₁ = 0.3: it
  fails on the full box (state radius 3.9×10⁻⁷, step size underflow) and on the sub-box (10⁻²⁰, 10⁻²⁶, 10⁻²⁷)
  (‖I − R G_slow‖ ≤ 4.05); it holds at (10⁻²², 10⁻²⁸, 10⁻²⁹), ρ₆ₐ 0.1873, and at (10⁻²⁴, 10⁻³⁰, 10⁻³¹), ρ₆ₐ 0.12675.
  The sub-box is the Krawczyk test's own ball, and X_c lies inside both boxes (sets check).
- The covering table `115:24:70,65:12:60,45:8:50,36:6:50,27:4:50,0:2:50` is the M = 3 second zero's. The default table
  fails at h = 10⁻¹⁶ and the ray at h = 10⁻¹² fails.
- Lemma S fails at the default rp 0.1, closes at 0.08 (0.9155).

## New scripts

In the repository: `lemma6b1_cover_M5_discs.py`, `review_1079/perturb_box_M2.py`, `theorem_A_sets_M5_s2.py`, and the
`--M=5` option of `excited_echo_zeros_M3.py`. Scratch in `/home/nathan/Source/out-360s5`: `run.sh`, `env.sh`, `h0M5.py`,
`startcheck_p.py`, `frameM5.sh`, `chainF1.sh`, `chainF2.sh`, `chainX.sh`, `xmut.sh`, `cov5.sh`, `cov5d.sh`,
`storeframe.py`, `pushraw.sh`. They are not in the repository.

## Forecasts scored

See `forecast.md`. Misses: the default-table covering pilot (forecast pass 65%, failed with Λ 3.0×10²⁴), lemma 6a on the
full box (forecast 55%, failed), the crosscheck's time (forecast 40–90 min). The frame seeds ended earlier than
forecast, except seed 2.

## Proposed findings row

*certified*: Theorem A(5) at the second echoing zero (3.661910241, 1.102974183), box (10⁻¹⁶, 10⁻²⁴, 10⁻²⁵), H0–H3, sets
check and frame test 6 of 6 hold; covering 476 discs, 19.5 h; independent crosscheck and d2check give no result at
M = 5. Conditional on Braaksma's theorem. proof/A_lemmas_M.md 7.3, data/excited_echo_zeros_M5.csv.

## Proposed issue comment

Theorem A(5) is certified at the zero of the second echoing solution, (A, ω/ω∞) = (3.661910241, 1.102974183), M = 5,
conditional on Braaksma's theorem. Box (10⁻¹⁶, 10⁻²⁴, 10⁻²⁵) with Krawczyk margins +0.969 to +0.991; H0, H1, H2
(22 rows, 476 discs), H3 (ρ₆ₐ 0.12675) and the sets check hold; the frame test passes 6 of 6. Not done: see the open
items of REPORT.md. Branch `wip/i360-echo-m5`, section 7.3, `data/excited_echo_zeros_M5.csv`, raw
`I360-dh170/echo_zeros_M5/`.
