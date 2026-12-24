# REPORT: review of section 9.2, of the merge of nk_point.py, and tests of the --cut code (#361, P2 and P6)

Start `2026-12-24 19:37 UTC` (`start.txt`), end 2026-12-24 21:36 UTC (`end.txt`). Branch `wip/i361-cut-review` from e7b03a507. Review: `proof/A_all_truncation_review2.md` (191 lines).

## Verdict
**Section 9.2 stands.** I reran M = 1, 3, 5, 7, 9, 11, 13 at HEAD (each 1 to 3 minutes): every one closes, with the CSV's Z (4 digits) and its Δ_M (20 digits), and ω/ω∞ in the CSV's
digits. The radii differ (mine are 1.2 to 65 times smaller: the commands of the CSV's runs are not given, `--goal=1e-30 --dN=70` reproduces the digits). The zeros at M = 1, 3, 5, 7 lie in
Theorem A(M)'s enclosures in all 20 coordinates (A, ω/ω∞, B_ν, C_ν), not in ω alone. Wrong or badly explained: the sentence "F_M maps every Y into |μ| ≤ M" (K_M does; the
consequence holds), the control `--mutate=beyond` (it needs M₂ ≥ M + 3, else a ValueError), the missing commands and radii of the table, the M = 3 enclosure in
`theorem_A_frequencies.csv` (a ±10⁻¹⁰ box, not the theorem's), "same zero" shown by ω alone. The merge of 127a62bd8 lost no error term. The seven faulty copies that
`trunc_cut_check.py` passed are caught by the new `trunc_cut_check2.py` (clean exit 0, each fault exit 1); nine more that no test of values can see are listed with their size.

## Branch (git log e7b03a507..HEAD)
- df3b61326 proof: A_all_truncation_review2.md, R at the real block
- 824a365a0 proof: A_all_truncation_review2.md, section 9.2, the merge, the tests
- c3b3b279a nk_point.py, trunc_cut_table.py: say what M2 and the two CSVs are
- 1ae2075a2 trunc_cut_check2.py: A7 tolerance; nk_point.py: expose errV, gam
- ea83b0698 trunc_cut_propagator.py: where Lemma D's propagator is needed
- 4cd082c2a trunc_cut_check2.py: overflow refusal, pieces of high and wide
- 13dda3c52 nk_point.py: refuse rho |E| / 2 of 38 or more in cut_exponential
- 079a6d588 trunc_cut_zero_compare.py: A, B, C of the center against Theorem A
- e02cfd71f merge_rounding_check.py: the rounding term against an 80-bit chain
- 81d572da7 trunc_cut_faults2.py: faulty copies against trunc_cut_check2.py
- 8f5916d69 trunc_cut_check2.py: the bounds against columns by plain convolution

## What I ran (exit code, decisive line; logs in `~/out361cutrev/logs/`)
Reruns of the table (D = ∞, block 60, M₂ = M, `--goal=1e-30 --dN=70`; START by `conv.py zero first 70 0.0402 5,7,…,M`, exit 0 each, `start_M*.log`):
- `nk_point.py START_M{1,3,5,7,9,11,13}.npz inf 60 M --Jc=130 --Mc=M --cut=M --M2=M --rho=41/1024 --goal=1e-30 --dN=70`: exit 0 each (`cut_M1_g30n70.log`, `cut_M{3..13}_t.log`), CLOSES, Z + C r = 0.3896, 0.5469, 0.6162, 0.6854, 0.7240, 0.7462, 0.7594.
- `trunc_cut_table.py tablelogs my_trunc_cut.csv --against=data/theorem_A_frequencies.csv`: exit 0, "7 systems, 7 close", M = 1, 3, 5, 7 "agree"; `--mutate=unit`: exit 1 ("DIFFER").
Controls (M₂ and mutations as stated; `cut_M11_beyond25.log` etc.):
- `--mutate=beyond`, M = 11, M₂ = 25: exit 1, DOES NOT CLOSE, next to it 2.0801 at j 15, μ 13. M₂ = 11: exit 1 by ValueError (empty `min`).
- `--mutate=shift`, M = 7: exit 1, Z + C r = 2.1×10⁷. `--mutate=inverse`, M = 7: exit 1, Z + C r = 1.3157.
- M = 7 with M₂ = 17, M = 13 with M₂ = 29: exit 0, every printed line equal to the M₂ = M run but the label |μ| > M₂.
- M = 7 before and after the `Refused` change and at the final HEAD: 22 lines equal (`cut_M7_before_fix.log`, `_after`, `_final`).
Part 2 (`p2/*.log`, `part2.sh`, `part2c.sh`, `cmp.py`): `nk_point.py` at 35f2d8cbf (`old/`) and HEAD on (a) D = ∞, M₂ = 21, 15; (b) `--cut=9`, M₂ = 21, 15, 9; (c) D = 1000, M₂ = 15, 21: the differences are in section 2 of the review.
Part 3 and the rest (`final_runs.sh`, `final_exit.tsv`; decisive line, exit):
- `trunc_cut_table.py tablelogs my_trunc_cut.csv --against=data/theorem_A_frequencies.csv`: exit 0; M 7: Theorem A [1.00002556319903, 1.00002556319904], here [1.0000255631990334326 +/- 3.15e-20]: agree
- `trunc_cut_table.py tablelogs --against=data/theorem_A_frequencies.csv --mutate=unit`: exit 1; M 7: Theorem A [1.00002556319903, 1.00002556319904], here [1.0000255602336549842 +/- 4.60e-20]: DIFFER
- `trunc_cut_zero_compare.py centres/centre_M1.json centres/centre_M3.json centres/centre_M5.json centres/centre_M7.json`: exit 0; every coordinate inside
- `trunc_cut_zero_compare.py --mutate=conj centres/centre_M5.json centres/centre_M7.json`: exit 1; 5 outside
- `trunc_cut_propagator.py`: exit 0; PASS: largest ratio below x = 38: 0.9983; at x = 150: 1.0449
- `trunc_cut_propagator.py --mutate=ratio`: exit 1; FAIL: largest ratio below x = 38: 1.0083; at x = 150: 1.0554
- `merge_rounding_check.py in/START_M9.npz inf 24 3 --Mc=9 --M2=15 --dL=10`: exit 0; PASS: largest actual / new term 4.254e-04, / old term 6.985e-06
- `merge_rounding_check.py in/START_M9.npz inf 24 3 --Mc=9 --M2=15 --dL=10 --mutate=gam`: exit 1; FAIL: largest actual / new term 4.254e+02, / old term 6.985e-06
- `merge_rounding_check.py in/START_M9.npz inf 24 3 --cut=9 --Mc=9 --M2=15 --dL=10`: exit 0; PASS: largest actual / new term 4.579e-06, / old term 4.579e-06
- `merge_rounding_check.py in/D1000m3_3_70_1000.npz 1000 24 3 --Mc=3 --M2=15 --dL=30`: exit 0; PASS: largest actual / new term 2.542e-05, / old term 3.223e-06
- `landing_check.py in/inf130.json 41/1024 10 5 15`: exit 0; PASS: rho 41/1024 J 10 M 5 M2 15, largest ratio 1.099e-03
- `landing_check.py in/inf130.json 41/1024 10 5 15 --mutate=land`: exit 1; FAIL: rho 41/1024 J 10 M 5 M2 15, largest ratio 1.099e+03
- `rounding_check.py in/inf130.json 41/1024 10 5 15`: exit 0; PASS: rho 41/1024 J 10 M 5 M2 15, gam 2.69e-13, largest error / bound 4.287e-04
- `trunc_cut_check2.py in/START_M11.npz`: exit 0; PASS [0, 0]
- `trunc_cut_check2.py in/START_M11.npz --part=B --mutate=refc`: exit 1; first FAIL: FAIL B2 my c against the plain-loop balls: 9.1e-01
- `trunc_cut_check2.py in/START_M11.npz --part=B --mutate=refpi`: exit 1; first FAIL: FAIL B2 my E against the plain-loop balls: 1.3e+00
- `trunc_cut_check2.py in/START_M11.npz --part=B --mutate=plantedtruth`: exit 1; first FAIL: FAIL B1 c of the Picard series (x = rho |E| / 2 = 12.7) against (rho T / 2)^k e0 / k!: sum of differences 1.91e+08 <= its remainder 6.31e-27
- `trunc_cut_check2.py in/START_M11.npz --part=A --mutate=bounds`: exit 1; first FAIL: FAIL A2 columns: 104 of 104 above the bound z; largest actual / bound 999.7631119817 (at column 100: j 25, mu 1)
- `trunc_cut_check2.py in/START_M11.npz --part=A --mutate=nopropref`: exit 1; first FAIL: FAIL A5 n[W], n[G] at (sigma 0.0, x 1.0) are e^(r |E| / 2) |c| |Y|, |c| |Z|: 3.038594, 3.038594
- `trunc_cut_faults2.py in/START_M11.npz faults2_nofault --only=pi_low,no_propagator --procs=2 --mutate=nofault`: exit 1; NOT AS REQUIRED: ['pi_low', 'no_propagator']
- `trunc_cut_check.py in/START_M9.npz`: exit 0; PASS
- `trunc_cut_faults2.py START_M11.npz faults2_final2 --procs=3`: exit 0 (`faults2_final2.log`): clean 0, clean_round 0, 17 MUST faults exit 1, 9 SIZE faults exit 0; "every MUST fault caught, the clean copy passes".
- `trunc_cut_check2.py START_M11.npz --part=A --J=60 --MB=11 --M2=11 --Jc=130 --dN=70 --d1=24 --dm=30`: no FAIL line (`check2_A_tight.log`): z 0.694 of its bound, high 0.4125 of 0.5701.
- `trunc_cut_check.py` (the old check) in the copies of E_nopi, W_nopi, G_nopi, exp_steps, no_propagator, G_norm, W_norm, wide_guard: exit 0 each (`faults2_final2/run_*/old_check.log`).
- `conv.py zero first 46 0.0402 5,7,9,11 --out=START_M11_J46.npz`, then `trunc_cut_check2.py START_M11_J46.npz` (the START of its docstring): exit 0, PASS [0, 0] (`check2_J46.log`).
- Lints at HEAD, each exit 0: `wrap_prose.py --since e7b03a507`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check` (after `write`), `check_la_sites.py` (in `solver/proof`), `check_csv_makers.py`.

## Forecast
`forecast.md` (written 19:40 UTC before any run, scored 21:35): the reruns and controls as forecast; the merge not identical as I forecast; the three Norms faults not caught by a value but by the formula; about 2 h used of 7.

## Not done
- The other odd M of the table (15 to 37, 45, 61, 101, 199) were not rerun: each is 5 to 60 minutes (M ≥ 101 more); the rows I reran are those of the task.
- `trunc_review_faults.py` was not changed (two of its patterns no longer match the merged file); `trunc_cut_faults2.py` replaces its `--cut` part.
- The faults of `trunc_bound.py` (point 11 of the last review) are not touched.
- `Norms`' propagator cannot be shown necessary by a value: no Y with x < 38 makes it so (`trunc_cut_propagator.py`); only the formula is tested.
- `high` and `wide` are tested against actual columns at J 24 (`wide` computed) and at J 60 (`wide` = 0, M₂ = 11); at J 60 with `wide` computed the check would need M ≥ 13 and was not run.
- Windows and arm64: `merge_rounding_check.py` needs an 80-bit `np.longdouble` (x86-64 Linux) and exits 2 with a message elsewhere; `trunc_cut_check2.py` uses float64 only.

## Wrong in the notes (reported; the two small ones of the last item are fixed)
- A_all_truncation.md 9.2, first paragraph: "F_M maps every Y into the harmonics |μ| ≤ M" is false for F_M = 1 − K_M; it is K_M.
- 9.2: `--mutate=beyond` (exit 1) holds only with M₂ ≥ 2M + 3; with M₂ = M it stops with ValueError (`range(4, M2 + 2 − M)` is empty).
- 9.2 and `data/trunc_cut.csv`: no command; the `code` column holds three file hashes, none the merged file; radii not reproducible with the printed arguments.
- `data/theorem_A_frequencies.csv` M = 3: [1.0156030948, 1.0156030950] is the ±10⁻¹⁰ box of PROOF.md §4; A_M.md line 631 has [1.01560309485744, 1.01560309485803].
- 9.2 "shares no method or program" with Theorem A: it shares the start values (`conv.py` ZEROS are ten digits of Theorem A's zeros) and python-flint.
- A_all_truncation.md section 9, "What `trunc_cut_check.py` does not test": now tested by `trunc_cut_check2.py`.
- `nk_point.py` docstring: "Give --M2=2M+2 …" was stale since 7e407acdf (M₂ ≥ M suffices): fixed. `check_csv_makers.py` failed at e7b03a507 on `data/trunc_cut.csv` and `data/theorem_A_frequencies.csv` (named by no script): fixed by naming them in `trunc_cut_table.py`'s docstring.

## Proposed findings row
Section 9.2 of A_all_truncation.md: each M-harmonic system tested (odd M to 37; 45, 61, 101, 199) has one zero near the full solution's center, by nk_point.py --cut=M. Reviewed: M = 1 to 13 rerun at HEAD, same Z and Δ to 20 digits; at M = 1, 3, 5, 7 all 20 coordinates (A, ω, B, C) lie in Theorem A(M)'s enclosures. *certified*; the Theorem A link is *numerical evidence*, *conditional* on Braaksma.

## Proposed issue comment
Review of 9.2, of the merge of nk_point.py and of the tests of --cut (branch `wip/i361-cut-review`, 11 commits on e7b03a507; `proof/A_all_truncation_review2.md`, 191 lines).

Section 9.2 stands. M = 1, 3, …, 13 rerun at HEAD close with the CSV's Z and its Δ to 20 digits (the radii are 1.2 to 65 times smaller than the CSV's; no command is recorded, `--goal=1e-30 --dN=70` reproduces the digits). At M = 1, 3, 5, 7 all 20 coordinates (A, ω/ω∞, B_ν, C_ν) lie in Theorem A(M)'s enclosures (`trunc_cut_zero_compare.py`), so the zeros are the same. Wrong or badly explained: "F_M maps every Y into |μ| ≤ M" (K_M does; zeros lie in the subspace and are unique in the ball, one sentence is missing); `--mutate=beyond` needs `--M2=2M+3` (at M₂ = M it stops with ValueError); the table's commands and radii; the M = 3 row of `theorem_A_frequencies.csv` is the ±10⁻¹⁰ box (A_M.md line 631 has the theorem's enclosure).

Merge 127a62bd8: no error term lost. The matrices' rounding term is smaller (61 times at D = ∞, 8 times at finite D) and holds against an 80-bit chain (actual / term 4×10⁻⁴ and 2.5×10⁻⁵); `high` and `wide` no longer carry it (no matrix entries, about 10⁻⁴); `land` makes `wide` smaller (34159 → 17628 in the small case); Newton's last digits differ (BLAS order).

Tests: `trunc_cut_check2.py` (its own convolution code, planted truth first) catches the seven faulty copies of the last review's point 11 and ten more (clean exit 0, each fault exit 1; `trunc_cut_faults2.py`). Nine faults it cannot see are listed with sizes: `high` without its d₀·back term (margin 1.18), `wide` without its landing term (1.8×10⁵ on `wide`, margin 14.7), R without G's remainder, and others. Lemma D's propagator is not needed for any x < 38 (ratio at most 0.998; `trunc_cut_propagator.py`), so Norms is tested by its formula only.

Small fixes: `cut_exponential` refuses ρ|E|/2 ≥ 38 with a message and exit 2 (it overflowed); `remV` was already gone; M = 7 prints the same 22 lines. Not rerun: M = 15 to 37, 45, 61, 101, 199.
