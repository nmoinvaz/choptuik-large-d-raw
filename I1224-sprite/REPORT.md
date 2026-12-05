# #1224: readers of the Δ tables that parse D with `float()`

Machine: Fly sprite, Sonnet 5.5, 2026-12-05, main at 0bdd0044. Nothing committed, pushed or posted. Code changes are uncommitted in `~/w1224`
(`git diff` in `~/out1224/patch.diff`; two new files in `~/out1224/patch_new_files/`). Scripts, logs and tables are in `~/out1224`. Runs: at most 3
processes under `nice -n 10`, the longest 5 minutes. 8 unauthenticated API calls (issues 1224, 1218, 1219, 1206 and their comments).

## Verdicts

1. **The premise of the issue is false for part of the tables.** A Δ is the value at the D its solver ran at, and that is the exact decimal of the
   D string only for the direct, ladder_fit and chain rows (D ≥ 74). The qd and kf21 rows (D 67.7-73.1) were solved at the **double**: their Δ lie on a
   smooth curve to 4e-24 (qd) and 1e-27 (kf21) at `float(D)`, and scatter at 1e-17 at the decimal (section 2). The dd rows (D 3-67.8) were solved at a float by
   code (`hp/scan_hp.py:313-314`, `Dn = round(Dn, 6)`); my statistical test of them was void (its control failed). The pinned rows could not be tested.
   So "parse D exactly everywhere" would be a regression. The right rule is "read D the way the row was solved" (`hp/exact_d.py`).
2. **Every reader is classified** (`CLASSIFICATION.md`, 90 files that parse D with `float()` or a rounded key, from a scan of the 1487 tracked .py files, plus 18 that
   inherit it from `dd_fits_mp.load_points`): 41 display (a), 34 key or match (b), 8 numeric (c), 7 not readers of a Δ table. The issue's 31 files is a
   narrower count (section 7).
3. **In the readers I ran, `float(D)` itself moves no quoted number.** The dd, qd and kf21 readers read the double, which is right (except `sing_core.py`, which reads those rows at the decimal, not run);
   the readers that fit direct or ladder_fit rows read strings or `mp.mpf(string)` already (`track_c_direct.py` rounds the direct records' D to 6 decimals: its result moves by 7e-15). What does move quoted numbers is a different defect: **`hp/track_c.py` keys rows by `round(D, 6)`**, which
   moves 12 chain_fit rows at D 239.03-245.64 (D strings of 7-13 decimals) by up to 5e-7, 2.5σ of their err. With D read at the row's own D, Track C's
   Δ(250), Δ(300), Δ(400) and its limit move by −2.7e-12, −1.8e-12, −3.3e-12 and −4.8e-11, and their E grow by 2% to 18% (table in section 4). That is 0.01 to
   0.03 E, **within the quoted error**, but it changes the 12th decimal of three quoted Δ, the 10th of the limit and the third digit of four E (README.md:574-576, notes/LARGE_D_WALL.md:625-628 and
   1536, `hp/data/delta_series.csv`, `data/float64_audit.csv`; `check_numbers.py` items `proposed_readme` and `series_rows` fail on 14 items after
   `track_c.py csv` is rerun).
4. **A blanket exact parse moves other numbers, in the wrong direction** (it reads double rows at their decimal): Track C's limit by a further −8e-12; the
   README's `dd_fits_mp.py 10 37.5 --clean --dmax=60.1` fits' limits by up to +1.2e-8 (93 of 349 printed numbers change); `formula_cut_fit.py` Δ∞ by +1.9e-13 and Δ(3) by
   +4.9e-6; `qd_remainder.py` 75 of 516 printed numbers (section 4). Under the family-aware reading all three give their old bits (byte-identical logs).
5. **`check_numbers.py` does not see any of this today.** It checks Track C's quoted values against the stored `delta_series.csv` and the cut formula against the stored
   `formula_cut.json`, never by rerunning `track_c.py`. Of its 2583 items (`hopf_law` unavailable here, no hpkernel) 0 change under the family-aware loaders and
   3 (`short_forms`, by at most 6e-9 of their unit) under a blanket exact parse. Fixing `track_c.py` without regenerating `delta_series.csv` changes nothing in
   `check_numbers.py`; regenerating it fails 14 items (section 5).
6. **The proposed check `hp/d_readers.py check` passes on the fixed tree and fails on four controls**, among them today's tree (`--root=` an export of 0bdd0044:
   `hp/track_c.py` and seven more (c) readers fail R2, R3 and R4). It enforces review, not truth: a reader registered under the wrong class passes (section 6).
7. **Not done:** the (c) readers `sing_core.py`, `chain_vs_series.py`, `err_scatter.py` were not run (inputs need raw ladder and chain states); `algfit.py` and `formula_refit.py`
   were classified from their inputs' z alone; `export_delta_all.py` was read, not run; the pinned rows' and chain rows' D semantics are untested (section 8).

## 1. What I did

| step | script (in `~/out1224`) | output |
|---|---|---|
| read the issues | `curl` of issues 1224, 1218, 1219, 1206 | `issue*.json`, `comments*.json` |
| list readers | `reader_scan.py ROOT` (every tracked .py that names a D-keyed table of `hp/data` or a loader of one, and its D-parsing lines) | `readers_base.csv` (main), `readers_patched.csv` |
| classify | `classify.py` (by hand, 90 entries) | `classification_base.csv`, `CLASSIFICATION.md` |
| size of the effect per row | `row_sensitivity.py DATA` (δΔ = slope × (float(D) − D), D exact via `Fraction(Decimal(s))`) | `row_sensitivity.txt`, `screen.py` → `screen.txt` |
| which D was the solver's | `premise_test.py`, `premise_test2.py` .. `premise_test5.py` | `premise_test*.txt` |
| run (c) readers both ways | patched copies in `~/w1224` (`patch.diff`); policies of `exact_d.py`: `float`, `kind`, `exact` | `runs/*.log`, `runs/*.json` |
| check_numbers items | `items_dump.py ROOT OUT` (each check alone, as `hp/checks_partial.py`), `items_cmp.py` | `runs/items_*.json` |
| the check | `hp/d_readers.py`, `gen_registry.py` | `d_readers_check.txt` |

Trees: `tree_base` = `git archive 0bdd0044` (unpatched); `tree_exact2` = main plus the patch. A run on `tree_base` is the "float(D)" reading as main reads D today.
`EXACT_D_POLICY=exact` reads every row at its decimal (the issue's proposal, an experiment); `kind` reads each row the way it was solved (the proposed fix); `float`
reads the double everywhere, without the `round(D, 6)`.

**Error bars used, and what each is.**
- δΔ of a row (S1) is an estimate: the secant slope of `delta_all.csv` between the nearest rows on each side, times the exact shift of D. Against known numbers it is
  within 2-3.4% (control C1, below).
- z = δΔ / err uses the table's `err` column as a scale. It is a bound, an estimator or a cross-check by row kind (`hp/err_classes.py`); I do not treat it as a bound.
- Track C's E (README.md:574) is a spread over fit choices: F · max(h, s) with F = 1, h half the range of the 19 accepted fits (model, K, D_min), s the central fit's
  propagated data error. It is calibrated on planted functions and is not a bound.
- The rms residuals of the premise tests are estimators of scatter about a smooth fit of a stated degree.
- The unit of a `check_numbers.py` item is its quoted digit, not an error.

## 2. The premise: how each row family was solved

The rows of `delta_all.csv` by kind (`kinds_table.txt`; D-string statistics against the double):

| kind | rows | D range | D not an exact double | max abs(float(D) − D) | solved at | evidence |
|---|---|---|---|---|---|---|
| dd | 1263 | 3.04-67.77 | 1197 | 7.0e-15 | double | code: `scan_hp.py:313-314` rounds Dn to 6 decimals as a float and solves at it; `rv2_data.py:11`. Test P2c void. |
| qd | 56 | 67.74-73 | 40 | 6.5e-15 | **double** | P1, P3b: strong |
| pinned | 835 | 67.77-73.27 | 829 | 7.1e-15 | double (inferred, same pipeline as qd) | not testable: err 1e-15, controls undecided |
| chain_fit | 153 | 74-215.13 | 6 | 1.1e-14 | decimal (`anm_run.py:571` reads `D_str`) | not testable: err 3e-11 |
| direct | 38 | 216.13-50000 | 10 | 2.5e-14 | **decimal** | P4 (replicates #1218) |
| ladder_fit | 196 | 217.13-5656.85 | 184 | 3.1e-13 | decimal | the fit evaluated at the string (#1219) |

Tests (pass rules written before each run: appendix A; scripts `premise_test*.py`). Common to all: the D abscissa read two ways (X = `Fraction(Decimal(string))`, F = `float(string)`),
Δ = the exact sum of the stored double parts; they share the table only.

| test | rows | statistic | X (decimal) | F (double) | verdict |
|---|---|---|---|---|---|
| P1 qd, Chebyshev degree k in D, rms residual of the 29 rows with \|δΔ\| ≥ 1e-17 | 53 | k = 10 / 12 / 14 | 1.1e-17 / 1.1e-17 / 1.1e-17 | 1.4e-20 / 4.5e-24 / 2.5e-24 | **F-true**: P1 as written (X ≤ 0.1 F) fails, the reverse holds by 2e6 to 4e6 at k = 12-14 |
| P1 kf21 (`delta_kf21.csv`), the 30 rows with \|δΔ\| ≥ 1e-17 | 56 | k = 10 / 12 / 14 | 1.1e-17 / 1.1e-17 / 1.1e-17 | 1.5e-20 / 4.1e-24 / 1.3e-27 | **F-true** |
| P3b control: Δ − δΔ (X-true by construction) | 53 | k = 10..14, X/F | 1e-3 .. 4e-5 | | PASS: the test sees either reading |
| P4 direct rows D ≥ 250, weighted Chebyshev in 1/D, χ²/dof | 35 | K = 12..19 | 0.028-0.045 | 2.4e5-2.8e6 | **X-true** (as #1218) |
| P2b dd D 45-60.1, LOO, rows with \|e\| < 1e-15 | 12 | X closer in 10, F in 2, p = 0.039 | | | X-true, weak; control 12:0 |
| P2c dd D 45-60.1, LOO, 129 rows | 129 | F closer in 80, X in 49, p = 0.008 | Σe² 3.82e-31 | 3.73e-31 | **void**: control Δ − δΔ gave 62 : 66 (p 0.79), not X-true |
| pinned, LOO, 321 rows | 321 | F closer 162, X 159 | 7.2e-31 | 7.1e-31 | undecided; both controls undecided |

P3 as first written assumed X-true data and could not pass on F-true data (it gave X/F = 2.0, the right value for F-true data); it was replaced by P3b before further runs
(appendix A, A0.3a). The dd test is limited by the rows' own scatter (1e-16 against shifts of 1e-17 to 5e-17).

Consequence for the table-level numbers: the 40 qd, 41 kf21 rows with z > 1 (S1) are read right by `float(D)` and wrong by an exact parse; the 157 ladder_fit and 10 direct rows
with z > 1 are the reverse.

S1 (`row_sensitivity.txt`): rows by err scale. Control C1 passes (the seven direct rows of #1218: z = +43.5, −55.7, +10801.8, −23.4, +43.1, −477.9, +250.6 against
t5's 45, 57, 11047, 24, 44, 489, 256, all within 3.4%), C2 (signs) passes, C3 (float32) raises max |z| from 1.3e6 to 1.7e15.

| kind | rows | max \|δΔ\| | rows with z > 1 | max \|z\| | where it matters |
|---|---|---|---|---|---|
| dd (D ≥ 8.25) | 1199 | 4.7e-17 | 0 | 0.47 (σ = 1e-16) | track_c, sing_core |
| dd (D < 8.25) | 64 | 1.7e-15 | 6 | 5.1e3 | err 1e-12 to 1e-9 in the fits: none |
| qd | 56 | 1.2e-17 | 40 | 4.2e5 | err 2.4e-23: readers that fit them (sing_core, qd_remainder) |
| pinned | 835 | 1.5e-17 | 0 | 0.014 | |
| chain_fit | 153 | 2.5e-18 | 0 | 8e-8 | err 3e-11 |
| direct | 38 | 3.9e-18 | 10 | 1.1e4 | #1218 |
| ladder_fit | 196 | 4.3e-18 | 157 | 1.3e6 | #1219 |

## 3. Classification

`CLASSIFICATION.md` has every file with its class, the D-parsing lines, how the rows were solved and a note. Rule: appendix A, A0 and A0.1. Counts at 0bdd0044:

| class | files | meaning |
|---|---|---|
| (a) | 41 | plots, labels, printed comparisons, thresholds; includes c-shaped uses whose result is quoted coarse (`formula_refit.py`: δΔ/weight ≤ 8e-5; `algfit.py`: z ≤ 0.08; `lowD_logslope.py`; `step_test.py`; `solver/basics/eeg_gap.py`) |
| (b) | 34 | keys, windows, sorts, joins (`export_delta_all.py`: 52 sites, none computes a Δ from `float(D)`; `check_numbers.py`: 103 sites) |
| (c) | 8 | fits, interpolation or differences of Δ, listed next |
| n | 7 | name clash or another table (`fold_mirror.py`, `fold_plan.py`: a function `delta_series`; `solver/matter/ell_fit.py`: a function `delta_fits`; `dd_fits.py`: `cloud_scan_rows.csv`; `loader_fix/*`) |

**Key collisions** (`key_collisions.txt`): no table has two distinct D decimals that share a float key, a `round(·, 5)`, `round(·, 6)` or `round(·, 9)` key. `round(·, 4)` merges
D 67.74217 (dd, T48-up70) and 67.742203 (qd/kf21) in `delta_all.csv` (2541 → 2540 keys); `round(·, 2)` merges 517 of 2541 rows (`stall_summary.py` keeps the nearest D,
`check_numbers.py:4638` keys by it). A float key cannot miss between two tables that carry the same string; it misses if one side is computed (`D0 + k·h`) or rounded.

**The 8 (c) readers at 0bdd0044** (z from `screen.txt`, run results from section 4):

| reader | rows | today's parse | z (δΔ/σ) of its rows | right reading | run |
|---|---|---|---|---|---|
| `hp/track_c.py` | dd, qd (double), chain_fit (decimal) | `float(r["D"])`, key `round(D, 6)` | dd 0.47, qd 0.12, chain 8e-8; **round(D, 6): 2.5 on 12 chain rows** | float for dd, qd; decimal for chain; no rounding | yes (4 readings) |
| `hp/dd_fits_mp.py` (`load_points`, the README's fits, 18 files inherit it) | dd | `round(float(c[0]), 6)` | 0.05 against the 1e-15 fit residual; the extrapolation amplifies ×1e9 | float (correct today) | yes, R2 |
| `hp/qd_remainder.py` | qd + dd fit | `float(r["D"])` key, `mp.mpf(D)` | 1.2 | float (correct today) | yes |
| `hp/formula_cut_fit.py` | dd, lowD best | `round(float(D), 6)`, `arb(float(d))` | 0.08; output printed to 20 digits and byte-compared by `--verify` | float (correct today) | yes |
| `hp/track_c_direct.py` | direct records | `round(float(D_str), 6)` | 2828.43 and 5656.85 move 2.5e-7, 4.9e-7 | decimal | yes |
| `hp/sing_core.py` | qd, kf21, dd, chain, ladder | `mp.mpf(p["D"])` (exact, all kinds) | 0.12 (qd, kf21: **read at the wrong D**), dd 0.47 | by kind | no: points file needs raw ladder folders |
| `hp/chain_vs_series.py` | qd reference, chain states | float key; `mp.mpf(D_str)` | 1.2 | already by kind | no: needs raw chain states |
| `hp/err_scatter.py` | qd, dd | float key | | float (correct today) | no |

## 4. The (c) readers run both ways

Readings: **V0** main as it is (float(D), `round(D, 6)`); **V1** `float(D)` without the rounding; **V2** by row family (`kind`: chain_fit at the decimal, dd and qd at the
double); **V3** every row at its decimal. The patch in `kind` mode reproduces V0 byte for byte where the readers have no rounding: `qd_remainder.py`, `formula_cut_fit.py`,
`dd_fits_mp.py 10 37.5 --clean --dmax=60.1` (`runs/qdrem_kind.log`, `fcf_kind.log`, `ddfits_R2_kind.log` equal their V0 logs) and unpatched `track_c.py csv` reproduces
`hp/data/delta_series.csv` byte for byte (`runs/delta_series_base.csv`).

### 4.1 `hp/track_c.py real` (`cd hp && python3 track_c.py real --out=F`; logs `runs/trackc_real_{float,policyfloat,kind,exact_dx}.{log,json}`)

| D | Δ V0 (main) | Δ V1 | Δ V2 (proposed) | Δ V3 | V2 − V0 | E V0 → V2 | (V2 − V0)/E |
|---|---|---|---|---|---|---|---|
| 245.64 | 1.68567635088499437 | 1.68567635088221284 | 1.68567635088221284 | 1.68567635088208992 | −2.78e-12 | 8.16e-11 → 8.26e-11 | −0.034 |
| 250 | 1.68495520594999688 | 1.68495520594730839 | 1.68495520594730839 | 1.68495520594716084 | −2.69e-12 | 8.54e-11 → 8.70e-11 | −0.031 |
| 255 | 1.68415825932563473 | 1.68415825932305313 | 1.68415825932305314 | 1.68415825932287518 | −2.58e-12 | 8.97e-11 → 9.22e-11 | −0.029 |
| 259.5 | 1.68346700863479240 | 1.68346700863230595 | 1.68346700863230595 | 1.68346700863209867 | −2.49e-12 | 9.36e-11 → 9.70e-11 | −0.027 |
| 300 | 1.67817101541482534 | 1.67817101541299891 | 1.67817101541299892 | 1.67817101541244972 | −1.83e-12 | 1.35e-10 → 1.45e-10 | −0.014 |
| 400 | 1.66965806410548637 | 1.66965806410221135 | 1.66965806410221136 | 1.66965806410037861 | −3.27e-12 | 2.58e-10 → 2.86e-10 | −0.013 |
| ∞ | 1.64389374525816191 | 1.64389374521008685 | 1.64389374521008686 | 1.64389374520183969 | −4.81e-11 | 2.26e-9 → 2.66e-9 | −0.021 |

Where the shift comes from: V0 → V1 (removing `round(D, 6)`) −2.8e-12 at D 245.64 and −4.8e-11 at ∞; V1 → V2 (chain rows at their decimal) +1e-18 to +7e-18; V2 → V3 (also reading dd and qd at the
decimal, the wrong reading) −1.2e-13 at 245.64, −1.8e-12 at 400, −8.2e-12 at ∞. So the whole V0 → V2 shift is the rounding of the 12 chain rows
(D 239.02578125, ..., 245.6366177558899: kind chain_fit, all from `delta_replaced.csv`, since `delta_all.csv`'s chain_fit rows end at D 215.13; `track_c.table_rows()` merges both; the rounding moves their Δ by up to 8.8e-11 against err 3.4e-11).

Other quantities of the same run (V0 → V2): slope Δ₁ median 10.375285427 → 10.375285447, range 10.375275-10.375286 → 10.375275-10.375286; the central fit changes from 1/(D−2) K20 D10 to
K20 D20, its residuals on D 150-245 from max 2.76σ, rms 0.45σ, at most 9.68e-11 to max 0.72σ, rms 0.10σ, at most 2.88e-11 (smaller residuals with D read at the chain rows' decimal);
"the track C series minus chain_fit at D 215" from +7.69e-13 to −1.20e-12; the limit's s from 3.28e-11 to 4.73e-11.

`hp/data/delta_series.csv` regenerated (`track_c.py csv`, `runs/delta_series_kind.csv`): 170 rows change. The 16 series rows (D 250-400) by −1.8e-12 to −3.3e-12 (at most 0.031 E), the 153 chain-value rows by
at most 2.8e-12 (0.034 E), the limit row by −4.8e-11 (0.021 E); every E grows (D 250 8.54e-11 → 8.70e-11, D 400 2.58e-10 → 2.86e-10). The stored fingerprint of the input rows (`1dfd8f202ae8b466`) is the same, since it hashes the rows' text, not the D used.

**Quoted numbers that move (V0 → V2)**, with the files that quote the old value:

| quantity | old | new | change against its E | quoted in |
|---|---|---|---|---|
| Δ(250) | 1.684955205950 | 1.684955205947 | within error (−0.031 E) | README.md:574, notes/LARGE_D_WALL.md:625, `delta_series.csv`, `data/float64_audit.csv:2001,2024` |
| E(250) | 8.54×10⁻¹¹ | 8.70×10⁻¹¹ | | README.md:575, LARGE_D_WALL.md:625, `float64_audit.csv:2002,2025` |
| Δ(300), E(300) | 1.678171015415, 1.35×10⁻¹⁰ | 1.678171015413, 1.45×10⁻¹⁰ | −0.014 E | README.md:575, LARGE_D_WALL.md:626, `float64_audit.csv:2003-2004,2026-2027` |
| Δ(400), E(400) | 1.669658064105, 2.58×10⁻¹⁰ | 1.669658064102, 2.86×10⁻¹⁰ | −0.013 E | README.md:575, LARGE_D_WALL.md:627, `float64_audit.csv:2005-2006,2028-2029` |
| the limit, E | 1.6438937453, 2.26×10⁻⁹ | 1.6438937452, 2.66×10⁻⁹ | −0.021 E | README.md:575-576, LARGE_D_WALL.md:628, `delta_series.csv` (limit row), `float64_audit.csv:2007-2008` |
| central fit residuals | 2.7σ, rms 0.44σ, at most 9.6×10⁻¹¹ | 0.72σ, rms 0.10σ, at most 2.9×10⁻¹¹ | | LARGE_D_WALL.md:618 |

Every shift is below its E (a spread over fit choices, section 1). Each changes the last quoted digits: the 12th decimal of Δ(250), Δ(300), Δ(400), the 10th of the limit, the third digit of each E.

### 4.2 `hp/dd_fits_mp.py 10 37.5 --clean --dmax=60.1` (README.md:829; `runs/ddfits_R2_{float,kind,exact}.log`, `cmp_logs.py`)

V0 = V2 (byte for byte). V3 (blanket exact; wrong for these rows) changes 93 of 349 printed numbers. The limits (unit: the last printed digit):

| model, degree | limit V0 | limit V3 | V3 − V0 |
|---|---|---|---|
| 1/D 14 | 1.6438938652 | 1.64389386522 | +2e-11 |
| 1/D 16 | 1.64389378865 | 1.64389378855 | −1.0e-10 |
| 1/D 18 | 1.64389398046 | 1.64389398023 | −2.3e-10 |
| 1/D 20 | 1.64389522197 | 1.64389523408 | +1.21e-8 |
| 1/n 16 | 1.64389399266 | 1.64389399268 | +2e-11 |
| 1/n 18 | 1.64389383617 | 1.64389383598 | −1.9e-10 |
| 1/n 20 | 1.64389402571 | 1.64389402652 | +8.1e-10 |

The fits' max\|res\| moves up by 1e-16 (3.6 → 3.7e-15 and the like) in seven rows; the predictions of the 1/D and 1/n models at D 40-100 change by up to 1.4e-10 (1/D degree 20 at D 100). None of these printed limits is quoted verbatim
in README.md or the notes; the quoted held-out errors are unchanged at their two digits. The amplification from the rows' δΔ ≤ 5e-17 to the shift of 1.2e-8 (degree 20) is about 3e8.

### 4.3 `hp/qd_remainder.py` (`runs/qdrem_{float,kind,exact}.log`)

V0 = V2 byte for byte. V3 changes 75 of 516 printed numbers: the residuals `qd − fit` (two printed digits, 1e-16 to 1e-12) by 1e-17 to 1e-15 (the largest change, 1.0e-15, is in the 1/D degree 16 and 1/n degree 18 rows).

### 4.4 `hp/formula_cut_fit.py` (`runs/fcf_{float,kind,exact}.log`)

V0 = V2. V3: Δ∞ 1.6438937452593365130 → 1.6438937452595290848 (+1.93e-13), Δ(3) 1.91990721475 → 1.91991209638 (+4.9e-6), max |r|/σ 3.72 → 3.7187, χ²/dof 0.104 unchanged. The script
rewrites `hp/data/formula_cut.json` in its own tree (I ran it in copies and restored the file; `~/w1224`'s is untouched). The numbers above are the refit on today's tables; the stored file (fitted to the tables of 437b82a5) has 1214 points and max |r|/σ 3.47, which `check_numbers.py`'s `formula_cut` quotes, and `--verify` is meant to fail on today's tables.

### 4.5 `hp/track_c_direct.py real` (`runs/tcd_{base,kind}.log`, inputs: `I1088-{dh370,dh610,mac-a}/**/direct_s.jsonl` from the raw repository, sparse checkout in `~/raw1224`)

V0 → V2: Δ∞ 1.64389374513620111 → 1.64389374513620793 (+6.8e-15), E 6.81e-10 → 6.60e-10; the nine direct points' fitted values move by 2e-15 to 6e-15. No document quotes these numbers.
(The V2 run includes track_c's chain-row change, so it is not the direct points' rounding alone; 2828.43 and 5656.85 are the only points moved by it.)

## 5. `check_numbers.py`

2583 items in 118 checks, 117 of which ran (`hopf_law` unavailable: no hpkernel; as `hp/checks_partial.py` reports on this machine). All pass at 0bdd0044 on a clean tree (`runs/items_base2.json`).

| tree | items whose value changes | items that fail |
|---|---|---|
| patched, family-aware (V2), `delta_series.csv` as stored | 0 | 0 |
| patched, blanket exact (V3), as stored | 3: `short_forms` 40-61 c1 (+1.8e-15), c2 (−5.7e-14), margin (−1.3e-17), each ≤ 6e-9 of its unit | 0 |
| patched, V2, `delta_series.csv` regenerated (`track_c.py csv`) | 14 | **14**: `proposed_readme` 8 (the series at D 250, 300, 400 and its limit, and each E), `series_rows` 6 (D 250, 300, 400, value and E) |

Which readers does it check? Track C: its numbers are read from the stored `delta_series.csv` (items `series_rows`, `proposed_readme`), and `series_input_kinds` calls `track_c.load_real` to count rows by kind
(the count does not move). `dd_fits_mp.load_points` is checked by `loader_exact` (hi + lo exactly) and feeds `short_forms` and the Δ∞ items. `formula_cut` reads the stored JSON.
`qd_remainder`, `chain_vs_series`, `sing_core`, `sing_data`, `err_scatter`, `track_c_direct` and `algfit` are not mentioned in it (`grep -c` = 0). Its own 103 D-parsing lines are class (b) except
`check_numbers.py:1290` (refit error, δΔ 8e-17 against a unit of 1e-14: c-shaped, coarse).

## 6. The proposed check: `hp/d_readers.py check` (uncommitted in `~/w1224/hp`, with `hp/exact_d.py`)

It is built like `hp/dd_parts.py check`: a registry of every tracked .py that names a D-keyed table (or a loader of one) and parses D with `float()` (90 entries: class, how the rows were solved, number of such lines, a note),
and five rules plus planted controls:

| rule | fails when |
|---|---|
| R1 | a file parses D with `float()` and is not in `REGISTRY` (a new reader must be classified) |
| R2 | a registered file's number of such lines differs from the registered one (a new `float(D)` in a classified file is reviewed again) |
| R3 | a class (c) file does not import `exact_d` (D goes through `key()`, which reads each row the way it was solved) |
| R4 | a class (c) file keys a row by `round(D, k)` |
| R5 | a registered file is missing |
| P1-P3 | a planted fit with `D = float(r["D"])` is not found, or the same fit through `exact_d.key` is found |

Results (`d_readers_check.txt`): the fixed tree passes (exit 0). Controls, each exit 1 (the check must fail):

| control | fails on |
|---|---|
| `--root=<export of 0bdd0044>`: **today's (c) readers** | R2 (`chain_vs_series.py` 1 found/0 registered, `dd_fits_mp.py` 2/1, `err_scatter.py` 5/3, `formula_cut_fit.py` ...), R3 (all 8 (c) readers, among them `track_c.py`, `qd_remainder.py`, `sing_core.py`, `track_c_direct.py`), R4 (`track_c.py`) |
| `--mutate=source` (appends the old `D = float(r["D"])` to `hp/track_c.py`) | R2: 4 found, 3 registered |
| `--mutate=import` (takes the `exact_d` import out of `hp/track_c.py`) | R3 |
| `--mutate=registry` (removes `hp/plot_big_picture.py`) | R1 |

Limit: it pins that each reader was looked at, and that every (c) reader routes D through `exact_d`; it cannot tell that a reader registered as (a) or (b) fits Δ with its float. The count in R2 is the guard for that. It does not
test a reader's output; `check_numbers.py` does that only for stored tables (section 5).

## 7. Discrepancies

- **The premise** (issue #1224, t5's last comment on #1218, and my task prompt: "parse the D column exactly ... never `float(D)`"; the repository's AGENTS.md has no such rule yet): false for the qd and kf21 rows (tested) and the dd rows (by code), so `float(D)` is the right reading of every row below D 74.
  t5's "the rule goes into AGENTS.md" (last comment on #1218) would, as worded, make `sing_core.py`-style exact reads of qd and kf21 rows the norm. Proposed wording in section 9.
- **File counts:** the issue says 31 files, #1218 says `export_delta_all.py` 41, `check_numbers.py` 64. Same patterns on the same tree (`git grep`) find 90 files and, in `export_delta_all.py`, 52 sites, in `check_numbers.py`, 103 (the scan also counts
  `round(float(c[0]), 6)`, positional readers and `D_str`, `D_to`, `Db`).
- `round(D, 6)` in `track_c.py` is a different defect from `float(D)`: it moves D by up to 5e-7, about 4e7 times the half-ulp, on 12 chain rows.
- `notes/LARGE_D_WALL.md:618` says rms 0.44σ for the central fit's residuals; `track_c.py real` at 0bdd0044 prints 0.45.
- `hp/review/rv2_data.py:11` already says that every D of `delta_dd.csv` "is the float the solver ran at"; the issue's text contradicts it.
- The 12 chain_fit rows with long D strings are in `hp/data/delta_replaced.csv`, not `delta_all.csv`; `track_c.table_rows()` merges both.

## 8. What could not be done, and why

- `hp/sing_core.py`, `hp/chain_vs_series.py`, `hp/err_scatter.py`: not run. `sing_core` reads the points file of `sing_data.py`, built from raw ladder folders (I1098-*, states), not fetched; `chain_vs_series` needs the raw chain states; `err_scatter` was classified and patched, not run.
  Their effect is estimated from the z of their input rows only (`screen.txt`: 0.12 for the 113 qd and kf21 rows of `sing_core`, 0.47 for the dd rows at σ = 1e-16); for a fit that extrapolates, the shift of the output is that times an amplification (about 4e4 for Track C, V2 → V3 at D 400; about 3e8 for `dd_fits_mp`, degree 20).
- `hp/export_delta_all.py` (the producer, 52 sites) and `hp/update_delta.py`: read, not run (they need the full raw repository and, for some paths, hpkernel). All 52 sites are keys, windows, sorts or functions of D feeding an `err` (relative change ≤ 1e-14); I found no path from `float(D)` to a Δ.
- `dd_fits_mp.py` commands R1, R3, R5, R6 of `notes/LOADER_FIX.md` (267 s to 4422 s on other machines): only R2 was run both ways. `algfit.py` and `formula_refit.py` were classified from input z (0.08 and 8e-5) and not run.
- Pinned and chain_fit rows: the semantics of their D could not be tested (err 1e-15 and 3e-11 are above the shift). dd rows: the test was void; the code reading rests on `scan_hp.py` and `rv2_data.py`, the states themselves were not inspected.
- `hopf_law` of `check_numbers.py` (needs hpkernel): its items could not be compared.
- No document edit: the README, notes and papers are not touched; the new numbers above are for t5.

## 9. Proposed AGENTS.md text (for t5; not applied)

> - **D of a table row.** A Δ is the value at the D its solver ran at. The dd, qd, pinned and kf21 rows (D ≤ 73.3) ran at the double nearest the D string: read `float(D)`. The direct, ladder_fit, chain_fit and series rows ran at the decimal
>   of the string: read it with `mpf(s)`, `arb(s)` or `Fraction(Decimal(s))`, never `float(s)`. `hp/exact_d.py` (`key(s, kind, table)`, `exact(D)`) does both. Never round D to make a key and then use the key as an abscissa (`round(D, 6)` moved 12 chain rows by 5e-7 in
>   `track_c.py`). `python3 hp/d_readers.py check` fails on a reader that parses D with `float()` and is not registered with a class. For a table of unknown family, fit a smooth curve through it with both readings: the right one drops the scatter to the rows' err
>   (`~/out1224/premise_test.py` is an example).

## 10. Reproduce

All from `~/out1224` unless stated; data `~/w1224/hp/data`.

```
python3 -I reader_scan.py ~/w1224 > readers.csv; python3 -I classify.py ~/out1224/tree_base > classification_base.csv
python3 -I row_sensitivity.py ~/w1224/hp/data                     # S1, C1-C3 (--mutate=f32|r6)
python3 -I premise_test.py ~/w1224/hp/data; python3 -I premise_test2.py ~/w1224/hp/data   # P1, P3b, P2b, P4 (and premise_test3-5: P2c, kf21, pinned)
cd tree_base/hp && python3 track_c.py real --out=F ; cd ../../tree_exact2/hp && EXACT_D_POLICY=kind python3 track_c.py real --out=F
python3 dd_fits_mp.py 10 37.5 --clean --dmax=60.1   (both trees; EXACT_D_POLICY=exact for V3)
python3 qd_remainder.py; python3 formula_cut_fit.py; python3 track_c_direct.py real RAW/I1088-dh370 RAW/I1088-dh610 RAW/I1088-mac-a --out=F
python3 -I items_dump.py TREE OUT.json; python3 -I items_cmp.py A.json B.json
cd ~/w1224/hp && python3 d_readers.py check [--mutate=registry|source|import] [--root=DIR]
```

---

# Appendix A: pass rules and amendments, in the order written (before the runs they govern)

## A0. Classification rule (written before any real-data run)

A *reader* is a .py file (tracked in main at 0bdd0044) that opens one of the D-keyed tables in `hp/data/` and takes D from a
row. Each *use* of D in a reader gets one class:

| class | rule | effect of float(D) |
|---|---|---|
| (a) display | D only reaches a plot axis, a label, a print or a filter threshold far from any stored D (a window like `D >= 100`) | none that reaches a quoted number |
| (b) key or match | D is a dict key, a set member, an equality or `abs(d1-d2) < tol` match, a sort key, or a join between tables | a float key collides if two distinct decimals share one double (spacing 2.8e-14 at D 128-256, 1.4e-14 at 64-128), and misses if the other side is not the same double (a computed D such as `D0 + k*h`, or a table whose text differs in digits) |
| (c) numeric | D (or a function of it) is a regressor or abscissa of a fit, an interpolation, an extrapolation, a difference quotient or a model value, **and** Δ or a quantity built from Δ at D ≥ 100 is used with a tolerance finer than about 1e-15 | the abscissa moves by up to half an ulp (1.4e-14 at D 128-256); the model value moves by `|dΔ/dD| * 1.4e-14` (about 2e-18 near D 250) |

Tie-breakers.
- A use that mixes classes takes the strictest one (c over b over a).
- (c) needs a path from `float(D)` to a quoted number. A (c)-shaped use that only feeds a plot, or whose result is quoted
  to fewer than 12 digits, is (a) and noted as "c-shaped, quoted coarse".
- A use whose D is below 100 and whose quoted result has no digit below 1e-15 is (a) with a note.
- A use that already reads the exact decimal (`Fraction`, `Decimal`, `mp.mpf(str)` kept as the string, or the `D_str`
  column of `lam_gauge_fit.py`) is *exact* and listed apart.
- A reader that never parses D (it reads only Δ columns by row order or by a precomputed key) is "no D".
- "Quoted number" means a number printed in README.md, the papers, notes/ or `check_numbers.py`'s targets, found by
  grep on the changed digits.

Pass rules for the changed-number test (step 3), fixed before the runs:
- A quoted number is *changed* if its printed digits (to the digits quoted in the file) differ between the float(D)
  and the exact run. A change below the quoted error bar is listed as "within error"; one at or above is listed
  as "exceeds error".
- A patched copy passes its control if a deliberately worse reading (D rounded to float32, or D shifted by 1e-9) moves the
  number by much more than the float(D)-to-exact difference, so the runs can see a D shift at all.
- The proposed check passes if it exits 1 on a tree that contains a known (c) reader (the unpatched one) and exits 0 on
  the tree where that reader is converted.

### A0.1 Amendment to the (c) rule, before any reader was run

The first draft limited (c) to D ≥ 100. #1218 (the direct rows at D 250-265, err 1e-21 to 1e-25) and the qd rows at D 67.7-73
(err 2.4e-23) show that what counts is the size of the shift against the row's err, not D alone. So (c) is decided by the
effect size δΔ = |dΔ/dD| · |float(D) − D| of each row the reader fits or differences, against the err the reader gives that row
(or the digits it quotes): a use is (c) when some row it fits has δΔ ≥ 0.1 × its err, or δΔ ≥ 0.5 of the last quoted digit.
D ≥ 100 is then a typical case, not the rule. The 1e-15 tolerance in the first draft is dropped.

### A0.2 Step S1: per-row sensitivity table (run before the readers)

`~/out1224/row_sensitivity.py` gives, for each row of each D-keyed table, δΔ = slope(D)·(float(D) − D), with D exact
(Fraction(Decimal(s))) and slope the secant of `delta_all.csv`'s Delta column between the nearest rows at least
max(0.01, 1e-4·D) away on each side. It also gives z = δΔ/err for the table's own err column.

Pass rules, fixed before the run:
- C1 (control against known numbers): for the seven direct rows D 253.06821491606533, 255.05502977642467, 256.5686101485725,
  258.06797467813294, 259.89943950473935, 259.903, 265.08, |z| must match t5's list in #1218 (45, 57, 11047, 24, 44, 489, 256)
  within 10% each. If not, S1 is not trusted and the table is not used.
- C2 (sign): dh370's shift in #1218 is P(D_dec) - P(D_float), so δΔ = Δ(float(D)) - Δ(D) has the opposite sign: z must be
  positive at D 256.5686101485725 (+1.1e4) and negative at D 259.903 (-4.8e2). The convention is checked, not assumed.
- C3 (mutation): feeding the script D rounded to float32 instead of float64 must raise max |z| by at least 1e5.

### A0.3 Step P: premise test, "Δ is the value at the exact decimal of D" for the tables beside delta_all.csv (written before it ran)

#1218 and #1219 tested this for the direct and ladder_fit rows (D ≥ 216). `hp/review/rv2_data.py:11` says of the dd rows "every D is
the float the solver ran at", and `solver/quadform/algfit.py` says some qd rows carry a D rounded to 4 decimals. So the premise is
tested here for the tables whose rows the (c) readers fit: delta_qd.csv (D 67.74-73.0), and the dd rows of delta_dd.csv at D 45-60.1.

Test: for rows whose δΔ (S1's secant slope times float(D) − D) is ≥ 1e-17 in magnitude, compare the scatter of Δ about a smooth fit when
the abscissa is (X) Fraction(Decimal(D string)) and (F) float(D string).
- qd: Chebyshev polynomial of degree k = 6..14 in D over all 53 rows of delta_qd.csv, least squares in mpmath at 60 digits; rms
  residual over those rows, X against F.
- dd: for each dd row of D 45-60.1 with |δΔ| ≥ 1e-17, the leave-one-out prediction from a degree-4 polynomial through its 8 nearest
  neighbours (4 each side, by D), X against F; rms of (prediction − Δ) over those rows.
Pass rules:
- P1: for qd at every k in 8..12, rms(X) ≤ 0.1 × rms(F), and rms(F) ≥ 3e-18. Then the premise holds for qd rows (exact decimal).
- P2: for dd, rms(X) ≤ 0.5 × rms(F) with at least 30 rows. Then the premise holds for dd rows. If rms(F) ≤ 0.5 × rms(X) the premise is
  false there (Δ is at the double) and the audit's "exact" reading would be the wrong one for those tables. Anything between: undecided.
- P3 control: shift every Δ by +δΔ_i (the emulation of an exact reader fed float D) and the verdicts must swap, X worse than F by the
  same ratio. If they do not swap, the test cannot tell the two readings apart and the premise stays untested.

#### A0.3a Result of step P as first run, and amendments (before further runs)

First run (`~/out1224/premise_test.py`, `premise_test.txt`): qd, k = 12: rms residual about the smooth fit 8.3e-18 with the exact decimal as abscissa (X)
and 6.0e-24 with float(D) (F). P1 as written (X ≤ 0.1 F) is not met, and the reverse holds by 1.4e6: **the qd rows were solved at the double,
not at the decimal.** P2 (dd, rms of LOO errors) is undecided: the rms is 2.6e-14 for both readings, set by a few outliers, not by the
rows' 3-7e-18 scatter. P3 as written (shift Δ by +δΔ and the verdict must swap) was misconceived: it assumed X-true data. It gave X/F = 2.0
at k ≥ 9, which is the right outcome for F-true data (the shift doubles the X residual and sets the F residual to |δΔ|).

Amendments, written before the next runs:
- P3b (control, replaces P3): shift Δ by −δΔ_i, which turns F-true data into X-true data; the test must then give rms(X) ≤ 0.1 rms(F) at
  every k in 10..14 for qd. If it does not, P1 cannot tell the readings apart and its verdict is void.
- P2b (dd, robust): over the dd rows of D 45-60.1 with |δΔ| ≥ 1e-17, take the paired |e_F| − |e_X| of the LOO errors for the rows with both |e| < 1e-15
  (outliers out). F-true if the median is negative and a sign test gives p ≤ 0.05; X-true if the median is positive and p ≤ 0.05; else undecided.
- P4 (direct rows D ≥ 250, a replication of #1218's verdict by independent code sharing only the table): weighted least squares of Δ on a
  Chebyshev polynomial of degree K = 12..19 in 1/D (arb 256 bits not needed; mpmath 60 digits), weights 1/err, abscissa X or F.
  X-true if χ²/dof(X) ≤ 0.5 χ²/dof(F) at every K and χ²/dof(X) ≤ 4; F-true if the reverse.
- P5 (pinned rows, delta_pinned_qd.csv): not a discriminating test (8 D, two pins): reported as undetermined unless P1's reading applies.

#### A0.3b Results of P3b, P2b, P4, and one more test before reading further

- P3b PASS: with Δ − δΔ the qd test gives rms(X)/rms(F) of 1e-3 to 1e-4 at k = 10..14, so the test sees either reading.
- P4 X-true for the direct rows D ≥ 250 (35 rows): χ²/dof 0.03-0.045 with the decimal, 2.4e5-2.8e6 with the double, K 12..19. This replicates #1218.
- P2b "X-true", but weak: 12 rows qualify and the sign test gives p = 0.039. It contradicts nothing yet, and the code reading (JSON `D` floats written by
  `scan_hp.py`, `hp/review/rv2_data.py:11`) would predict F-true for the dd rows. A better-powered test is needed before the dd rows are called either way.
- P2c (pass rule written now, before it runs): all dd rows of D 45-60.1 with |δΔ| ≥ 3e-18 whose two LOO errors are both below 1e-16 (degree 4, 10
  nearest neighbours). X-true if Σe_F² − Σe_X² > 0 and the two-sided sign test gives p ≤ 0.01 with at least 60 rows; F-true for the reverse; else
  undecided. Control: the same on Δ − δΔ must give X-true.

#### A0.3c Results of P2c and the kf21 test; one more test before reading further

- P2c on the dd rows (D 45-60.1, 129 rows used): F closer in 80, X closer in 49, p 0.008, "F-true", **but its control (Δ − δΔ) gave 62 : 66, p 0.79,
  "undecided"**, and Σe² differs by 2% only (3.82e-31 against 3.73e-31, the rows' own noise of about 1e-16 dominates). The control failed its rule, so
  the verdict is void: **the dd rows' D semantics are undetermined by these tests.** Code evidence only: `hp/anm_run.py:571` reads `mp.mpf(m["D_str"])` where a
  state has D_str and `mp.mpf(float(m["D"]))` where it does not (older states), and `scan_hp.py` records hold a JSON float D.
- kf21 rows (delta_kf21.csv, 56 D, 30 with |δΔ| ≥ 1e-17), same fit as P1: at k = 14 rms(X) 1.07e-17, rms(F) 1.3e-27: **F-true, as the qd rows.**
- Next (pass rule fixed now): the pinned rows of delta_all.csv (835 rows, D 67.77-73.27; their err carries the freezing cut, a smooth
  function of D, so local scatter can be much smaller than err). Same LOO test as P2c on Δ's parts (degree 4, 10 nearest neighbours, rows with |δΔ| ≥ 3e-18 and both
  |e| < 1e-16, at least 60 rows used): F-true or X-true when Σe² differs in that direction and p ≤ 0.01; the control Δ − δΔ must come out X-true and Δ + δΔ
  F-true, or the verdict is void.


### A1. Rules for the runs of section 4 and for the check, and when they were fixed

Stated honestly: these were set when the patch was made, in the scripts' docstrings and in my working notes, after the first track_c run had shown a shift, and before the runs that evaluate them.
- Patch control: with `EXACT_D_POLICY=kind` a reader that has no `round(D, k)` must reproduce the unpatched reader's log byte for byte, and unpatched `track_c.py csv` must reproduce the stored
  `hp/data/delta_series.csv` byte for byte. Result: `qd_remainder.py`, `formula_cut_fit.py`, `dd_fits_mp.py R2` equal; `track_c.py csv` equals the stored file. Pass.
- Attribution control for track_c: V1 (no rounding) − V0 must carry the shift, V2 − V1 must be below 1e-15 (the chain rows' δΔ ≤ 2.5e-18). Result: −2.8e-12 and 1e-18. Pass.
- The first track_c "exact" run, made with an mpf-keyed patch, and the DX-keyed rerun (same arithmetic) must give identical logs. Result: identical (`cmp`). Pass.
- Check `hp/d_readers.py`: it must exit 0 on the patched tree and 1 under `--mutate=registry`, `--mutate=source`, `--mutate=import` and `--root=` the export of 0bdd0044; the planted fit must be found (P1) and
  the same fit through `exact_d.key` must not (P2). Result: as in section 6. Pass.
- Two of my own artifacts, found and removed: (i) the first `check_numbers` item dump was taken after `formula_cut_fit.py` had rewritten `hp/data/formula_cut.json` in the working copy (it made the `formula_cut`
  items differ); the stored file was restored and the dumps rerun (`items_*2.json`, `items_newseries`); (ii) the first output path of `items_dump.py` was relative to the tree's directory and failed; fixed.
