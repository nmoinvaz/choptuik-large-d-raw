# #1319 report: every committed table names the script that makes it

Started 2026-12-22 03:07 UTC, wrote this at 03:33 UTC (`date -u`). Worktree `~/w1319`, branch `wip/i1319-csv-makers`.
Patches: `~/out1319/patches/` (24 files, `git format-patch origin/main..HEAD`; the last two are mine).

## Verdict

Done, with two things to know.

- **All 45 tables are accounted for** (`~/out1319/tables.csv`): 38 have their maker in the tree, 3 have it only in the
  raw-data repository, 4 are typed by hand. The task counted 44; the 45th is `tests/gmpy2_backend/runs.csv`, which t5's
  substring count matched inside `float64_audit_runs.csv`. Its maker is `tests/gmpy2_backend/runs_csv.py`.
- **`hp/nec_angle.py` reproduces the table's angle** at every state tried (D 3.04315, 4, 8, 250, 1000) to its stated
  error, and every control fires. LIT_REVIEW's two numbers reproduce: +1.07e-9 at D 4 and +1.70e-13 at D 1000
  (these are alpha measured minus 2 arccot(D − 1), not errors).
- **Checks of step 3.** Of the tables whose input is in the repository, both (`implosion_radial_roots_n3.csv`, `_n5.csv`)
  are byte for byte equal on rerun. 12 more were rerun from raw-data inputs: all byte for byte equal.
- One thing is not clean: the inherited AGENTS.md fails `wrap_prose.py --since origin/main` (see "Wrong in the repository").

## Commits on the branch (mine)

| hash | title |
|---|---|
| `1a4ace77` | nec_angle.py: measure the NEC lines' angle on a stored state |
| `bb15bac6` | check_csv_makers.py: every tracked CSV names the script that makes it |

The 22 commits below them are the two reviewed branches already in the worktree.

`bb15bac6` holds `check_csv_makers.py`, `data/csv_makers.csv` (32 rows, sorted by file), the `csv_makers` job in
`.github/workflows/lint.yml`, the line in `.githooks/pre-push`'s list of lints (the one place the repository lists them),
two index lines in SOFTWARE.md, and the folder count `make_doc_index.py write` changed (hp 390 to 391).

No registry existed that fits (SOFTWARE.md's tables list folders; `hp/data/` has no README; `make_doc_index.py` indexes
notes and folders). So `data/csv_makers.csv` is new. Columns are file, maker, command, note. `file` may be a glob
(`hp/data/stretched_*_mconv.csv`), `maker` is a tracked script, `raw:FOLDER/script`, or `hand`.

## Commands run

| command | exit | decisive line |
|---|---|---|
| `check_csv_makers.py` | 0 | 176 tracked CSVs: 131 named by a script, 52 covered by the registry (8 by both), 32 registry rows |
| `check_csv_makers.py --mutate=plant` | 1 | FAIL zz_planted_table.csv: named by no tracked script and covered by no row of data/csv_makers.csv |
| `check_csv_makers.py --mutate=stale` | 1 | FAIL data/csv_makers.csv: zz_no_such_table_*.csv matches no tracked CSV |
| `check_csv_makers.py --mutate=gone` | 1 | FAIL ...: hp/data/chart_offset_w56.csv: maker zz_no_such_maker.py is not a tracked file |
| `check_csv_makers.py --mutate=typo` | 2 | an unknown mutation name exits 2, so a typo cannot pass for a failing control |
| `wrap_prose.py --since origin/main` | **1** | AGENTS.md: 2 prose lines over 120, 1 at origin/main (inherited, see below) |
| `proof_status_lint.py` | 0 | 0 lines listed, 52 results in the reference |
| `check_links.py` | 0 | 1631 links checked, 0 broken |
| `make_doc_index.py check` | 0 | check: pass |
| `solver/proof/check_la_sites.py` | 0 | 281 files, 1240 sites, 1240 exempt |
| `check_proof_table.py`, `readme_bars.py`, `make_findings.py check`, `hp/dd_parts.py check`, `hp/import_precision.py --static` | 0 | the other lints of `.githooks/pre-push` |

The lint counts a name as held by a script when it is not the tail of a longer word (`(?<![A-Za-z0-9_.-])name`). That is
why it finds 45 unnamed tables where the substring count found 44.

## nec_angle (step 4)

`hp/nec_angle.py STATE.npz [--second STATE2.npz] [--table hp/data/nec_angle.csv] [--mutate=NAME]`, numpy only.

**Formula, from the note and the field equations (solver/dss.py).** UV is proportional to p m / c², so the lines are
p = 0 and m = 0. Regularity gives p(−x) = m(x), so p = p₁x + p₂x² and m = −p₁x + p₂x², with σ₂ = lim (p + m)/x² = 2p₂.
Near a zero τ₀ of p₁ the lines have dτ/dx = ∓σ₂/(2p₁′). At the centre a = 1 and the lapse is c₀, so in the orthonormal
frame dT/dR = c₀ dτ/dx, and the vertex angle is α = 2 arctan(c₀σ₂ / (2|p₁′|)). With the centre equation
p₂ = (p₁ + p₁′)/((n + 1)c₀) this gives tan(α/2) = 1/(D − 1), which is the paper's 2 arccot(D − 1). The script does not use
that identity: σ₂ is extrapolated from the first four nodes (polynomial in x², exact weights), so it checks that the
stored node fields carry it. p₁, p₁′, σ₂, c₀ are read at the zero by the trigonometric interpolant of the half-period grid.

States: fetched one blob at a time from the raw-data repository (`git show HEAD:path`), sha256 checked against
`I1150-mac/states.sha256` (10 files, all OK). The raw `nec_angle.py` was not read or run; I read only I1150-mac's README
(the layout of the states, the error terms, the pass criterion) and its CSV. What the two share: the states, the
README's method (σ₂ from nodes, node drop and resolution as the error terms) and the table.

| D | M | alpha measured | table alpha_err (kind) | mine − table | diff to 2 arccot(D−1) | zeros |
|---|---|---|---|---|---|---|
| 3.04315 | 384 | 0.910072584077 | 1.73e-4 (node drop) | +4.3e-10 | −2.56e-4 | 2 |
| 4 | 192 | 0.643501109866458 | 9.35e-8 (node drop) | +5.6e-16 | +1.07e-9 | 2 |
| 8 | 64 | 0.28379416406505 | 5.37e-8 (node drop) | +2.2e-13 | +5.49e-8 | 2 |
| 250 | 32 | 0.00803208550630482 | 3.97e-9 (node drop) | +1.7e-18 | +1.75e-10 | 2 |
| 1000 | 48 | 0.00200200133350186 | 1.63e-11 (node drop) | +1.2e-17 | +1.70e-13 | 2 |

My alpha_err (larger of node drop and the change to the second state) equals the table's alpha_err to three digits at all
five. The two zeros of the period agree to 3e-16 or better. Each ± is a change under a choice, not a bound.

Controls, run at all five states (`~/out1319/run_nec.sh --mutate=NAME`), each exit 1 at every state:

| `--mutate=` | what it does | result |
|---|---|---|
| `c0` | drops the lapse from the angle | angle off the formula and the table |
| `flip3` | flips p₁'s third harmonic | zeros per period 10 at D 3.04315, 6 at D 4, as the README of I1150-mac reports for its control |
| `formula` | compares with α(D + 0.1) | off the formula by more than 3 alpha_err |
| `nodes` | σ₂ from the first node alone | off the formula and the table |

Not reproduced: `centre_tail` (not defined in the note; its values, 1e-23 to 1e-145, are below what the stored double
parts hold in a Fourier tail). `min_rel_v1prime` agrees to 3 digits at D ≥ 4 (mine 9.063 against 9.062 at D 4) and to
0.5% at D 3.04315 (50.41 against 50.15); the table's way of taking the zero's slope may differ.

## Step 3: reruns, each compared with `cmp`

Rerun outputs are in `~/out1319/rerun/`. Inputs from the raw-data repository were fetched file by file into `~/in1319/`.

| table | maker | input | result |
|---|---|---|---|
| `implosion_radial_roots_n3.csv`, `_n5.csv` | euler_radial_tables.py roots | none (in the repository) | identical; 22 s and 38 s |
| `yahil_family.csv` | yahil_table.py | AC29-sprite4/raw/A256_all.jsonl | identical |
| `implosion_nonradial_counts.csv` | euler_nonradial_tables.py | AC75b-sprite3/counts | identical |
| `implosion_nonradial_counts_l17_64.csv` | euler_nonradial_tables.py | AC75d-dh370/counts | identical |
| `implosion_radial_counts.csv` | euler_radial_tables.py counts | AC75-sprite3 | identical |
| `implosion_nonradial_nr2.csv` | nr2_csv.py | AC75d-sprite3/polish/final_eigenvalues.json | identical |
| `implosion_lpath_A.csv`, `_B.csv` | lpath_tables.py | AC75e-sprite3 | identical (script exits 1, see below) |
| `i1153_sigma_by_M.csv` | sigma_by_M.py | I1153-mm5/out/weak | identical |
| `i1153_weak_rule.csv` | weak_rule_csv.py | I1153-dh610/nh/D3.010875 | identical |
| `stretched_w56_mconv.csv`, `_w66_`, `_w102_` | mconv.py | I1302-* (14 files) | identical, each PASS |

Not rerun (input not fetched, or a maker that is not in the tree): chart_offset_w56, corrector_attempts, tmap_walk_lowD,
the i1095 probes, the i1107 pin and bar3b tables, the six trackb2 tables, lowd_form_scaling, alpha_max_singularity,
growth_count, fluid_css_b_modes, _hunterA, _mode_counts, _spurious, and the seven whose maker is raw or by hand.
The commands in the registry for those were read from the scripts' docstrings, not run.

## What is not done

- 31 of the 45 tables were not rerun (list above); 14 were. No `centre_tail` column.
- `hp/data/nec_angle.csv` is still written by the raw script; `hp/nec_angle.py` reproduces its alpha columns one state per
  call but does not write the file. The registry says so.
- The note LIT_REVIEW.md and the CSVs are unchanged.

## Wrong in the repository (reported, not fixed)

1. **AGENTS.md fails the prose-width lint** inherited from `9999edd0`: `wrap_prose.py --since origin/main` exits 1
   ("AGENTS.md: 2 prose lines over 120, 1 at origin/main"). Not my change; the task bars editing it.
2. **t5's count of 44 is one short** (see Verdict).
3. **`euler_radial_tables.py` docstring says `roots --n N`; the script reads only `--n=N`.** `--n 3` prints the docstring
   and exits 1.
4. **`lpath_tables.py` exits 1 on the real data** ("TABLES FAILED": its P7 rule, `< 1e-9` for the extrapolation to
   L = 0, fails: the degree-7 value is 1.1e-5 from 2q − 1). The two tables it writes are byte for byte the committed
   ones. notes/HARMONY.md does not mention P7.
5. **LIT_REVIEW.md** says the differences at D 3.04315 and 3.5 are "1.5 and 2.4 times the resolution change". At
   D 3.04315 the table's alpha_err is the node drop (1.73e-4); the resolution change is 3.7e-5. The ratio 1.48 is against
   the node drop.
6. **My own slip, no effect on the repository:** a `git archive` of a raw-data folder left two partial packs (4.1 GB) in
   `~/raw1319/raw/.git/objects/pack/` before I deleted them; the clone is 18 MB. Single blobs by `git show` are fast.

## Proposed findings row (≤ 400 characters)

numerical evidence: `hp/nec_angle.py` measures the angle of the null-energy-condition lines on a stored state from p₁, c₀ and σ₂ (extrapolated from the first nodes). It matches 2 arccot(D−1) to +1.07e-9 at D 4 and +1.7e-13 at D 1000 (alpha_err 9.4e-8 and 1.6e-11: the change on dropping one node, not a bound). p₁ has 2 zeros per period at D 3.04, 4, 8, 250 and 1000.



## Proposed issue comment

#1319: every tracked CSV now names its maker (branch `wip/i1319-csv-makers`, commits `1a4ace77`, `bb15bac6`).

- `check_csv_makers.py` passes with `--mutate=plant`, `stale`, `gone` each exiting 1. It is in the Lint workflow
  (`csv_makers`) and `.githooks/pre-push`. 131 of 176 tracked CSVs are named by a script; 52 are covered by the new
  `data/csv_makers.csv` (32 rows; 38 tables with their maker in the tree, 3 with it only in the raw-data repository,
  4 typed by hand). The count was 45, not 44: `tests/gmpy2_backend/runs.csv` matched inside `float64_audit_runs.csv`.
- `hp/nec_angle.py` reproduces `nec_angle.csv`'s angle at D 3.04315, 4, 8, 250 and 1000 within its alpha_err (to 6e-16
  at D 4; 4e-10 at D 3.04315, where alpha_err is 1.7e-4). LIT_REVIEW's 1.1e-9 (D 4) and 1.7e-13 (D 1000) reproduce.
  Four controls exit 1 at all five states.
- Reruns, byte for byte equal: both tables with an input in the repository, and 12 more from raw-data inputs.
- Inherited: AGENTS.md fails `wrap_prose.py --since origin/main` (two lines over 120, from `9999edd0`).
- Docs: `euler_radial_tables.py roots` reads `--n=N`, not `--n N`; `lpath_tables.py` exits 1 on its P7 rule while its
  tables match.
