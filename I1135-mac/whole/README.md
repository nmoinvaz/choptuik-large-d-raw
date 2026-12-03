# I1135-mac/whole: row 21's last two links in Lean (#1135): the linearity in p and the whole sum, review and arb check

Machine: Nathan's Mac (Apple M5, macOS 27.0.1), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from
venv-314 with python-flint 0.9.0 (FLINT 3.6.0).

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

What it proves: the two links that the whole Darboux sum of FORMAL.md row 21 took as given.
`lean/DSS/Route3Linear.lean` proves ΔR_j(M3(μ, p)) = p ΔR_j(M3(μ, 1)) for every complex p (`dR_M3`).
`lean/DSS/Route3Whole.lean` carries §10's tail to every complex p and joins it to the head (`join`). It then bounds the
whole sum Σ_{j≥0} ‖ΔR_j/K_ν‖ by 1.0534, 2.1427 and 1.7464×10⁵ times |p| e^{0.736ν} for every odd ν ≥ 3, with no
hypothesis (`whole_minus`, `whole_zero`, `whole_plus`).

Code: those two files, the review files `lean/review/Axioms1135wa.lean`, `MustFail1135wa.lean` and
`MustFail1135wb.lean`, proof/FORMAL.md and lean/README.md at 6a99f79a of choptuik-large-d (branch wip/i1135-whole on
main e4feca89). The review runs ran at edad3558, which differs from 6a99f79a only in FORMAL.md and lean/README.md.
The arb check ran at 69dfb456 (branch wip/i1135-head, before the rebase on e4feca89). There the two Lean files are
the same as at edad3558, and the review files differ only in the error counts of their headers.
`solver/proof/route3_cancel.py` is the same at all three (last changed at f33b71d0).

## The arb check (independent; numerical evidence)

`check_whole_arb.py` ran from lean/scratch1135/whole/ of the worktree, where it imports `solver/proof/route3_cancel.py`
(the order-3 recursion in python-flint arb, written for #982). `run_arb.sh` ran it 2026-12-03 08:29–09:00 UTC
(`run_arb.log`).

| file | command | exit |
| --- | --- | --- |
| `lin.log` | `--part=lin`: ΔR_j(p) − p ΔR_j(1) contains 0 at 18000 terms (p = 0.3 − 1.7i, 2, −5 + 0.25i; odd ν 3..21; μ = ν − 2, ν, ν + 2; j < 200), radius at most 4.486e-64 of \|ΔR_j(1)\| | 0 |
| `lin_deg0.log` | `--part=lin --mut=deg0`, every degree kept (must fail): 2400 failures, all 600 terms at ν = 3 for each μ and at ν = 5, μ = 3 | 1 |
| `sum.log` | `--part=sum --J=1600 --prec=1536`, p = 0.3 − 1.7i: Σ_{j<1600} \|ΔR_j\| below the whole bounds (largest ratio 3.7561e-02, ν = 3, μ = 3) and every term from max(2ν, 10) on below C_μ\|p\|ν/j² (largest ratio 2.6819e-02, ν = 3, μ = 5) | 0 |
| `sum_nop.log` | `--part=sum --J=1600 --prec=1536 --p=1000 --nop`, the bounds without \|p\| (must fail): 31095 failures | 1 |
| `points.log` | `--part=points`: the values the docstrings of `MustFail1135wb` name, each making its mutated statement false | 0 |
| `points_true.log` | `--part=points --mutate=true` (must fail): 14 failures | 1 |

What it shares with the Lean proof: the model's definition (notes/P6_route3.md §11, with ω and the labels) and the
constants Λ and C_μ, from which both were written. It shares no code. `--part=points` takes each mutated statement and
its point from the review files' docstrings, transcribed by hand, so it shares those.

## final/: the review runs at edad3558 and the CI at 6a99f79a

| file | command (from lean/) | exit |
| --- | --- | --- |
| `run_final.sh`, `run_final.log` | the runs below, 2026-12-03 08:38–08:39 UTC | |
| `build.log` | `lake build DSS` | 0 |
| `Axioms1135wa.log` | `lake env lean review/Axioms1135wa.lean` (36 theorems; 33 s) | 0 |
| `axcheck.log` | `python3 axcheck.py review/Axioms1135wa.lean Axioms1135wa.log` (36 #print lines, each with only propext, Classical.choice and Quot.sound; no errors) | 0 |
| `Axioms1135wa_ctl.log`, `axcheck_ctl.log` | the log with sorryAx planted in the line of `whole_plus` (control input), and `axcheck.py` on it (names `whole_plus`; must fail) | 1 |
| `MustFail1135wa.log`, `MustFail1135wb.log` | `lake env lean review/MustFail1135<s>.lean` (19 and 17 errors, as the headers require; 9 s and 8 s) | 1 each |
| `perbreak_wa.log`, `perbreak_wb.log` | `python3 perbreak_zv.py <s> MustFail1135<s>.log` (16 and 17 breaks, each with an error; none with only name errors, only statement errors or a timeout; no error outside a break) | 0 each |
| `MustFail1135<s>_drop.log`, `perbreak_<s>_drop.log` | each log without the error lines of one break (`wrong_dR_M3`, `wrong_whole_minus`; control inputs), and perbreak on them (each names its break as without an error; must fail) | 1 each |
| `MustFail1135wb_stmt.log`, `perbreak_wb_stmt.log` | wb's log with the errors of `wrong_tail_of` moved into its statement (control input), and perbreak on it (names it as with only statement errors; must fail) | 1 |
| `run_ci.sh`, `run_ci.log`, `ci_head.txt` | `ci_review.py` and `check_numbers.py --selftest` at 6a99f79a (`ci_head.txt`: the head and the untracked paths under lean/ and proof/), 2026-12-03 09:01–09:20 UTC | |
| `ci_review.log` | `LEAN_NUM_THREADS=2 nice -n 10 python3 review/ci_review.py` (103 review files pass, 215 controls caught) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (2364 of 2364 checks pass, each rejects a value shifted by one unit) | 0 |

`axcheck.py` and `perbreak_zv.py` are the copies of `I1135-mac/head/final/`.

## review/ and build/: the generator and the runs before the commits

| file | what | exit |
| --- | --- | --- |
| `review/mkreview1135wa.py`, `review/zvlib.py` | `python3 scratch1135/whole/review/mkreview1135wa.py wa=19 wb=17`, from lean/, wrote the three review files; `--dev` writes them with `import DSS.Route3Whole` | 0 |
| `review/Axioms1135wa.log`, `review/MustFail1135wa.log`, `review/MustFail1135wb.log` | the dev review files, before their commit, 2026-12-03 08:26–08:27 UTC (errors 0, 19, 17) | 0, 1, 1 |
| `build/lin_build.log`, `build/whole_build.log`, `build/build_dss.log` | `lake build DSS.Route3Linear`, `DSS.Route3Whole` and `DSS` before the commits, 2026-12-03 08:11–08:26 UTC (33 s and 31 s for the two modules) | 0 each |
