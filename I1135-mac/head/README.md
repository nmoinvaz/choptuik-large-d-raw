# I1135-mac/head: the head enclosures in Lean (#1135): scoping, proof review, independent check and timing

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, LEAN_NUM_THREADS=2, nice 10; Python 3.14.7 from venv-314 with
python-flint 0.9.0 (FLINT 3.6.0).

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135

Code: the scripts here import `solver/proof/route3_cancel.py` and `route3_head.py` of choptuik-large-d at aa33a17c
(branch wip/i1135-lean-paper; both files last changed at 47f485c2), and `plot_scope.py` draws with that commit's
`hp/data_graphs.py`. `run_scope.sh` ran 2026-12-03 02:01–02:02 UTC (`run_scope.log`).

What it decides: how large a part of `HeadEnclOK` (FORMAL.md row 21, `lean/DSS/Route3Head.lean`) Lean can evaluate in
its kernel, and where lemma B7's closed form G takes over.

| file | command (from this folder) | exit |
| --- | --- | --- |
| `prec_probe2.log` | `python3 prec_probe2.py`: relative radius of H_ν(ν) (μ = ν) at 256 and 512 bits with ω exact, and at 512 bits with ω a ball of radius 10⁻²⁰, 10⁻⁴⁰, 10⁻⁶⁰ (nan: the ball contains 0) | 0 |
| `g_split.log` | `python3 g_split.py`: e^{−0.736ν} G_μ(ν) for odd ν = 7..41 and μ = ν − 2, ν, ν + 2 (m, 0, p) against Λ^head = 0.011013, 0.058818, 3.3073; `ok` where it is at most Λ | 0 |
| `microF.log` | `./microF.sh`: kernel user seconds of `decide +kernel` over n = 10, 1010, 5010 fixed-point operations (`MicroF_<op>_<n>.lean`; int: the loop alone, mul: a real ball product, cmul: a complex ball product, 256 fractional bits as in `PilotF.lean`) | 0 |
| `plan_cost.log` | `python3 plan_cost.py`: the recursion's complex multiply-adds for plan A (all odd ν ≤ 99) and plan B (ν up to where G takes over), and their kernel time at microF's cost per op | 0 |
| `head_scope.svg` | `python3 plot_scope.py aa33a17c head_scope.svg`: the two logs above as a graph | 0 |

`PilotF.lean` is the fixed-point ball design the micro files time. The pilots of a floating ball design, which was not
chosen, are not kept: their per-op cost was never logged.

## The proof (FORMAL.md row 21)

Code: `lean/DSS/Route3Ball.lean`, `Route3HeadKernel.lean`, `Route3HeadB7.lean`, `Route3HeadBound.lean` and
`Route3HeadChecks.lean`, the review files `lean/review/Axioms1135zv.lean` and `MustFail1135zv.lean` to `zz.lean`,
proof/FORMAL.md and lean/README.md at d20e4c89 of choptuik-large-d, branch wip/i1135-head on main 34fc08e3. The dump
and the arb check ran at 28c0d7a6 (the same branch before its rebase on 34fc08e3); between 28c0d7a6 and d20e4c89 the
only change under lean/DSS is a rewrap of two lines of `Route3HeadChecks.lean` (0d04fecb), and
`solver/proof/route3_cancel.py` is unchanged (last changed at f33b71d0). The timing ran at 4e846d9b, which differs
from d20e4c89 by the same rewrap and the FORMAL.md and README rows.

What it proves: lemma B7's bound H_μ(ν) ≤ Λ^head e^{0.736ν} for every odd ν ≥ 3 and μ = ν − 2, ν, ν + 2, with H the
sum of |ΔR_j| over j < max(2ν, 10) of `Route3Split.lean`'s model M3(μ, 1), without the hypothesis `HeadEnclOK`. The
kernel evaluates fixed-point complex balls (2⁻²⁵⁶ units) for ν up to 19, 17 and 29 (`chk_<family>_<ν>`, `decide
+kernel`), and B7's closed form, telescoped, covers ν from 21, 19 and 31 on. The whole Darboux sum's bound `whole_*`
takes the tail as a hypothesis (T_ν ≤ C_μ ν/(max(2ν, 10) − 1)). The model is at p = 1: the linearity
ΔR(M3(μ, p)) = p ΔR(M3(μ, 1)) is not proved in Lean.

### final/: the review runs at d20e4c89

| file | command (from lean/) | exit |
| --- | --- | --- |
| `run_final.sh`, `run_final.log` | the runs below, 2026-12-03 06:35–06:40 UTC | |
| `build.log` | `lake build DSS` | 0 |
| `Axioms1135zv.log` | `lake env lean review/Axioms1135zv.lean` (157 declarations; 32 s) | 0 |
| `axcheck.log` | `python3 axcheck.py review/Axioms1135zv.lean Axioms1135zv.log` (157 #print lines: 156 with only propext, Classical.choice and Quot.sound, 1 with none; no errors) | 0 |
| `Axioms1135zv_ctl.log`, `axcheck_ctl.log` | `Axioms1135zv.log` with sorryAx planted in the line of `head_plus_le` (control input), and `axcheck.py` on it (names `head_plus_le`; must fail) | 1 |
| `MustFail1135zv.log` … `zz.log` | `lake env lean review/MustFail1135<s>.lean` (41, 42, 23, 31, 28 errors, as the headers require; 42–54 s each) | 1 each |
| `perbreak_<s>.log` | `python3 perbreak_zv.py <s> MustFail1135<s>.log` (31, 26, 16, 25, 22 breaks, each with an error; none with only name errors, only statement errors or a timeout; no error outside a break) | 0 each |
| `MustFail1135<s>_drop.log`, `perbreak_<s>_drop.log` | each log without the error lines of one break (`wrong_P_pos`, `LMem.wrong_mono`, `wrong_adm_iff`, `wrong_dR_eq`, `wrong_two_le_L`; control inputs), and perbreak on them (each names its break as without an error; must fail) | 1 each |
| `MustFail1135zy_stmt.log`, `perbreak_zy_stmt.log` | zy's log with the errors of `wrong_sum_adm_eq` moved into its statement (control input), and perbreak on it (names it as with only statement errors; must fail) | 1 |
| `run_ci.sh`, `run_ci.out`, `ci_head.txt` | `ci_review.py` and `check_numbers.py --selftest` at d20e4c89 (`ci_head.txt`: the head and the untracked paths under lean/ and proof/), 2026-12-03 06:40–07:58 UTC | |
| `ci_review.log` | `LEAN_NUM_THREADS=2 nice -n 10 python3 review/ci_review.py` (100 review files pass, 208 controls caught) | 0 |
| `cn.log` | `python3 check_numbers.py --selftest` (2327 of 2327 checks pass, each rejects a value shifted by one unit) | 0 |

`axcheck.py` is the copy of `I1135-mac/orders/`. `perbreak_zv.py` is `I1135-mac/b2ker/`'s `perbreak.py` with breaks
keyed by their namespace path, and with the statement rule: a break whose errors all lie before its `:=` (or first
`|`) fails, since there the mutated statement did not elaborate.

### review/: the generators and the development runs

| file | command (from lean/) | exit |
| --- | --- | --- |
| `mkreview1135zv.py`, `zvlib.py` | `python3 scratch1135/head/review/mkreview1135zv.py zv=41 zw=42 zx=23 zy=31 zz=28` wrote the review files; `--dev` writes the same files with `import DSS.Route3HeadChecks` | 0 |
| `build_0b762127.log` | `lake build DSS` with the four head modules imported by DSS.lean, uncommitted on 0b762127, 2026-12-03 06:13–06:20 UTC (Route3HeadKernel 74 s, Route3HeadB7 76 s, Route3HeadBound 38 s, Route3HeadChecks 259 s; real 432 s) | 0 |
| `build_0d04fecb.log` | `lake build DSS` at 0d04fecb, after the rewrap, 2026-12-03 06:29–06:35 UTC (Route3HeadChecks 375 s; real 390 s); the log's exit line is empty, since the script lost `$?`, and lake reports "Build completed successfully" | not logged |
| `run_dev.sh`, `run_dev.log`, `dev_*.log` | the review files with the dev import at 3f263d7c, 2026-12-03 06:21–06:22 UTC, two at a time (errors 0, 41, 42, 23, 31, 28) | 0, 1 ×5 |

### check/: the independent check

| file | command (from lean/scratch1135/head/ of the worktree, where these files were made) | exit |
| --- | --- | --- |
| `dump/Dump.lean`, `dump/run_dump.sh`, `dump/run_dump.log` | `lake env lean scratch1135/head/dump/Dump.lean` at 28c0d7a6, 2026-12-03 05:52–06:10 UTC (real 1035 s, user 917 s): writes the kernel's balls of ΔR_j/K_ν (`headTerms`, which `headTerms_eq` shows is the list of `headTerm`) | 0 |
| `dump/lean_balls.txt` | the balls, one line `nu sh j re.m re.r im.m im.r ok` per term: odd ν 3–21 (μ = ν − 2), 3–19 (μ = ν), 3–31 (μ = ν + 2), every j < max(2ν, 10); 960 terms | |
| `dump/lean_balls_f2flip.txt` | the same with F2's sign flipped in the evaluator (`headTermsF`; control input) | |
| `run_arb.sh`, `run_arb.log` | the three runs below, 2026-12-03 06:10 UTC | |
| `check_head_arb.log` | `python3 check_head_arb.py --lean=dump/lean_balls.txt`: 960 terms, every arb ball (384 bits) meets its Lean ball, compared as dyadic rationals; largest Lean radius/\|term\| 3.34e-07, arb 8.73e-99 | 0 |
| `check_head_arb_f2flip.log` | `--lean=dump/lean_balls_f2flip.txt` (must fail): 960 failures | 1 |
| `check_head_arb_demix.log` | `--mut=demix`, E scaled by 3/2 on the arb side (must fail): 872 failures | 1 |
| `arb_only_empty.txt`, `arb_only.log` | `--lean=arb_only_empty.txt`, an empty dump (must fail on coverage): "960 missing" | 1 |
| `mutpoints.py`, `mutpoints.log` | `python3 scratch1135/head/review/mutpoints.py`, from lean/: each data-dependent mutated statement of zy and zz evaluated at the point its docstring names, in arb; every one false there | 0 |
| `mutpoints_true.log` | `--mutate=true` (each asked to be true; must fail): 19 failures | 1 |

What the check shares with the Lean proof: the model's definition (the order-3 recursion of notes/P6_route3.md
§11, with ω and the labels) and the range of (ν, μ, j). It shares no code: `route3_cancel.dr_builder` was written for
#982 in python-flint arb, and the comparison reads the Lean balls as exact dyadic rationals. `mutpoints.py` takes each
mutated statement and its point from the review files' docstrings, transcribed by hand, so it shares those.

### timing/: kernel CPU time of each check

| file | command (from lean/) | exit |
| --- | --- | --- |
| `mktiming.py`, `cases.txt`, `base.lean`, `t_*.lean` | `python3 scratch1135/head/timing/mktiming.py`: one file per `chk_<family>_<ν>` with its statement copied from the module, and an import-only baseline | 0 |
| `run_timing.sh`, `timing.log` | each file in its own Lean process with one thread under `/usr/bin/time -p`, at 4e846d9b, 2026-12-03 06:27–07:02 UTC; the baseline before, between the families and after | 0 each (35 runs) |
| `plot_timing.py`, `plot_timing.log`, `head_timing.svg` | `python3 plot_timing.py 4e846d9b timing.log head_timing.svg` (with hp/data_graphs.py of the worktree): user CPU of the 31 checks 413.4 s in all, largest 31.1 s (μ = ν + 2, ν = 29); user + sys 838.3 s in all, largest 45.4 s; the import alone 4.45–5.40 s user | 0 |

The machine was shared (load average 6 to 29, nice 10). The graph draws user time: sys time, mostly the import's
page faults, moved with the load (9.2 to 12.2 s for the import alone, 6.2 to 23.4 s for the checks), and is in
`plot_timing.log`.
