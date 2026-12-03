# I1135-mac/gauss: row 5's remainder in Lean (#1135): Euler's transformation, the first coefficient and Gauss's sum, review and mpmath check

Machine: Nathan's Mac (Apple M5, macOS 27.0.1), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from
venv-314 with mpmath 1.3.0.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

What it proves (`lean/DSS/Proposition2Gauss.lean`), when no parameter of the ₂F₁ involved is a non-positive integer:
uniqueness at 0 for Gauss's equation (`gauss_unique`); Euler's transformation
₂F₁(a, b; c; z) = (1 − z)^(c−a−b) ₂F₁(c − a, c − b; c; z) for ‖z‖ < 1 (`euler`, DLMF 15.8.1); the first coefficient
of the connection formula, A = Γ(c)Γ(c − a − b)/(Γ(c − a)Γ(c − b)) (`connection_full`); and Gauss's sum
₂F₁(a, b; c; 1) = Γ(c)Γ(c − a − b)/(Γ(c − a)Γ(c − b)) for Re(c − a − b) > 0, with the series converging absolutely
(`gauss_sum'`, DLMF 15.4.20). Proposition 2 of paper/math uses none of them.

Code: that file, the review files `lean/review/Axioms1135ga.lean` and `MustFail1135ga.lean`, proof/FORMAL.md and
lean/README.md at 77ac0ecb of choptuik-large-d (branch wip/i1135-whole on main e4feca89). The review runs ran at
d90f2a9c with the review files as committed at 38e1d170 (the run's MustFail file differs only in its header's error
count, `final/MustFail1135ga_run.lean`). The Lean files are the same at d90f2a9c, 38e1d170 and 77ac0ecb.

## The mpmath check (independent; numerical evidence)

`check_gauss_mp.py` sums every ₂F₁ by its own power series, never mpmath's `hyp2f1`, whose evaluation near and at
z = 1 uses the connection formula and Gauss's sum themselves. mpmath supplies its arithmetic, `gamma`, `diff` and
`nsum` (Levin's u-transform, which uses only the terms), at 50 digits. `run_mp.sh` ran it from lean/scratch1135/gauss/
of the worktree, 2026-12-03 09:27–09:28 UTC (`run_mp.log`).

| file | command | exit |
| --- | --- | --- |
| `mp_euler.log` | `--part=euler`: Euler's transformation at 5 complex parameter sets and 6 points with \|z\| ≤ 0.6; largest relative difference 3.26e-48 (pass: below 1e-35) | 0 |
| `mp_euler_exp.log` | `--part=euler --mut=exp`, exponent a + b − c (must fail): 30 failures | 1 |
| `mp_conn.log` | `--part=conn`: A from ₂F₁(a, b; c; t) minus the singular term, at t = 0.4, 0.5, 0.6, against Γ(c)Γ(c − a − b)/(Γ(c − a)Γ(c − b)); 15 points, largest relative difference 5.51e-48 | 0 |
| `mp_conn_sig.log` | `--part=conn --mut=sig`, Γ(a + b − c) in A (must fail): 15 failures | 1 |
| `mp_gauss.log` | `--part=gauss`: at 5 parameter sets (two with c − a − b a positive integer), the series at z = 1 by `nsum` against Gauss's sum (relative at most 2.29e-51), and the log-slope of \|S_N − value\| between N = 4000 and 8000 within 0.05 of −Re(c − a − b) | 0 |
| `mp_gauss_ab.log` | `--part=gauss --mut=ab`, Γ(a)Γ(b) in the denominator (must fail): 5 failures | 1 |
| `mp_points.log` | `--part=points`: the values that `MustFail1135ga`'s docstrings name, each making its mutated statement false | 0 |
| `mp_points_true.log` | `--part=points --mutate=true` (must fail): 19 failures | 1 |

What it shares with the Lean proof: the statements, from DLMF 15.8.1, 15.10.21 and 15.4.20, from which both were
written. It shares no code. `--part=points` takes each mutated statement and its point from the review file's
docstrings, transcribed by hand, so it shares those.

## final/: the review runs at d90f2a9c and the CI at 77ac0ecb

| file | command (from lean/) | exit |
| --- | --- | --- |
| `run_final.sh`, `run_final.log` | the runs below, 2026-12-03 09:23–09:24 UTC | |
| `build.log` | `lake build DSS` | 0 |
| `Axioms1135ga.log` | `lake env lean review/Axioms1135ga.lean` (27 theorems; 7 s) | 0 |
| `axcheck.log` | `python3 axcheck.py review/Axioms1135ga.lean Axioms1135ga.log` (27 #print lines, each with only propext, Classical.choice and Quot.sound; no errors) | 0 |
| `Axioms1135ga_ctl.log`, `axcheck_ctl.log` | the log with sorryAx planted in the line of `gauss_sum'` (control input), and `axcheck.py` on it (names `gauss_sum'`; must fail) | 1 |
| `MustFail1135ga.log` | `lake env lean review/MustFail1135ga.lean` (27 errors, as the header requires; 8 s) | 1 |
| `perbreak_ga.log` | `python3 perbreak_zv.py ga MustFail1135ga.log` (24 breaks, each with an error; none with only name errors, only statement errors or a timeout; no error outside a break) | 0 |
| `MustFail1135ga_drop.log`, `perbreak_ga_drop.log` | the log without the error lines of `wrong_euler` (control input), and perbreak on it (names it as without an error; must fail) | 1 |
| `MustFail1135ga_stmt.log`, `perbreak_ga_stmt.log` | the log with the error of `wrong_gauss_sum_int` moved into its statement (control input), and perbreak on it (names it as with only statement errors; must fail) | 1 |
| `MustFail1135ga_run.lean` | the MustFail file as run (header error count "?") | |
| `run_ci.sh`, `run_ci.log`, `ci_head.txt` | `ci_review.py` and `check_numbers.py --selftest` at 77ac0ecb (`ci_head.txt`: the head and the untracked paths under lean/ and proof/), 2026-12-03 09:27–09:50 UTC | |
| `ci_review.log` | `LEAN_NUM_THREADS=2 nice -n 10 python3 review/ci_review.py` (105 review files pass, 219 controls caught) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (2364 of 2364 checks pass, each rejects a value shifted by one unit) | 0 |

`axcheck.py` and `perbreak_zv.py` are the copies of `I1135-mac/head/final/`.

## review/: the generator and the runs before the commit

| file | what | exit |
| --- | --- | --- |
| `mkreview1135ga.py`, `zvlib.py` | `python3 scratch1135/gauss/review/mkreview1135ga.py ga=27`, from lean/, wrote the two review files; `--dev` writes `dev_*` with `import DSS.Proposition2Gauss` | 0 |
| `dev_Axioms1135ga.lean`, `dev_ax.log`, `dev_MustFail1135ga.lean`, `dev_mf.log` | the dev review files and their runs before the commit, 2026-12-03 09:19 UTC (errors 0 and 27) | not recorded |
