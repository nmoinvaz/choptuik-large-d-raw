# I1189-win2: the headline patch, Delta_inf = 1.6438937454 ± 3.0×10⁻⁹ (proposed, for t5's review)

Branch `wip/i1189c` from origin/main `20669afa`; one commit `03adcc48`. `proposed_headline.patch` is that commit (`git format-patch -1`),
`proposed_headline_lines.md` lists every changed line with its old and new text (35 files, 125 hunks). Nothing is applied to main.

## 1. The headline

Δ∞ = 1.6438937454 ± 3.0×10⁻⁹: an estimator range (the 48 fits to D ≤ 65.0 and D ≤ 67.767091, their centre 1.6438937478 less the planted
correction 2.405×10⁻⁹), conditional on Δ analytic in 1/D. It is written wherever the old 1.643893746 ± 1.5×10⁻⁸ stood: README 7 (the title, 9
decimals: 1.643893745), 21, 95, 335, 494, 844, 1714; the physics paper 21 (title), 34, 89, 261, 369, 433, 649; the math paper 62, 102–103, 243, 2255, 2373.
The README's derivation paragraphs follow it (48 fits, range 1.6438937450–1.6438937506, centre 1.6438937478, offsets 1.7–2.6×10⁻⁹, the bar's rule,
the held-out grading, rv2's result at the window with its caveats: thin margin, the offset depends on the noise structure, conditional on the rows above
D = 60.1 being good to about 3×10⁻¹⁵). Two statements changed meaning and are rewritten, not just renumbered:

- README 847: the bar no longer contains "the whole 48-fit range except its top 2×10⁻⁹"; it is 2.2×10⁻⁹ now, one fit (1/(D−2), degree 18,
  D ≥ 10, D ≤ 65.0, uncleaned; the next degree moves it by 4.6×10⁻⁹). The rule's 0.7–1×10⁻⁷ widening is stated as the old window's and as not rerun here.
- README 826: "keeps the limit within the quoted bar (1.643893736 to 1.643893754)" is false for the new bar (1.643893736 is 9.4×10⁻⁹ below the new
  value). Now: within 1×10⁻⁸ of the quoted value, and those fits end at D = 45.

Beyond your list, to keep each sentence true: README 777–780 and 805–806 (the 342 rows above D = 61.03 now enter the 48 fits; they carry up to
2×10⁻¹⁵, `err` of delta_all.csv), README 888 ("inside the bar of the D ≤ 67.77 fits"), the data counts that introduce the value (physics 30, 84, 144; math 241:
857 points to 61.03 become 1199 to 67.77), physics 358–380 (the 48-fit paragraph), nine notes that state the headline as the present value (and notes/DINF_WINDOW.md). Left as they
are, listed here for your decision: physics 81, 151, 217, 270 and 461 still say "to D = 61" or "857 points" (true of the held-out tests and the smooth-curve fits).

## 2. Derived numbers (recomputed, not edited by hand)

| quantity | where | value | from |
|---|---|---|---|
| ω∞ = 2π/Δ∞ | README 337, physics 369, math 243 | 3.822135904 ± 7×10⁻⁹ (old 3.82213590 ± 4×10⁻⁸) | `check_numbers.py` `omega_quotes`: 2π/1.6438937454 = 3.82213590432; bar 2π·3.0×10⁻⁹/Δ² = 6.98×10⁻⁹, rounded up to one figure (the check allows only that) |
| the codes' reference 2π/1.64389375 against 2π/Δ∞ | README 1458, math 253 | 2.8×10⁻⁹ relative (old 2.4×10⁻⁹) | new item in `omega_quotes`: 2.798×10⁻⁹ |
| M = 5 Δ = Δ∞/wf | README, `check_numbers` | 1.64516 unchanged | `check_numbers` (uses DINF) |
| the selection rule's Δ range 1.64381–1.64393 | README 1711 | unchanged | ω*/ω∞ range times Δ∞ (`selection_range`); moves by 5×10⁻¹⁰ |
| ω₁, ω₂ of `second_order_table.py`; μ₀, μ₁ of `second_order_eeg.py` | notes/SECOND_ORDER.md | −24.1230, 266.570; 0.1308169, −0.14456 unchanged at the printed digits | computed for both values (the scripts need raw-data folders) |
| Table I ∞ entry against ours | notes/LIT_GAPS_EEG.md 377, DINF_ANALYTIC.md 334 | 1150 → 5750 times our bar | `eeg_consistency.py` prints 5752; DINF_ANALYTIC says 5800 |

grep of DINF and README_Q: `check_numbers.py` (DINF, BAR, RANGE, BIAS and `planted_offsets` now read hp/data/planted_dinf_w67.json and rv2_planted_w67.log),
`solver/plot_physics.py`, `solver/plot_delta.py` (+ `plot_extrapolation.py`, which imports its DINF_DD), `hp/fractional_powers.py`, `hp/dinf_check.py`.

## 3. Code and checks

`hp/dinf_budget.py`: `DSNAP = 67.767091` (the quoted number comes from `python3 dinf_budget.py`, which prints the quoted line: centre 1.6438937478 less
2.405×10⁻⁹ = 1.6438937454 ± 3.0e-09); `--dsnap=61.03` keeps the old window (its range 1.6438937444 to 1.6438937631, spread 1.2×10⁻⁸ at the end 61.03: run and
checked against the README of before). `hp/planted_dinf.py` and the grid checks of `planted_dinf_w67.py` pass `DSNAP_OLD` explicitly; both grid selftests pass.

`check_numbers.py`: `dinf_quotes` rewritten for the new window (35 items: range, centre, offsets, o, the 2.2×10⁻⁹, the held-out 8.6×10⁻¹⁰, rv2's N1–N4, the three spreads,
every quoted bar in the three documents, no old quote left), `omega_quotes`, track C's "inside the bar" (3307) now reads DINF and BAR, the ladder fit's
"inside the bar" item, the full mode (`full_dinf`: the 48 fits to D 67.767091, the top fit and its next degree). `reproduce_readme.py`: rows for the changed README text
(dd_fits_mixed's locator, `planted_dinf` replaced by `planted_dinf_w67` selftest, `rv2_planted` at the window); `--coverage` reports no stale span and no lost locator.

| script | decision | why |
|---|---|---|
| `hp/dinf_check.py` 49–50 | README value and bar follow (printed against the new quote); `BAR_BST` 1.5e-8 and `BAR_AIC` stay | frozen pass rules of #906 on planted_dinf's plants (rows D ≤ 61.03). Real data against the new quote: bst 1.64389374643, +1.03×10⁻⁹, inside; aic 1.64389620925 (one fit has weight 1.0), 2.46×10⁻⁶ outside, as it was against the old |
| `hp/fractional_powers.py` 69, 635 | stay, comments say whose window they are | the experiment is on D ≤ 60.1 and 61.03 (`B.grid` with those ends, `require_raw`); its README_RANGE/CENTRE/Q and `BAR` are that window's, and rerunning it at D 67.77 is a new experiment with new frozen criteria, hours of compute; no document cites it |
| `hp/plot_error_methods.py` 73, `solver/plot_physics.py` 35, `solver/plot_delta.py` 59/480, `plot_extrapolation.py` | follow | the figure shows the quoted value |
| `solver/lit_gaps/eeg_consistency.py`, `nlo_condition_check.py` | follow, rerun | outputs differ in the lines noted above only (`1150 → 5752 × our ±`; `Delta 1.643893746 → 1.643893745` printed) |
| `solver/inner_pert/second_order_table.py`, `second_order_eeg.py` | follow | need raw-data folders; the printed numbers are unchanged for both values (computed directly) |
| `solver/inner_pert/nnlo_closed_form.py` 41 | follows | its stored closed_form_K.json and logs (raw states needed) were made with 1.643893746 and are not regenerated: the shift is 4.6×10⁻¹⁰ in Δ∞ |
| `solver/inner_pert/second_order_fits.py` | its pass rule P2/P3 now reads `BAR = 3.0e-9` | `--planted` before and after give identical output: every fixed fit within 1.4×10⁻¹¹, the control fires with errors ≥ 10⁻⁴; P4 fails in both (see 5) |

## 4. Figures

`hp/error_methods.svg`, `solver/delta.svg`, `delta_print.svg`, `extrapolation.svg`, `physics.svg` regenerated (`plot_error_methods.py`, `plot_delta.py --raw` with the pinned folders T73,
T75, T85-mac, `plot_delta.py --print --raw`, `plot_extrapolation.py`, `plot_physics.py`) with UTF-8 forced and LF endings. A full regeneration from today's main also moves lines that carry
no value: five more low-D points in delta.svg, the n^(−1/2) fits in extrapolation.svg (limits 1.69079 → −3.87871 and so on: the stored figure is older than the data and code), and the
formula limit's last digit in delta_print.svg. I put only the lines that carry the value into the patch (they equal the regenerated lines, checked), and kept the five full regenerations in
`figs_full_regen/` of this folder; say if you want them instead.

## 5. Gates and what failed before this change

- `check_numbers.py`: see the result block below; `--selftest`: see below. `readme_bars.py`: 6 bars name no kind, as on origin/main (none is a changed line). `wrap_prose.py`: no changed line over 120.
  `check_links.py`: 1306 links, 0 broken. `reproduce_readme.py --coverage`: as above.
- Found on main, not fixed here: `plot_error_methods.py`'s second figure (error_sizes.svg) stops with `KeyError: 'direct'` in its marker table; `second_order_fits.py --planted` fails P4
  (λ₂, degree 11 on D ≥ 30: 0.0905 against 0.02) at HEAD with identical output before and after this patch; `reproduce_readme.py --control` needs `os.getloadavg` (not on Windows).
- The figure scripts and `dinf_check.py` write with the console's encoding on Windows (a `UnicodeEncodeError` truncates the SVG); run with `PYTHONUTF8=1`.

## Gate results (on 03adcc48, venv-i1167fa: Python 3.14, multidouble 6.7.0, mpmath 1.3.0, python-flint 0.9.0)

| gate | result |
|---|---|
| `check_numbers.py` | 2501 of 2501 pass (`dinf_quotes` 35, `omega_quotes` 4, `planted_grid` 5, `planted_grid_w67` 11, `rv2_window` 8) |
| `check_numbers.py --selftest` | all 2501 reject a value shifted by one unit; 15 of 15 input mutations rejected |
| `check_numbers.py --full` | 2530 of 2530 (the 48 fits recomputed: 48 fits, range 1.6438937450–1.6438937506, the top fit is 1/(D−2), degree 18, D ≥ 10, D ≤ 65.0, uncleaned, next degree 4.6×10⁻⁹) |
| `readme_bars.py` | 6 bars name no kind, the same 6 as on origin/main (README 552, 553, 899 …), none on a changed line |
| `wrap_prose.py` | 51 lines over 120, none changed by the patch |
| `check_links.py` | 1306 links, 0 broken |
| `reproduce_readme.py --coverage` | no stale span, no lost locator; the 3 uncovered spans are not from this patch |
| `planted_dinf.py --selftest`, `planted_dinf_w67.py selftest` | pass |
| `dinf_budget.py`, `dinf_budget.py --dsnap=61.03` | the new line `Quoted: ... = 1.6438937454 +- 3.0e-09`; the old window reproduces 1.6438937444–1.6438937631 |

Logs of these runs are in `logs/`.
