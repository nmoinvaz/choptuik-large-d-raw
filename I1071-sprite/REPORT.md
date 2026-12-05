# #1071 merge pass, refreshed: which work branches hold results main lacks

Written 2026-12-05 00:13 UTC on the sprite (t5's coordinator task). Read-only: no merges, no commits, no pushes, no posts.
The analysis is a snapshot: `git fetch` at 2026-12-04 23:25 UTC, `origin/main` = `5f6039a5` (the worktree `~/w1071` is detached there). At 00:06 UTC
`origin/main` had moved to `977c17dd` (15 commits, the float64 audit) and one branch had appeared; section 7 lists what that changes. The worktree's
local `main` is an older commit (`34fc08e3`). To reproduce the snapshot exactly, read `origin/main` below as `5f6039a5`.

All files are in `~/out1071`: `branches.csv` (one row per branch), this report, `control/control_output.txt` (the planted control),
`scripts/` (every script), `work/` (the data the tables come from), `api/` (the unauthenticated API responses).

## 1. Result

161 remote branches have a commit whose patch is not in main (`git cherry origin/main <branch>` prints a `+`).
504 branches exist besides main; 128 of them have no commit outside main and 215 more have commits whose patches are all in main
(`work/cherry.tsv`, from the loop in section 8).

| class | branches | `+` commits on them | meaning |
|---|---:|---:|---|
| MISSING | 62 | 1597 | main lacks results or tools the branch holds |
| PART | 11 | 88 | some of the work is in main, a named piece is not |
| STALE | 8 | 33 | later main code replaced it (main commit named) |
| SCRATCH | 6 | 12 | diagnostic or CI control, no result |
| IN | 74 | 327 | content is in main, maybe edited |
| total | 161 | 2057 | |

Each class cites the git command that decided it, in `branches.csv` (`decided_by_command`) and in the tables of sections 2 and 3.
The stack structure matters for reading the MISSING count: 11 branches are the ELL (l = 1) stack, 6 the argument-count stack, 5 the
quad-double family, so the 62 MISSING branches carry far fewer independent results than 62. Two branches moved from MISSING or PART to IN after the snapshot (section 7, first item); the table counts them as IN.

Of the 73 MISSING and PART branches, `git merge-tree --write-tree origin/main <branch>` is clean for 50 and
conflicts for 23 (counts of conflicted files are in the paragraphs).
A clean tree merge says nothing about whether hp's Rust still builds: the engine moved to multishoot, see 2.3.


### Acceptance table for #1071 (the branches the issue names, one row each; a draft for the issue)

The issue's body names these branches or patterns (`wip/xf-*`, `wip/i7xx`/`i8xx`, `wip/series-*`, `wip/i5xx`/`i6xx-subagent`). The last column uses the issue's words: already in main (commit), superseded (by what), left (why); nothing is merged by me. Branches the issue names whose patches are all in main already (no `+`) do not appear.

| branch | class | #1071's vocabulary |
|---|---|---|
| `feat/i523-hp-on-multishoot` | IN | already in main (ba0ec91b) |
| `wip/anm-reseed-step` | IN | already in main with edits (0 of 3 files identical) |
| `wip/argcount-m3-bounds` | MISSING | left: The argument-count stack (#995, #1021, #1076, #1080, #1084; open and closed): solver/inner_stokes/argcount.py (adaptive winding count of the selection multiplier's zeros) |
| `wip/dup-eval` | IN | already in main (e0af19c6, ff530c32) |
| `wip/ell1-highD` | MISSING | left: The l = 1 (ELL) stack, #1025 and children (#1085, #1101, #1102, #1103, #1105, #1111, #1115, #1116): 11 branches share 62 to 117 of their '+' commits, i1116-coll (+140) an |
| `wip/exact-recip-1043-4204c9f9` | IN | already in main (09200a30, 14b2e4c4, 394c9f2d) |
| `wip/excited-zeros` | MISSING | left: The argument-count stack (#995, #1021, #1076, #1080, #1084; open and closed): solver/inner_stokes/argcount.py (adaptive winding count of the selection multiplier's zeros) |
| `wip/excited-zeros-m3` | MISSING | left: The argument-count stack (#995, #1021, #1076, #1080, #1084; open and closed): solver/inner_stokes/argcount.py (adaptive winding count of the selection multiplier's zeros) |
| `wip/i501-subagent-runs` | IN | already in main with edits (0 of 1 files identical) |
| `wip/i502-subagent` | IN | already in main with edits (0 of 1 files identical) |
| `wip/i504-subagent` | IN | already in main with edits (1 of 3 files identical; `hp/eq_test.py` first added to main by fa311676) |
| `wip/i523-subagent` | IN | already in main (ba0ec91b) |
| `wip/i538-subagent` | IN | already in main (files identical; `hp/pole_bc.py` first added to main by 80607a2e) |
| `wip/i634-subagent` | IN | already in main (4f0f3df7) |
| `wip/i639-subagent` | IN | already in main with edits (4 of 6 files identical; `matter/sigma_ms/data/checks.csv` first added to main by e5f3f9d1) |
| `wip/i668` | MISSING | left: notes/PADE_FAR_END.md section 19 (#668): the error-weighted far-end estimator, recalibrated on #547's plants; the 35 plants with the frozen estimator fail C1 and C3 on ar |
| `wip/i713-subagent` | MISSING | left: octo_corrector.py planted and wall take --reseed_o K and --reseed_start pred. |
| `wip/i744` | MISSING | left: hp --ks_w and --ks_w_from: a weight on the horizon series' order-ks term and on its tail (#744, #800); model.rs, python.rs, qd_residual.rs, anm_run.py, jvp_tests.rs. main |
| `wip/i749` | IN | already in main (files identical; `hp/modecount_circle.py` first added to main by 2ef50229) |
| `wip/i791` | IN | already in main with edits (0 of 1 files identical) |
| `wip/i800` | MISSING | left: hp --ks_w and --ks_w_from: a weight on the horizon series' order-ks term and on its tail (#744, #800); model.rs, python.rs, qd_residual.rs, anm_run.py, jvp_tests.rs. main |
| `wip/i801` | IN | already in main (0999e910) |
| `wip/i816` | IN | already in main with edits (0 of 2 files identical) |
| `wip/inexact-newton` | IN | already in main with edits (0 of 2 files identical) |
| `wip/ks-chain-keep-plan` | IN | already in main with edits (0 of 1 files identical) |
| `wip/lowd-sonic` | MISSING | left: notes/LOW_D_SONIC.md and solver/lowd_sonic/ (#997): the sonic closing is a wall of hp's marching curves, not of the family; on warped curves the same equations converge t |
| `wip/m752-854` | MISSING | left: newton_od keep_projected: the projected point as ElimO's iterate (#854); main's CRAWL.md says 'wip/m752-854 394e45b0, not merged'. |
| `wip/od-broyden` | IN | already in main (86518146, 927db7a5, cf859b8b) |
| `wip/plan-auto` | IN | already in main (64edf95e, e75d3342) |
| `wip/sa-922` | IN | already in main (files identical; `matter/sigma_ms/review_922/rv_band_mut.py` first added to main by d1e769f3) |
| `wip/sa-926` | IN | already in main with edits (0 of 2 files identical) |
| `wip/sa-927` | IN | already in main with edits (2 of 3 files identical; `hp/anm_lowd_pilot.py` first added to main by 355febcd) |
| `wip/series-par-at` | IN | already in main (40fc81d3, 414a1a2b, 7e93df74) |
| `wip/series-split` | IN | already in main (e24047d1) |
| `wip/xf-757` | IN | already in main (files identical; `proof_status_lint.py` first added to main by 42dcd028) |
| `wip/xf-884` | MISSING | left: hp/truth_restep.py: a re-stepped state holds its source's values (#884, --held_src) and blends two states of one system (#900); octo_corrector.py edits. |
| `wip/xf-900` | MISSING | left: hp/truth_restep.py: a re-stepped state holds its source's values (#884, --held_src) and blends two states of one system (#900); octo_corrector.py edits. |
| `wip/xf-902` | MISSING | left: hp/near_null.py: --ks at the stored z, the grip on Delta, rows by block, the check's verdict in the JSON, --jv=od (#902). |
| `wip/xf-kappa` | IN | already in main with edits (0 of 2 files identical) |


## 2. MISSING and PART

Stacks first (one paragraph each, members in a table), then single branches. `+n` is the number of commits whose patch is not in main; `conflicts` is the number of conflicted files in `git merge-tree --write-tree origin/main <branch>` (0 = clean). "Quoted" is `scripts/quoted.py`: new decimals of the branch's documents found in main / all such decimals.

### 2.1 The l = 1 (ELL) stack: MISSING

**What it holds.** The l = 1 growth-rate work of #1025 and its children (#1085 L1_BRANCH_OVERLAP, #1101 weak directions, #1102 ellrs, #1103 spectrum and strip, #1105 u0, #1111 stage 2 / ELL_ORTH, #1115 eigenvalues without det M / ELL_EIG, #1116 collocation / ELL_COLL). The five largest members touch 50 files; 46 are absent from main and 4 (`matter/ELL.md`, `solver/matter/dss_ell.py`, `ell_refine.py`, `data/ell0_validation.jsonl`) exist in main and are edited. Absent: `matter/ELL_EIG.md`, `ELL_COLL.md`, `ELL_ORTH.md`, `solver/matter/SPEED_ELL1.md`, `notes/L1_BRANCH_OVERLAP.md`, `ell_delta.py`, `ell_dd.py`, `ell_ddm.py`, `ell_fastm.py`, `ell_eigs.py`, `ell_leap.py`, `ell_lam.py`, `d18_secant.py`, `ell_eig.py`, `ell_coll.py`, `ell_orth.py`, `i1101_weakdir.py`, `i1103_*.py`, `i1105_u0.py`, `data/ell_lam_highD.json`, and the Rust crate `solver/matter/ellrs` (11 files). The merge base is `b2a9b188` (2026-11-19, 1389 commits behind main). `matter/ELL_EIG.md` says "closed out on 2026-11-29 (numerical evidence)"; `ELL_COLL.md` has its results in section 7 and proposed text for `matter/ELL.md` in section 10. The branches' own numbers are absent from main (table column 'quoted': the few hits are constants the notes share with main). **Merging**: every member is clean in `merge-tree` (the files are new or edit four files main has).

The 11 branches hold 186 distinct unmerged commits between them.
A smallest set of members holding all of them (greedy): `wip/i1115-eig`, `wip/i1116-coll`, `wip/l1-branch-overlap`, `wip/ell1-kappa-mm`.
Issues named by the members (state): #375:closed, #994:closed, #1025:open, #1085:closed, #1101:open, #1102:open, #1103:open, #1105:open, #1111:open, #1112:open, #1115:closed, #1116:closed.

| branch | last | +commits | commits not on the largest member | issues | conflicts | quoted |
|---|---|---:|---:|---|---:|---|
| `wip/i1115-eig` | 2026-11-28 | 142 | 0 | 11 named (7 open, 4 closed) | 0 | 16/78 |
| `wip/i1116-coll` | 2026-11-28 | 140 | 23 | 11 named (7 open, 4 closed) | 0 | 11/65 |
| `wip/i1111-stage2` | 2026-11-28 | 117 | 0 | 9 named (6 open, 3 closed) | 0 | 6/30 |
| `wip/i1101-weakdir` | 2026-11-28 | 106 | 0 | 9 named (6 open, 3 closed) | 0 | 4/21 |
| `wip/ell1-kappa-mm` | 2026-11-27 | 88 | 7 | 6 named (3 open, 3 closed) | 0 | 4/21 |
| `wip/ell1-rust-b12` | 2026-11-26 | 87 | 6 | 5 named (2 open, 3 closed) | 0 | 4/21 |
| `wip/i1105-u0` | 2026-11-26 | 86 | 0 | 6 named (3 open, 3 closed) | 0 | 2/17 |
| `wip/i1103-kc-math` | 2026-11-26 | 85 | 0 | 5 named (2 open, 3 closed) | 0 | 2/17 |
| `wip/ell1-speed` | 2026-11-25 | 81 | 0 | 4 named (1 open, 3 closed) | 0 | 2/17 |
| `wip/l1-branch-overlap` | 2026-11-24 | 76 | 14 | 4 named (1 open, 3 closed) | 0 | 6/12 |
| `wip/ell1-highD` | 2026-11-25 | 64 | 0 | 4 named (1 open, 3 closed) | 0 | 1/6 |

### 2.2 The argument-count stack (#995, #1021, #1076, #1080, #1084): MISSING

**What it holds.** `solver/inner_stokes/argcount.py` (adaptive winding count of the selection multiplier's zeros; 686 added lines), `argcount_merge.py`, `argcount_samebits.py`, `inner_mp.py`, `value_mp.py`, `zero_mp.py`, `value_mp_floor_check.py`, `start_path.py`, and `notes/EXCITED_ZEROS_M3.md` (its title: b11-15's +1 undecided, no M = 5 solution at either radius). None of these exists in main (`git ls-tree -r --name-only origin/main | grep -E 'argcount|value_mp|inner_mp|zero_mp|start_path|EXCITED_ZEROS_M3'` prints nothing). `feat/inner-mp` and `wip/value-mp-floor` carry the same 39 commits; `argcount-m3-bounds` and `excited-zeros` are subsets of them. **Merging**: clean in `merge-tree` (new files).

The 6 branches hold 43 distinct unmerged commits between them.
A smallest set of members holding all of them (greedy): `feat/inner-mp`, `wip/excited-zeros-m3`, `wip/i1080-x2`.
Issues named by the members (state): #995:open, #1021:open, #1076:open, #1080:closed, #1084:closed.

| branch | last | +commits | commits not on the largest member | issues | conflicts | quoted |
|---|---|---:|---:|---|---:|---|
| `feat/inner-mp` | 2026-11-24 | 39 | 0 | 5 named (3 open, 2 closed) | 0 | 0/0 |
| `wip/i1080-x2` | 2026-11-24 | 39 | 2 | 4 named (3 open, 1 closed) | 0 | 0/0 |
| `wip/value-mp-floor` | 2026-11-24 | 39 | 0 | 5 named (3 open, 2 closed) | 0 | 0/0 |
| `wip/argcount-m3-bounds` | 2026-11-19 | 18 | 0 | 2 named (2 open, 0 closed) | 0 | 0/0 |
| `wip/excited-zeros-m3` | 2026-11-20 | 15 | 2 | 2 named (2 open, 0 closed) | 0 | 0/6 |
| `wip/excited-zeros` | 2026-11-19 | 10 | 0 | 1 named (1 open, 0 closed) | 0 | 0/0 |

### 2.3 The quad-double horizon family (2026-10-25 to 11-02): MISSING, cited by main

**What it holds.** `Solver.residual_qdh` and `QdhSolver` (the residual's horizon block in quad-double), `residual_qd`, `scan_hp.py --qdh --pin_*`, `qdh_check.py`, `qdh_diag.py`, `qdh_delta_check.py`, `qdh_corrector_test.py`, `predictor_diag.py`, `corrector_diag.py`, `full_step_check.py`, and raw logs `hp/data/large_d/t69`, `t71`, `t73` (committed before the raw-data repository took raw output, which is why `qd-mac` has 607 files, 530 of them binary). Main has none of the code (`git grep -l -E 'residual_qdh|full_step_check|predictor_diag' origin/main -- hp` finds nothing; only `stall_margin.py` mentions `QdhSolver`), but `notes/QUAD_DOUBLE.md` cites the branch's commits (`be10434`, `37468e6`, `dd0186e`, `0129a65`) as where the code lives. `claude/qd-mac-on-main` (+44) contains `claude/qd-horizon-on-main`, `wip/qd-mac` and `wip/qd-horizon`; `wip/t101-mac` adds one commit, `0129a65a` "scan_hp: a solve that raises on the predicted state is a failed step" (cited by main's QUAD_DOUBLE.md line 982). **Merging**: 4 to 8 conflicted files (hp/src and driver files that main rewrote). Two things block a plain merge: hp's engine moved to multishoot, and the commits carry `Co-Authored-By` trailers (claude/qd-horizon-on-main 23, claude/qd-mac-on-main 43, wip/t101-mac 22, wip/qd-horizon 23, wip/qd-mac 24 commits), which AGENTS.md forbids; rewording them changes the hashes main's QUAD_DOUBLE.md cites. The cheapest way to keep the citations true is to leave the branch as the archive and say so in the note.

The 5 branches hold 45 distinct unmerged commits between them.
A smallest set of members holding all of them (greedy): `claude/qd-mac-on-main`, `wip/t101-mac`.
Issues named by the members (state): #22:not-in-API-list.

| branch | last | +commits | commits not on the largest member | issues | conflicts | quoted |
|---|---|---:|---:|---|---:|---|
| `claude/qd-mac-on-main` | 2026-10-27 | 44 | 0 | 1 named (0 open, 0 closed) | 7 | 0/0 |
| `claude/qd-horizon-on-main` | 2026-10-27 | 24 | 0 | 1 named (0 open, 0 closed) | 7 | 0/0 |
| `wip/qd-mac` | 2026-10-26 | 24 | 0 | 0 named (0 open, 0 closed) | 4 | 0/0 |
| `wip/qd-horizon` | 2026-10-26 | 23 | 0 | 0 named (0 open, 0 closed) | 8 | 0/0 |
| `wip/t101-mac` | 2026-11-02 | 22 | 1 | 0 named (0 open, 0 closed) | 8 | 0/0 |

### 2.4 Results in notes (large-D quest, low D, mode counts, Pade, lean): MISSING

**`wip/i668`** (last 2026-12-03, +20, #668:closed). notes/PADE_FAR_END.md section 19 (#668): the error-weighted far-end estimator, recalibrated on #547's plants; the 35 plants with the frozen estimator fail C1 and C3 on arcjump. Also solver/inner_amp/pade_farend_w.py (absent from main). Main's PADE_FAR_END.md ends at section 18 (#747). Merge: `merge-tree` clean. Quoted in main: 0/3 number tokens; new numbers main lacks, e.g. `1.23696`, `1.23870`. Decided by: `git show origin/main:notes/PADE_FAR_END.md | grep -c '^## 19'  (0); git cat-file -e origin/main:solver/inner_amp/pade_farend_w.py  (absent)`.

**`wip/lowd-sonic`** (last 2026-11-21, +18, #997:open). notes/LOW_D_SONIC.md and solver/lowd_sonic/ (#997): the sonic closing is a wall of hp's marching curves, not of the family; on warped curves the same equations converge through it at M 128 (D 3.045 to 3.040, six D below the closing). R1: Delta 2.4464747275327916 at D 3.045, M 320, 6.66e-11 from hp's M 384; M 320 stalls at D 3.04375. Merge: `merge-tree` clean. Quoted in main: 22/48 number tokens; new numbers main lacks, e.g. `2.4464747275327916`, `2.4464747274661773`. Decided by: `git cat-file -e origin/main:notes/LOW_D_SONIC.md`.

**`wip/large-d-inner`** (last 2026-11-25, +22, no issue named). notes/LARGE_D_INNER.md and solver/inner_large_d/ (#1090): the digit loss is a forward-recurrence instability of Track B's affine horizon variable; a Moebius variable t = (1 - z)/(1 + a z), a = max(8, n/400), keeps the rounding amplification at 3.5 to 120 from D 1000 to 10^4. main's FACTORED_FORM_S.md cites mobius_mp.py on this branch. Merge: `merge-tree` clean. Quoted in main: 0/46 number tokens; main cites the branch by name (1 line(s), e.g. `notes/FACTORED_FORM_S.md:306:`git show origin/wip/large-d-inner:solver/inner_large_d/mobius_mp.py`. The checks without a state:`); new numbers main lacks, e.g. `1.7450282484478268`, `1.74872893839`. Decided by: `git cat-file -e origin/main:notes/LARGE_D_INNER.md`.

**`wip/large-d-factored`** (last 2026-11-24, +7, #1088:open). notes/LARGE_D_FACTORED.md and solver/factored/ (#1088 track B): form S removes the mass mode from both series; at D 100, M 8, double-double max|F| 1.9e-22; no fixed precision serves every D (the scalar mode's shadow carries 2^(n/2)); jumps in D did not converge. Merge: `merge-tree` clean. Quoted in main: 1/6 number tokens; new numbers main lacks, e.g. `1.7449155179348`, `1.7450282484478`. Decided by: `git cat-file -e origin/main:notes/LARGE_D_FACTORED.md`.

**`wip/lit-gaps-eeg`** (last 2026-11-24, +5, #1088:open #1089:open). notes/LIT_GAPS_EEG.md (#1089 slice 1): the EEG papers' table, NLO condition and horizon branch checked. Main cites it by branch name (LARGE_D_BASICS.md). Merge: `merge-tree` clean. Quoted in main: 12/14 number tokens; main cites the branch by name (1 line(s), e.g. `notes/LARGE_D_BASICS.md:315:(notes/LIT_GAPS_EEG.md on wip/lit-gaps-eeg) finds no step near D 157: the excess grows linearly from D 68.1 at`); new numbers main lacks, e.g. `7.41579`, `0.14455`. Decided by: `git cat-file -e origin/main:notes/LIT_GAPS_EEG.md`.

**`wip/lit-gaps-larged`** (last 2026-11-24, +3, #1088:open #1089:open). notes/LIT_GAPS_LARGED.md (#1089 slice 2): large-D gravity methods and asymptotics against the DSS problem. Merge: `merge-tree` clean. Quoted in main: 16/20 number tokens; new numbers main lacks, e.g. `1.649074313885640`, `1.649074313886`. Decided by: `git cat-file -e origin/main:notes/LIT_GAPS_LARGED.md`.

**`wip/gpu-feasibility`** (last 2026-11-05, +1, no issue named). notes/GPU_FEASIBILITY.md and hp/gpu_probe/ (Metal, CUDA probes): GPU feasibility of multidouble's arithmetic (Metal and C probes, a cargo probe crate). Merge: `merge-tree` clean. Quoted in main: 0/1 number tokens; new numbers main lacks, e.g. `1869389.1869392`. Decided by: `git cat-file -e origin/main:notes/GPU_FEASIBILITY.md`.

**`wip/mode-horizon-1083`** (last 2026-11-24, +18, #1083:closed). notes/MODE_HORIZON.md (#1083): the matched mode determinant on the horizon side, pass criteria written before the runs. i1078-dm is the same 18 commits plus one (#1078). Merge: `merge-tree` clean. Quoted in main: 3/30 number tokens; new numbers main lacks, e.g. `5.1408197887863025`, `4.397786345516482`. Decided by: `git cat-file -e origin/main:notes/MODE_HORIZON.md`.

**`wip/i1078-dm`** (last 2026-11-24, +19, #1078:closed #1083:closed). Same files and note as `wip/mode-horizon-1083` above (it holds 18 commits, this branch 19). Merge: `merge-tree` clean. Decided by: `git cat-file -e origin/main:notes/MODE_HORIZON.md`.

**`wip/i1131-connection`** (last 2026-11-30, +1, #1129:closed #1131:closed). notes/BAND1_CONNECTION.md and solver/factored_s/connection/ (band 1's amplitude against Prop. 4's light-cone coefficient, #1131). Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:notes/BAND1_CONNECTION.md`.

**`wip/i1153-lowerD`** (last 2026-12-02, +2, #1153:open). notes/LOW_D_CONTINUE.md (design for continuing the family below the closing) and edits to LOW_D_BELOW.md (#1153). Merge: `merge-tree` clean. Quoted in main: 12/23 number tokens; new numbers main lacks, e.g. `2.430367360516`, `2.426271035955`. Decided by: `git cat-file -e origin/main:notes/LOW_D_CONTINUE.md`.

**`wip/i1162`** (last 2026-12-03, +8, #1162:open). hp/i1162/: the released states' block layout across D, planted, held-out and hindcast tables (15 CSVs) for the D-range fit (#1162). Merge: `merge-tree` clean. Quoted in main: 63/3454 number tokens; new numbers main lacks, e.g. `0.7058552367160431`, `0.7062221251334241`. Decided by: `git cat-file -e origin/main:hp/i1162/layout.py`.

**`wip/i1163`** (last 2026-12-03, +11, #1162:open #1163:closed). hp/i1163/: the predicted far-point state built from #1162's fit (predict_state.py, far_eval.py, outback.py, fit.py). Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:hp/i1163/predict_state.py`.

**`wip/i1129-factored`** (last 2026-12-01, +9, #1129:closed). hp/factored_check.py, factored_solve.py, derive_band1.py, join_start.py and lean/DSS/HookDefect.lean (the hooked series' defect is affine in kappa below 2N); form_s.rs and python.rs edits track main's. Merge: 12 conflicted file(s): hp/Cargo.lock, hp/Cargo.toml, hp/form_s.py, hp/jump.py, hp/ladder_record.py, .... Quoted in main: 0/0 number tokens; main cites the branch by name (1 line(s), e.g. `proof/FORMAL.md:191:`hp/derive_band1.py`, which is on branch `wip/i1129-factored` (97e30d72), not in main. Row 38 holds at a point for`). Needs a port: hp's engine moved to multishoot (`ba0ec91b`, `1658a4f3`), so the Rust files cannot be taken as they are. Decided by: `git cat-file -e origin/main:hp/derive_band1.py`.

**`wip/i1098-sing`** (last 2026-11-27, +5, #1098:open). hp/sing_types.py, sing_core.py, sing_noise.py, sing_data.py: typed and rational fits of Delta(D) for its nearest singularity (#1098, in progress). Main's DD_PARTS.md and ERR_SCATTER.md cite this branch. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens; main cites the branch by name (3 line(s), e.g. `notes/DD_PARTS.md:68:`hp/sing_data.py:38` is on `wip/i1098-sing`, not in this branch: it reads `delta_all.csv` rows as text, and the same`). Decided by: `git cat-file -e origin/main:hp/sing_types.py`.

**`wip/i1153-pilot`** (last 2026-12-04, +18, #1153:open). hp: a tilted chart for one outward segment (Ctx::tilt, Solver.set_tilt; hp/src/tilt_tests.rs) and, on i1153-pilot, hp/i1153/ (pilot.py, p5_check.py, tilt_k2.py, delta_csv.py, secant_check.py) (#1153, open). feat/i1153-tilt is the 5-commit subset. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Needs a port: hp's engine moved to multishoot (`ba0ec91b`, `1658a4f3`), so the Rust files cannot be taken as they are. Decided by: `git cat-file -e origin/main:hp/src/tilt_tests.rs`.

**`feat/i1153-tilt`** (last 2026-12-03, +5, #1153:open). Same files and note as `wip/i1153-pilot` above (it holds 18 commits, this branch 5). Merge: `merge-tree` clean. Decided by: `git cat-file -e origin/main:hp/src/tilt_tests.rs`.

**`wip/i1125-fit`** (last 2026-11-29, +8, #1125:closed). hp/ladder_d1e6.py: Delta at D 10^6 from the ladder fit (planted, real, held-out, shift control). Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:hp/ladder_d1e6.py`.

**`wip/i1161-extrap-start`** (last 2026-12-02, +3, #1161:open). hp/extrap_tail.py, outers_saved.py, moved_flags.py, plot_start_error.py: the extrapolated far-point start (#1161). Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:hp/extrap_tail.py`.

**`wip/i1127-ell-mc`** (last 2026-11-30, +3, #1127:closed). solver/matter/ell_mc_check.py, ell_formS_check.py, ell_mc_states.py: the momentum residual of the l-multiplet in form A (sympy identity), form S by sympy, E and K responses of band vectors from a stored SVD tail (#1127, closed). Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:solver/matter/ell_mc_check.py`.

**`wip/i1156-ellcollapse`** (last 2026-12-02, +2, #358:closed #1156:closed). solver/matter/ell_vac_dd.py and ell_collapse_dd.py: ell_collapse.py's l = 0 evolution and near-vacuum guard in double-double (#1156, closed). Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:solver/matter/ell_collapse_dd.py`.

**`wip/qd-mode-1082`** (last 2026-11-24, +6, #65:not-in-API-list #1078:closed #1082:closed). hp/mode_qd_decide.py (new), edits to hp/mode_qd.py, hp/src/mode_tests.rs and python.rs: the mode matrix at a real rate in quad-double at M 32, 48 and 96, with the decisive test (#1082, closed). Merge: 6 conflicted file(s): hp/Cargo.lock, hp/Cargo.toml, hp/mode_qd.py, hp/src/mode_tests.rs, hp/src/model.rs, .... Quoted in main: 0/0 number tokens. Needs a port: hp's engine moved to multishoot (`ba0ec91b`, `1658a4f3`), so the Rust files cannot be taken as they are. Decided by: `git cat-file -e origin/main:hp/mode_qd_decide.py`.

**`feat/mode-equil`** (last 2026-11-23, +1, #1078:closed). hp/src/python.rs: mode_det equilibrates M(lam) by powers of two before its LU when HP_MODE_EQUIL=1 (D 3.044375: pivots 1e-4 to 4e32 -> ratio about 1e-20) (#1078). Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Needs a port: hp's engine moved to multishoot (`ba0ec91b`, `1658a4f3`), so the Rust files cannot be taken as they are. Decided by: `git grep -n HP_MODE_EQUIL origin/main -- hp  (no hits)`.

**`wip/i1154-xi`** (last 2026-12-02, +2, #1154:closed). hp/src/python.rs: form S's Python entry points built for M 8 as well, with a bit check before and after (#1154, closed). 33 other commits of this branch are in main (patch-equal). Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Needs a port: hp's engine moved to multishoot (`ba0ec91b`, `1658a4f3`), so the Rust files cannot be taken as they are. Decided by: `git diff origin/main origin/wip/i1154-xi --stat -- hp/src/python.rs`.

**`wip/i1135-prop3u`** (last 2026-12-03, +3, #1135:open). lean/wip/Proposition3Bdd.lean (Proposition 3 with bounded tails that vary with n; paused) and wip/i1135-breakfix's edits to main's lean/review/MustFail1135{o,d,zc}.lean and proof/FORMAL.md. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:lean/wip/Proposition3Bdd.lean`.

**`wip/i1135-breakfix`** (last 2026-12-03, +2, #1135:open). Edits to main's lean/review/MustFail1135o.lean, MustFail1135d.lean and MustFail1135zc.lean (29 lines added, 18 removed: the four breaks fail in their proofs, not on a timeout or name) and proof/FORMAL.md's coverage rule that ci_review checks. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git diff --stat origin/main origin/wip/i1135-breakfix -- lean/review proof/FORMAL.md lean/README.md | tail -1`.

### 2.5 Tools and options from single tasks: MISSING

**`wip/i744`** (last 2026-11-14, +1, #744:closed). hp --ks_w and --ks_w_from: a weight on the horizon series' order-ks term and on its tail (#744, #800); model.rs, python.rs, qd_residual.rs, anm_run.py, jvp_tests.rs. main's FACTORED_HORIZON.md quotes runs made with it ('branch wip/i744') but main has no ks_w. Merge: 6 conflicted file(s): hp/anm_run.py, hp/python/hpkernel/driver.py, hp/reseed.py, hp/src/model.rs, hp/src/python.rs, .... Quoted in main: 0/0 number tokens; main cites the branch by name (2 line(s), e.g. `notes/FACTORED_HORIZON.md:332:The order-132 term weighted by w (`--ks 132 --ks_w W`, branch `wip/i744`, each rung from the last's base) converges in`). Needs a port: hp's engine moved to multishoot (`ba0ec91b`, `1658a4f3`), so the Rust files cannot be taken as they are. Decided by: `git grep -c ks_w origin/main -- hp  (0)`.

**`wip/i800`** (last 2026-11-14, +2, #744:closed #800:closed). Same files and note as `wip/i744` above (it holds 1 commits, this branch 2). Merge: 6 conflicted file(s): hp/anm_run.py, hp/python/hpkernel/driver.py, hp/reseed.py, hp/src/model.rs, hp/src/python.rs, .... Decided by: `git grep -c ks_w origin/main -- hp  (0)`.

**`wip/xf-884`** (last 2026-11-15, +1, #884:closed). hp/truth_restep.py: a re-stepped state holds its source's values (#884, --held_src) and blends two states of one system (#900); octo_corrector.py edits. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git grep -c held_src origin/main -- hp  (0)`.

**`wip/xf-900`** (last 2026-11-15, +2, #884:closed #900:closed). Same files and note as `wip/xf-884` above (it holds 1 commits, this branch 2). Merge: `merge-tree` clean. Decided by: `git grep -c held_src origin/main -- hp  (0)`.

**`wip/xf-902`** (last 2026-11-15, +4, #902:closed). hp/near_null.py: --ks at the stored z, the grip on Delta, rows by block, the check's verdict in the JSON, --jv=od (#902). Merge: 1 conflicted file(s): hp/near_null.py. Quoted in main: 0/0 number tokens. Decided by: `git grep -c 'jv=od' origin/main -- hp  (0)`.

**`wip/m752-854`** (last 2026-11-15, +1, #854:closed #752:closed). newton_od keep_projected: the projected point as ElimO's iterate (#854); main's CRAWL.md says 'wip/m752-854 394e45b0, not merged'. Merge: 2 conflicted file(s): hp/anm_run.py, hp/octo_corrector.py. Quoted in main: 0/0 number tokens; main cites the branch by name (1 line(s), e.g. `notes/CRAWL.md:697:    `wip/m752-854` 394e45b0, not merged).** With `keep_projected`, newton_od under ElimO steps from the projected point.`). Decided by: `git grep -c keep_projected origin/main -- hp  (0)`.

**`wip/i259`** (last 2026-11-09, +3, #259:closed). hp/modecount_cx/src/lib.rs: series-only mode matrix with quad-double Horner sums, quad-double Cauchy products and horizon tangent solves as series_matrix modes (#259, closed). Main's lib.rs was edited since (a5ab4a65 builds it against multishoot 5.3.2); series_matrix is absent from it. Merge: 1 conflicted file(s): hp/modecount_cx/src/lib.rs. Quoted in main: 0/0 number tokens. Decided by: `git grep -c series_matrix origin/main -- hp/modecount_cx  (0)`.

**`hp/mixed-corrector`** (last 2026-11-15, +2, no issue named). octo_corrector.py PinnedO(lu='qd') and anm_run.py --od_lu qd: correct through the quad-double LU; wall takes --strong. (main's LARGE_D_WALL.md finds lower-precision Newton matrices pay nowhere.) Merge: 2 conflicted file(s): hp/anm_run.py, hp/octo_corrector.py. Quoted in main: 0/0 number tokens; main cites the branch by name (1 line(s), e.g. `notes/OCTO_DOUBLE.md:250:`hp/mixed-corrector` (not merged) solves each step through the quad-double LU, with F − c in octo-double`). Decided by: `git grep -c od_lu origin/main -- hp  (0)`.

**`fix/project-start-pred`** (last 2026-11-16, +1, no issue named). anm_run.py --project_start pred and reseed.py: a quad-double start for the corrector's projection (the double-double horizon series is rounding noise past order ~100 near D 229). Merge: 2 conflicted file(s): hp/anm_run.py, hp/reseed.py. Quoted in main: 0/0 number tokens. Decided by: `git grep -c project_start origin/main -- hp  (0)`.

**`wip/i713-subagent`** (last 2026-11-13, +1, #713:closed). octo_corrector.py planted and wall take --reseed_o K and --reseed_start pred. Merge: 1 conflicted file(s): hp/octo_corrector.py. Quoted in main: 0/0 number tokens. Decided by: `git grep -c -e '--reseed_start' origin/main -- hp/octo_corrector.py  (0)`.

**`feat/jet-run-sizes`** (last 2026-11-04, +1, no issue named). hp/src/python.rs: jet lanes only at M = 32, 48, 64, 320 and 384 (the release build's size). main's notes/LOW_D.md line 526 says this branch keeps them. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens; main cites the branch by name (1 line(s), e.g. `notes/LOW_D.md:526:more than double, so branch `feat/jet-run-sizes` keeps them at M 32, 48, 64, 320 and 384, the sizes the runs use. `ref``). Needs a port: hp's engine moved to multishoot (`ba0ec91b`, `1658a4f3`), so the Rust files cannot be taken as they are. Decided by: `git grep -n 'feat/jet-run-sizes' origin/main -- notes`.

**`wip/f64-residual`** (last 2026-10-24, +1, no issue named). hp/leak_test.py and f64_delta.py, log hp/data/precision_leak/leak_D20-60.log: the double-double solver with one input kept in double (tau-derivative matrix, phase weights, n, frozen-harmonic projectors) re-solved at D 20, 40, 50, 60: Delta moves by at most 1.1e-15 (the derivative matrix); the others by 1e-19 or less. Not quoted in main. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Needs a port: hp's engine moved to multishoot (`ba0ec91b`, `1658a4f3`), so the Rust files cannot be taken as they are. Decided by: `git grep -n -i -E 'leak_test|precision_leak' origin/main -- notes README.md  (no hits)`.

**`wip/ac38-subagent`** (last 2026-11-11, +4, no issue named). solver/eeg_profile/finiteD_series.py, plot_finiteD_series.py and an svg: per-harmonic ratios as series in eps, post hoc diagnostics of the limit. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:solver/eeg_profile/finiteD_series.py`.

**`wip/ac53-subagent`** (last 2026-11-11, +2, no issue named). solver/inner_pert/nnlo_vs_solution.py and nnlo_closed_form.py edits: the order past the NNLO in the solution comparisons; N3LO term sizes at every D. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git diff origin/main origin/wip/ac53-subagent --stat -- solver/inner_pert | tail -1`.

### 2.6 PART

**`wip/bench-local`** (last 2026-10-23, +1, no issue named). bench_local.jsonl, .log and _report.txt are identical to main's; only bench_local_runner.log (59 shingles) is missing. Missing files: `hp/data/bench_variants/bench_local_runner.log`. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git diff --stat origin/main origin/wip/bench-local -- hp/data/bench_variants`.

**`wip/i1098-nk-floor`** (last 2026-12-04, +4, #1098:open). Same file set as wip/i1117-nk: relaxed products and form_s.py are in main; hp/form_s_nk.py (and on i1098-nk-floor its floor rule and form_s_nk_floor_test.py) is not. Missing files: `hp/form_s_nk.py`, `hp/form_s_nk_test.py`, `hp/form_s_nk_floor_test.py`. Merge: 10 conflicted file(s): hp/Cargo.lock, hp/Cargo.toml, hp/form_s.py, hp/jump.py, hp/ladder_record.py, .... Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:hp/form_s_nk.py`; main: da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products.

**`wip/i1117-jvp-s`** (last 2026-11-28, +2, #1117:closed). The relaxed Cauchy products (b8a5e520) are in main as da4fb6c3. Missing: jvp_s, form S's exact Jacobian-vector product, and hp/jvp_s_check.py (#1117). Missing files: `hp/jvp_s_check.py`. Merge: 10 conflicted file(s): hp/Cargo.lock, hp/Cargo.toml, hp/form_s.py, hp/jump.py, hp/ladder_record.py, .... Quoted in main: 0/0 number tokens. Decided by: `git grep -n 'jvp_s' origin/main -- hp  (no hits)`; main: da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products.

**`wip/i1117-nk`** (last 2026-11-29, +44, #1117:closed). dmat_perturb.py, taylor_mp_check.py and form_s.py edits are in main. Missing: hp/form_s_nk.py (form S releases by Newton-Krylov with a reused Jacobian) and notes/FORM_S_NK.md (criterion 5 passes at D 8000; the recommendation stands), plus later horizon_mp_check.py edits (#1117). Missing files: `hp/form_s_nk.py`, `hp/form_s_nk_test.py`, `notes/FORM_S_NK.md`. Merge: 10 conflicted file(s): hp/form_s.py, hp/horizon_mp_check.py, hp/jump.py, hp/ks_gate.py, hp/ladder_record.py, .... Quoted in main: 0/3 number tokens; new numbers main lacks, e.g. `5.158625948826003`, `5.158625948825994`. Decided by: `git cat-file -e origin/main:hp/form_s_nk.py`; main: da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products.

**`wip/i1117-nk-fastmul7`** (last 2026-11-28, +2, #1117:closed). Same file set as wip/i1117-nk: relaxed products and form_s.py are in main; hp/form_s_nk.py (and on i1098-nk-floor its floor rule and form_s_nk_floor_test.py) is not. Missing files: `hp/form_s_nk.py`, `hp/form_s_nk_test.py`. Merge: 10 conflicted file(s): hp/Cargo.lock, hp/Cargo.toml, hp/form_s.py, hp/jump.py, hp/ladder_record.py, .... Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:hp/form_s_nk.py`; main: da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products.

**`wip/i1119-relax`** (last 2026-11-29, +5, #209:not-in-API-list #210:not-in-API-list #1119:closed). The relaxed Cauchy products are in main (da4fb6c3). Missing: notes/RELAXED_RANGE.md (the cost cliff of the relaxed product past 8192 terms and its tiling; the float FFT's digit width against its length; timings, #1119) and the multidouble =5.2.0 pin. Missing files: `notes/RELAXED_RANGE.md`. Merge: 10 conflicted file(s): hp/Cargo.lock, hp/Cargo.toml, hp/form_s.py, hp/jump.py, hp/ladder_record.py, .... Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:notes/RELAXED_RANGE.md`; main: da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products.

**`wip/i1176-pilot`** (last 2026-12-04, +1, #1176:open). main's hp/qd_window.py has the kfreeze handling (7 mentions) but no plant option; the branch adds the --plant option (12 mentions) and more kfreeze options, a 25-line change. Missing files: `hp/qd_window.py (edited in main, branch adds more)`. Merge: `merge-tree` clean. Quoted in main: 0/0 number tokens. Decided by: `git show origin/main:hp/qd_window.py | grep -c -- plant  (0)`.

**`wip/large-d-form-s`** (last 2026-11-26, +13, no issue named). In main: dmat_perturb.py, taylor_mp_check.py, an earlier horizon_mp_check.py and ks_gate.py (a0b51a25, f937dab2) and the ladder_record.py edits. Missing: ks_gate.py's downward gate with the m_h control and --ks0 (99b913c1, 155b39cd, 9e146eff, 3b3bfc60), horizon_mp_check.py's Moebius series in mpmath (mp_mobius, 5b31dedf) and its mutate control (6a6e3faa). Missing files: `hp/ks_gate.py (edited in main, branch adds more)`, `hp/horizon_mp_check.py (edited in main, branch adds more)`. Merge: 10 conflicted file(s): hp/form_s.py, hp/horizon_mp_check.py, hp/jump.py, hp/ks_gate.py, hp/ladder_record.py, .... Quoted in main: 0/0 number tokens. Decided by: `git show origin/main:hp/ks_gate.py | grep -c -E 'm_h|ks0'  (0)`; main: f937dab2 ks_gate.py: the Moebius horizon's truncation gated in octo-double, a0b51a25 taylor_mp_check.py: use the solver's own matrices, remainders included; add horizon_mp_check.py.

**`wip/m7-radius`** (last 2026-10-22, +3, no issue named). 19 raw logs (inner_stokes/logs/hier_nb_M7_local_xi014/016_*, hier_nb_M9_pilot_*): 'M = 7 at xi1 = 0.14 and 0.16: no solve reaches |r3| < 1e-6; the M = 9 pilot's level 3 does not converge'. Related numbers are quoted in main (notes/P6_scope.md lines 36, 189, 199: level 3's floor against |r3| at xi1 = 0.14, and 'M = 9 needs a ...'); the logs are not in main. Missing files: `solver/inner_stokes/logs/hier_nb_M9_pilot_xi013_at_M7zero.log`, `solver/inner_stokes/logs/hier_nb_M9_pilot_xi015_at_M7zero.log`, `solver/inner_stokes/logs/hier_nb_M7_local_xi016_zero_first.log`, `solver/inner_stokes/logs/hier_nb_M7_local_xi014_dA_first.log`, `solver/inner_stokes/logs/hier_nb_M7_local_xi016_dw_first.log`, `solver/inner_stokes/logs/hier_nb_M7_local_xi016_zero_repeat_first.log` (+13 more). Merge: `merge-tree` clean. Quoted in main: 4/7 number tokens; new numbers main lacks, e.g. `-1.1091`, `-6.6392`. Decided by: `git grep -n -E 'M = 9 needs|Level 3 never iterates' origin/main -- notes/P6_scope.md`.

**`wip/modecount-local`** (last 2026-10-22, +5, no issue named). 11 of the 12 result rows of hp/data/modecount_results.jsonl are in main (2ef50229). Missing: the D 45.0507 M 48 kfreeze 13 row with its log, evals.jsonl and state npz (raw output; belongs in the raw-data repository). Missing files: `hp/data/modecount_D45.0507_M48_evals.jsonl`, `hp/data/modecount_D45.0507_M48.log`, `hp/data/modecount_state_D45.0507_M48_kf13.npz`. Merge: 1 conflicted file(s): hp/data/modecount_results.jsonl. Quoted in main: 0/0 number tokens. Decided by: `git cat-file -e origin/main:hp/data/modecount_D45.0507_M48_evals.jsonl`; main: 2ef50229 Merge the unstable-mode count (notes/MODE_COUNT.md, hp/modecount_*): one physical unstable mode at D = 30, 45, 61.

**`wip/tau-map`** (last 2026-11-05, +8, no issue named). In main: hp/tau_map.py (edited by c267aee4), tau_map_study.py and LOW_D_SPEEDUP.md's step-5 study. Missing: hp/tau_map_solve.py (mapped-grid solves through solve_point), tau_map_leg_check.py, the --tau_map option, and LOW_D_SPEEDUP.md's 'Step 5, the test: procedure and criteria' and 'results so far' (interim results at D 3.15 and 3.044375). Missing files: `hp/tau_map_solve.py`, `hp/tau_map_leg_check.py`, `notes/LOW_D_SPEEDUP.md (edited in main, branch adds more)`. Merge: 5 conflicted file(s): hp/lowD_dd.py, hp/lowD_highM.py, hp/tau_map.py, hp/tau_map_study.py, notes/LOW_D_SPEEDUP.md. Quoted in main: 3/3 number tokens. Decided by: `git show origin/main:notes/LOW_D_SPEEDUP.md | grep -c 'Step 5, the test'  (0)`; main: c267aee4 tau_map: interpolate states in double-double, with controls on the inputs.

## 3. The rest: IN, STALE, SCRATCH

`branch | class | last | +commits | why, and the main commit(s) | deciding command`. IN rows decided by the written rule carry the generic `git diff --stat` of the files they touch; the three tests behind them are in `branches.csv` (`auto_suggestion`) and `work/`.

| branch | class | last | + | why / main commit | command |
|---|---|---|---:|---|---|
| `docs/agents-coordinate-over-herdr` | STALE | 2026-11-13 | 1 | An AGENTS.md section on coordinating runners over herdr; main's AGENTS.md was rewritten on 2026-11-16 and has no coordination section. [4461988e AGENTS: move coordination to the runner template and the coordinator; 9b0636b9 AGENTS: drop the task section, private-task routing and machine names] | `git log origin/main --oneline -S'agent-msg' -- AGENTS.md \| head -3` |
| `perf/cauchy-cache-chunks` | STALE | 2026-11-18 | 1 | A multidouble branch patch in hp/Cargo.toml for #998's x86 checks; superseded by released multidouble pins. [e49d1a8f hp: move to multidouble 6.8.0] | `git log origin/main --oneline -S'multidouble = "=6.8.0"' -- hp/Cargo.toml` |
| `wip/i1122-inline` | STALE | 2026-11-29 | 4 | Cargo pins of multidouble test variants (release/5.1 baseline, inline-relax A and B) for #1122's timing; main pins the released multidouble 6.8.0 and AGENTS.md records #1122's result. [e49d1a8f hp: move to multidouble 6.8.0] | `git log origin/main --oneline -S'multidouble = "=6.8.0"' -- hp/Cargo.toml` |
| `wip/i349-reproduction` | STALE | 2026-11-22 | 8 | reproduce_readme.py is in main; the branch's notes/REPRODUCTION.md (the 2026-11-22 record) was rewritten as the 2026-12-02/03 record, whose table keeps the dh170 2026-11-22 row (cites this branch). [8d99ae91 REPRODUCTION.md: the record of the clean-room run of 2026-12-02/03; bf79ccbd REPRODUCTION.md: score the export row on the pinned raw tree (#1097)] | `git log origin/main --oneline -3 -- notes/REPRODUCTION.md` |
| `wip/junk-projector-od` | STALE | 2026-11-10 | 1 | An octo-double projector for the corrector's frozen directions in octo_corrector.py; main forms the frozen rows with multishoot's exact projector (the commit says it was untested). [c2be1bef hp: form the frozen rows with multishoot's exact projector] | `git log origin/main --oneline -S'exact projector' \| tail -2` |
| `wip/pade-duals-requote` | STALE | 2026-12-04 | 1 | Requotes PADE_FAR_END.md's peak-stage cells after a double-double barrier rerun; main's 0fb2d03b requotes the same cells after a full double-double rerun. The two differ: P_gap's lower end is 2.2e-7 on the branch, 6.2e-7 in main. [0fb2d03b PADE_FAR_END: quote the peak stage as one value on every machine] | `git show origin/main:notes/PADE_FAR_END.md \| grep -n -F 'P_gap \| P_hi/P_lo'` |
| `wip/quad-double` | STALE | 2026-10-22 | 16 | Quad-double arithmetic (hp/src/qd.rs, qv.rs, exact.rs, v8.rs, qd_tests.rs): main deleted these files when the arithmetic moved to the multidouble crate; notes/QUAD_DOUBLE.md and qd_check.py are in main. [93402cf8 hp: the arithmetic comes from the multidouble crate] | `git log origin/main --diff-filter=D --oneline -- hp/src/qd.rs` |
| `wip/xsolve` | STALE | 2026-11-10 | 1 | qsolve and osolve over a generic xsolve (hp/src/{xsolve,qsolve,osolve}.rs): main deleted these engine copies when hp moved to multishoot. [1658a4f3 hp: delete the copies of the engine; ba0ec91b hp: serve the kernel's entry points from multishoot's engine] | `git log origin/main --diff-filter=D --oneline -- hp/src/xsolve.rs` |
| `perf/hp-link-time` | SCRATCH | 2026-11-11 | 1 | A workflow that times hp's Windows build with link.exe against rust-lld, fat against thin LTO; no result recorded in the branch or main. | `git grep -n -i -E 'rust-lld\|link\.exe' origin/main -- notes README.md  (no hits)` |
| `wip/i1169-ctl-api` | SCRATCH | 2026-12-04 | 2 | CI control branch: one commit plants a break (form_s calls horizon_lus without its rate, or hp pins multishoot =5.3.1 with a stale lock) so that the workflow must fail. Its other commit, build.yml's modecount_cx check, is main's 1a06989a. [1a06989a build.yml: cargo check hp and hp/modecount_cx on Linux, Windows, macOS] | `git log origin/main --oneline -S'Check modecount_cx' -- .github/workflows/build.yml` |
| `wip/i1169-ctl-apitest` | SCRATCH | 2026-12-04 | 2 | CI control branch: one commit plants a break (form_s calls horizon_lus without its rate, or hp pins multishoot =5.3.1 with a stale lock) so that the workflow must fail. Its other commit, build.yml's modecount_cx check, is main's 1a06989a. [1a06989a build.yml: cargo check hp and hp/modecount_cx on Linux, Windows, macOS] | `git log origin/main --oneline -S'Check modecount_cx' -- .github/workflows/build.yml` |
| `wip/i1169-ctl-cxpin` | SCRATCH | 2026-12-04 | 2 | CI control branch: one commit plants a break (form_s calls horizon_lus without its rate, or hp pins multishoot =5.3.1 with a stale lock) so that the workflow must fail. Its other commit, build.yml's modecount_cx check, is main's 1a06989a. [1a06989a build.yml: cargo check hp and hp/modecount_cx on Linux, Windows, macOS] | `git log origin/main --oneline -S'Check modecount_cx' -- .github/workflows/build.yml` |
| `wip/i1169-ctl-pin` | SCRATCH | 2026-12-04 | 2 | CI control branch: one commit plants a break (form_s calls horizon_lus without its rate, or hp pins multishoot =5.3.1 with a stale lock) so that the workflow must fail. Its other commit, build.yml's modecount_cx check, is main's 1a06989a. [1a06989a build.yml: cargo check hp and hp/modecount_cx on Linux, Windows, macOS] | `git log origin/main --oneline -S'Check modecount_cx' -- .github/workflows/build.yml` |
| `wip/i1169-hp-testprobe` | SCRATCH | 2026-12-04 | 3 | Probe commits 'debug test build of hp on the three hosted runners (not for merge)'; the build.yml change is main's 1a06989a. [1a06989a build.yml: cargo check hp and hp/modecount_cx on Linux, Windows, macOS] | `git log origin/main --oneline -S'Check modecount_cx' -- .github/workflows/build.yml` |
| `feat/i523-hp-on-multishoot` | IN | 2026-11-12 | 1 | rebased with edits (every + commit has a same-subject commit in main): 9ecdc675->ba0ec91b [ba0ec91b hp: serve the kernel's entry points from multishoot's engine] | `git diff --stat origin/main origin/feat/i523-hp-on-multishoot -- hp/Cargo.lock hp/Cargo.toml hp/modecount_cx/Cargo.lock` |
| `hp/resample-exact` | IN | 2026-12-04 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/hp/resample-exact -- hp/highm_check.py hp/resample_check.py` |
| `wip/anm-reseed-step` | IN | 2026-11-17 | 3 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/anm-reseed-step -- hp/step_rule.py hp/anm_run.py hp/step_rule_check.py` |
| `wip/arc-lib` | IN | 2026-11-20 | 2 | content in main: code and docs 0.89 covered, 100% of new identifiers in main | `git diff --stat origin/main origin/wip/arc-lib -- notes/CRAWL.md` |
| `wip/dmat-corr` | IN | 2026-11-26 | 4 | content in main: code and docs 0.92 covered, 100% of new identifiers in main | `git diff --stat origin/main origin/wip/dmat-corr -- hp/dmat_perturb.py hp/taylor_mp_check.py hp/src/form_s.rs` |
| `wip/dup-eval` | IN | 2026-11-17 | 2 | rebased with edits (every + commit has a same-subject commit in main): 49d56f5b->e0af19c6, 2503cf38->ff530c32 [e0af19c6 anm_run: reuse the corrector's octo-double LU at the series base; ff530c32 reseed: form only the rung block's columns of the Jacobian] | `git diff --stat origin/main origin/wip/dup-eval -- hp/anm_run.py hp/src/python.rs hp/reseed.py` |
| `wip/exact-recip-1043-4204c9f9` | IN | 2026-11-20 | 5 | rebased with edits (every + commit has a same-subject commit in main): d0773df7->09200a30, 68cdecf9->14b2e4c4, 83b57737->4a6d4dac, c68a0d12->394c9f2d [09200a30 hp: an exact 1/k for the horizon series, behind Ctx::exact_recip; 14b2e4c4 hp: thread exact_recip to make_solver, the re-seeder and anm_run.py] | `git diff --stat origin/main origin/wip/exact-recip-1043-4204c9f9 -- hp/modecount_cx/src/lib.rs hp/src/model.rs hp/src/python.rs` |
| `wip/hp-adopt-md` | IN | 2026-11-26 | 3 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3, 6a14c334->2f3f44d7, 0af4d9f3->04d3509e [04d3509e hp mode_qd.py: qd_logdet's control through multidouble's public wrapper; 2f3f44d7 hp series_split: multidouble's series module in place of fastmul.rs] | `git diff --stat origin/main origin/wip/hp-adopt-md -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/hp-adopt-md6` | IN | 2026-12-02 | 3 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3, 9c10b2bf->705c2605, 6046ae8c->9b77bacf [705c2605 hp: pin multidouble =5.3.0, drop the [patch] to its series commits; 9b77bacf hp: move to multishoot 5.1.0, multisolver 0.3.1 and multidouble 6.4.0] | `git diff --stat origin/main origin/wip/hp-adopt-md6 -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/hp-adopt-periodic` | IN | 2026-12-02 | 3 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3, 9c10b2bf->705c2605, 6046ae8c->9b77bacf [705c2605 hp: pin multidouble =5.3.0, drop the [patch] to its series commits; 9b77bacf hp: move to multishoot 5.1.0, multisolver 0.3.1 and multidouble 6.4.0] | `git diff --stat origin/main origin/wip/hp-adopt-periodic -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/hp-md6` | IN | 2026-12-01 | 3 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3, 9c10b2bf->705c2605, 6046ae8c->9b77bacf [705c2605 hp: pin multidouble =5.3.0, drop the [patch] to its series commits; 9b77bacf hp: move to multishoot 5.1.0, multisolver 0.3.1 and multidouble 6.4.0] | `git diff --stat origin/main origin/wip/hp-md6 -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/hp-recip-md` | IN | 2026-11-26 | 3 | recip_parts from multidouble's recip module is in main's model.rs; dmat_perturb.py is byte-identical. [521c2022 hp model.rs: recip_parts from multidouble's recip module] | `git show origin/main:hp/src/model.rs \| grep -n 'multidouble::recip::recip_parts'` |
| `wip/i1119-cuts` | IN | 2026-11-30 | 2 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3, 9c10b2bf->705c2605 [705c2605 hp: pin multidouble =5.3.0, drop the [patch] to its series commits; da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products] | `git diff --stat origin/main origin/wip/i1119-cuts -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/i1119-mem` | IN | 2026-11-30 | 6 | content in main: code and docs 0.94 covered, 98% of new identifiers in main | `git diff --stat origin/main origin/wip/i1119-mem -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/i1124-a` | IN | 2026-11-29 | 3 | content in main: code and docs 0.86 covered, 96% of new identifiers in main | `git diff --stat origin/main origin/wip/i1124-a -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/i1124-resid` | IN | 2026-11-29 | 3 | HP_TRACE timeline is in main as trace.rs; the multidouble variant pins are superseded. [08810a64 hp: add trace.rs, a span timeline behind HP_TRACE=<file> (#1124); e49d1a8f hp: move to multidouble 6.8.0] | `git cat-file -e origin/main:hp/src/trace.rs && git log origin/main --oneline -S'HP_TRACE' \| tail -1` |
| `wip/i1124-team` | IN | 2026-11-30 | 2 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3, 9c10b2bf->705c2605 [705c2605 hp: pin multidouble =5.3.0, drop the [patch] to its series commits; da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products] | `git diff --stat origin/main origin/wip/i1124-team -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/i1135-head` | IN | 2026-12-03 | 2 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i1135-head -- lean/review/Axioms1135wa.lean lean/review/MustFail1135wa.lean lean/review/MustFail1135wb.lean` |
| `wip/i1152-below` | IN | 2026-12-02 | 2 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i1152-below -- notes/LIT_REVIEW.md notes/LOW_D.md notes/LOW_D_BELOW.md` |
| `wip/i1157-mode-octo` | IN | 2026-12-03 | 3 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3, 9c10b2bf->705c2605, 6046ae8c->9b77bacf [705c2605 hp: pin multidouble =5.3.0, drop the [patch] to its series commits; 9b77bacf hp: move to multishoot 5.1.0, multisolver 0.3.1 and multidouble 6.4.0] | `git diff --stat origin/main origin/wip/i1157-mode-octo -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/i1164` | IN | 2026-12-04 | 6 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i1164 -- solver/proof/check_la_sites.py solver/proof/krawczyk.py solver/proof/la.py` |
| `wip/i1165-sprite` | IN | 2026-12-03 | 1 | rebased with edits (every + commit has a same-subject commit in main): 69f4f12f->9efe9857 [9efe9857 DD_PARTS.md: the 19 lines, the planted check and the outputs that change] | `git diff --stat origin/main origin/wip/i1165-sprite -- notes/DD_PARTS.md` |
| `wip/i1175-audit` | IN | 2026-12-04 | 10 | Merged after the snapshot: main's ee384357..977c17dd (float64_audit.py, float64_audit_table.py, data/float64_audit.csv, bits.yml, findings.csv) are this branch's files, byte-identical at the tip (`git diff origin/main origin/wip/i1175-audit -- solver/proof/flo [ee384357 float64_audit.py: the verdict bar and the scope, before any run; 977c17dd findings.csv: the float64 audit, the err classes and the freezing cut] | `git cherry origin/main origin/wip/i1175-audit  (empty after the 2026-12-05 fetch)` |
| `wip/i1178-a` | IN | 2026-12-04 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i1178-a -- hp/ladder_record.py hp/ladder_records_check.py` |
| `wip/i1178-kstar-gain` | IN | 2026-12-04 | 1 | Merged after the snapshot: main's ceb2298a is this commit (kstar_gain.py, kstar_gain_check.py); `git cherry` against origin/main of 2026-12-05 00:06 UTC shows no `+`. At the snapshot (5f6039a5) the branch read PART: main had gainq.py (24f4151f), the same compu [ceb2298a kstar_gain.py: bring in the k* stage's gain, gainq.py's computation; 24f4151f gainq.py: bring in the gain of every ladder record's err_resid] | `git cherry origin/main origin/wip/i1178-kstar-gain  (empty after the 2026-12-05 fetch)` |
| `wip/i1182-ratio-fit` | IN | 2026-12-04 | 1 | rebased with edits (every + commit has a same-subject commit in main): b88772bd->d712b3a9 [d712b3a9 singularity_type.py: solve the ratio fit with la.lstsq and add it to QUOTED_FITS] | `git diff --stat origin/main origin/wip/i1182-ratio-fit -- hp/singularity_type.py solver/proof/check_la_sites.py` |
| `wip/i252` | IN | 2026-11-09 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i252 -- hp/modecount_planted.py` |
| `wip/i370-sprite` | IN | 2026-12-03 | 1 | content in main: code and docs 0.92 covered, 100% of new identifiers in main | `git diff --stat origin/main origin/wip/i370-sprite -- solver/proof/gslow_svd.py solver/proof/lemma6_jump_M.py` |
| `wip/i372-sprite` | IN | 2026-12-03 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i372-sprite -- check_numbers.py hp/compare_published.py hp/data/delta_published_compare.csv` |
| `wip/i499-coordinator` | IN | 2026-11-11 | 3 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i499-coordinator -- hp/dz0_weak.py` |
| `wip/i501-subagent-runs` | IN | 2026-11-11 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i501-subagent-runs -- hp/near_null.py` |
| `wip/i502-subagent` | IN | 2026-11-11 | 3 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i502-subagent -- hp/near_null_eq.py` |
| `wip/i504-subagent` | IN | 2026-11-12 | 4 | content in main: code and docs 0.90 covered, 100% of new identifiers in main | `git diff --stat origin/main origin/wip/i504-subagent -- hp/near_null_eq.py hp/eq_test.py hp/octo_corrector.py` |
| `wip/i523-subagent` | IN | 2026-11-12 | 1 | rebased with edits (every + commit has a same-subject commit in main): 9ecdc675->ba0ec91b [ba0ec91b hp: serve the kernel's entry points from multishoot's engine] | `git diff --stat origin/main origin/wip/i523-subagent -- hp/Cargo.lock hp/Cargo.toml hp/modecount_cx/Cargo.lock` |
| `wip/i538-subagent` | IN | 2026-11-11 | 4 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i538-subagent -- hp/pole_bc.py` |
| `wip/i634-subagent` | IN | 2026-11-13 | 1 | rebased with edits (every + commit has a same-subject commit in main): 73be0a42->4f0f3df7 [4f0f3df7 hp: anm_run.py --save_jet, each base's series saved in all its parts (#634)] | `git diff --stat origin/main origin/wip/i634-subagent -- hp/anm_run.py` |
| `wip/i639-subagent` | IN | 2026-11-12 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i639-subagent -- check_numbers.py matter/SIGMA_DSS.md matter/sigma_ms/data/checks.csv` |
| `wip/i749` | IN | 2026-11-13 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i749 -- hp/modecount_circle.py hp/modecount_circle_planted.py` |
| `wip/i791` | IN | 2026-11-14 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i791 -- matter/CSS_STABILITY.md` |
| `wip/i801` | IN | 2026-11-14 | 1 | rebased with edits (every + commit has a same-subject commit in main): 7128bf69->0999e910 [0999e910 LARGE_D_WALL: track C, Delta at D 250-400 from the 1/n series, and BIAS: #313 resolved (#801)] | `git diff --stat origin/main origin/wip/i801 -- hp/track_c.py notes/BIAS.md notes/LARGE_D_WALL.md` |
| `wip/i816` | IN | 2026-11-14 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/i816 -- hp/newton_od_toy.py hp/octo_corrector.py` |
| `wip/inexact-newton` | IN | 2026-11-20 | 2 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/inexact-newton -- hp/lowered_lu.py notes/LARGE_D_WALL.md` |
| `wip/ks-chain-keep-plan` | IN | 2026-11-20 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/ks-chain-keep-plan -- hp/anm_run.py` |
| `wip/large-d-fastmul` | IN | 2026-11-26 | 3 | content in main: code and docs 0.89 covered, 98% of new identifiers in main | `git diff --stat origin/main origin/wip/large-d-fastmul -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/large-d-fastmul2` | IN | 2026-11-26 | 1 | rebased with edits (every + commit has a same-subject commit in main): 01e6669a->da4fb6c3 [da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products] | `git diff --stat origin/main origin/wip/large-d-fastmul2 -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/large-d-fastmul3` | IN | 2026-11-26 | 1 | rebased with edits (every + commit has a same-subject commit in main): 09fe2430->da4fb6c3 [da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products] | `git diff --stat origin/main origin/wip/large-d-fastmul3 -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/large-d-fastmul4` | IN | 2026-11-26 | 1 | rebased with edits (every + commit has a same-subject commit in main): b92076be->da4fb6c3 [da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products] | `git diff --stat origin/main origin/wip/large-d-fastmul4 -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/large-d-fastmul5` | IN | 2026-11-26 | 1 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3 [da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products] | `git diff --stat origin/main origin/wip/large-d-fastmul5 -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/large-d-fastmul6` | IN | 2026-11-26 | 1 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3 [da4fb6c3 form_s.rs: the Moebius series' Cauchy sums as relaxed products] | `git diff --stat origin/main origin/wip/large-d-fastmul6 -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/large-d-fastmul7` | IN | 2026-12-01 | 3 | rebased with edits (every + commit has a same-subject commit in main): b8a5e520->da4fb6c3, 9c10b2bf->705c2605, 6046ae8c->9b77bacf [705c2605 hp: pin multidouble =5.3.0, drop the [patch] to its series commits; 9b77bacf hp: move to multishoot 5.1.0, multisolver 0.3.1 and multidouble 6.4.0] | `git diff --stat origin/main origin/wip/large-d-fastmul7 -- hp/Cargo.lock hp/Cargo.toml hp/src/form_s.rs` |
| `wip/layer-a-cert-m` | IN | 2026-10-22 | 20 | A_M code and notes are in main; the branch's JSON and log records (ray.json, A_M_box_*.json, logs) differ because main regenerated them later; its 107-110 new identifiers are all in main, and its 31-33 quoted numbers are all in main's docs. [550b8a4f Merge the Layer A point certificate at M = 3 (proof/A_M.md, solver/proof/certify_M*.py); 4e987d15 Merge the Layer A lemmas for M harmonics (proof/A_lemmas_M.md, solver/proof/*_M.py)] | `git log origin/main --oneline -2 -- solver/proof/data/A_M_box_M3_1e-10.json solver/proof/lemma6b1_runs_M3_cert/ray.json  (merged 550b8a4f/4e987d15 on 2026-10-22, regenera` |
| `wip/layer-a-cert-m5` | IN | 2026-10-22 | 23 | A_M code and notes are in main; the branch's JSON and log records (ray.json, A_M_box_*.json, logs) differ because main regenerated them later; its 107-110 new identifiers are all in main, and its 31-33 quoted numbers are all in main's docs. [550b8a4f Merge the Layer A point certificate at M = 3 (proof/A_M.md, solver/proof/certify_M*.py); 4e987d15 Merge the Layer A lemmas for M harmonics (proof/A_lemmas_M.md, solver/proof/*_M.py)] | `git log origin/main --oneline -2 -- solver/proof/data/A_M_box_M3_1e-10.json solver/proof/lemma6b1_runs_M3_cert/ray.json  (merged 550b8a4f/4e987d15 on 2026-10-22, regenera` |
| `wip/layer-a-lemmas-m` | IN | 2026-10-22 | 18 | A_M code and notes are in main; the branch's JSON and log records (ray.json, A_M_box_*.json, logs) differ because main regenerated them later; its 107-110 new identifiers are all in main, and its 31-33 quoted numbers are all in main's docs. [550b8a4f Merge the Layer A point certificate at M = 3 (proof/A_M.md, solver/proof/certify_M*.py); 4e987d15 Merge the Layer A lemmas for M harmonics (proof/A_lemmas_M.md, solver/proof/*_M.py)] | `git log origin/main --oneline -2 -- solver/proof/data/A_M_box_M3_1e-10.json solver/proof/lemma6b1_runs_M3_cert/ray.json  (merged 550b8a4f/4e987d15 on 2026-10-22, regenera` |
| `wip/layer-a-m7-tail` | IN | 2026-10-22 | 31 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/layer-a-m7-tail -- solver/inner_stokes/hier_nb.py solver/inner_stokes/inner_nb.py solver/inner_stokes/logs/inner_nb_check.log` |
| `wip/layer-b-docs` | IN | 2026-10-22 | 5 | Layer B docs are in main (notes/LAYER_B_DOCS.md; PROOF.md, README and paper edited since); only the pre-edit wording differs. [8c2c30e5 notes: re-wrap the prose at 120 characters with wrap_prose.py; 56554d05 b5_threshold: regenerate the threshold estimates from B5(1)] | `git log origin/main --oneline -3 -- notes/LAYER_B_DOCS.md PROOF.md` |
| `wip/loader-fix` | IN | 2026-10-22 | 5 | dd_fits_mp.load_points fix merged as c7fc6445; the branch is the pre-merge WIP (LOADER_FIX.md draft, logs). [c7fc6445 Merge the loader fix (NUMERICS_REVIEW F7): dd_fits_mp.load_points reads the CSV's doubles exactly] | `git log origin/main -S'read the CSV' --oneline -- hp/dd_fits_mp.py` |
| `wip/low-d` | IN | 2026-10-22 | 15 | content in main: code and docs 0.96 covered, 98% of new identifiers in main | `git diff --stat origin/main origin/wip/low-d -- hp/lowD_dd.py hp/lowD_ecker.py hp/lowD_gamma.py` |
| `wip/mixed-precision` | IN | 2026-10-22 | 5 | Mixed-precision Newton and notes/MIXED_PRECISION.md are in main; the branch's hp/src lane, field and linalg files were later moved into multidouble and multishoot. [d5bdb1a1 Mixed-precision Newton in the double-double kernel: f64 SIMD Jacobian, double-double residual; 93402cf8 hp: the arithmetic comes from the multidouble crate] | `git log origin/main -S'newton_mixed' --oneline \| tail -2` |
| `wip/mode-count` | IN | 2026-10-22 | 18 | Unstable-mode count merged as 2ef50229 (notes/MODE_COUNT.md, hp/modecount_*); modecount_cx/lib.rs was edited afterwards (a5ab4a65 builds it on multishoot 5.3.2). [2ef50229 Merge the unstable-mode count (notes/MODE_COUNT.md, hp/modecount_*): one physical unstable mode at D = 30, 45, 61; a5ab4a65 hp/modecount_cx: build against multishoot 5.3.2's PeriodicLu factors] | `git log origin/main --oneline -S'Merge the unstable-mode count' \| tail -1` |
| `wip/od-broyden` | IN | 2026-11-20 | 3 | rebased with edits (every + commit has a same-subject commit in main): 8d2832eb->927db7a5, b6032f8b->86518146, 2b883799->cf859b8b [86518146 hp: od_broyden_check.py and od_broyden_ab.py for the Broyden corrector; 927db7a5 hp: add Broyden's updates between the octo-double corrector's LUs] | `git diff --stat origin/main origin/wip/od-broyden -- hp/anm_run.py hp/arclength.py hp/octo_corrector.py` |
| `wip/old-tasks-4` | IN | 2026-12-02 | 4 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/old-tasks-4 -- PROOF.md check_numbers.py notes/PROOF_QUEUE.md` |
| `wip/plan-auto` | IN | 2026-11-20 | 2 | rebased with edits (every + commit has a same-subject commit in main): 6b45bab8->e75d3342, 476b8ae2->64edf95e [64edf95e notes: the Taylor order by the cost of planned steps, measured; e75d3342 hp: choose the Taylor order by the cost of the planned steps] | `git diff --stat origin/main origin/wip/plan-auto -- hp/data/plan_auto/planted.txt hp/plan_auto_gain.py hp/src/lib.rs` |
| `wip/planted-selection-k13` | IN | 2026-10-22 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/planted-selection-k13 -- notes/PLANTED_SELECTION.md solver/inner_amp/planted_checks.json solver/inner_amp/planted_k13.py` |
| `wip/review-a3` | IN | 2026-10-22 | 3 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/review-a3 -- solver/proof/review_a3/cover_check.log solver/proof/review_a3/cover_check_drop.log solver/proof/review_a3/run_controls` |
| `wip/sa-922` | IN | 2026-11-16 | 5 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/sa-922 -- matter/sigma_ms/review_922/rv_band_mut.py matter/sigma_ms/review_922/rv_newton.py matter/SIGMA_BAND_review.md` |
| `wip/sa-926` | IN | 2026-11-16 | 2 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/sa-926 -- hp/lowD_highM.py notes/LOW_D.md` |
| `wip/sa-927` | IN | 2026-11-16 | 14 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/sa-927 -- hp/anm_lowd_pilot.py hp/lowD_fixed_plan.py notes/LOW_D_ANM.md` |
| `wip/series-par-at` | IN | 2026-11-17 | 3 | rebased with edits (every + commit has a same-subject commit in main): 5b4bb282->414a1a2b, 96ad2c59->40fc81d3, ed081a8d->7e93df74 [40fc81d3 hp: test the series by order at M = 32 in two pools, and time it; 414a1a2b hp: form the series' order-k sums in rounds, each lane vector a task] | `git diff --stat origin/main origin/wip/series-par-at -- hp/Cargo.lock hp/Cargo.toml hp/src/field.rs` |
| `wip/series-split` | IN | 2026-11-17 | 1 | rebased with edits (every + commit has a same-subject commit in main): f70cb8c0->e24047d1 [e24047d1 hp: form the horizon series' middle terms ahead of each jet order] | `git diff --stat origin/main origin/wip/series-split -- hp/src/lib.rs hp/src/model.rs hp/src/python.rs` |
| `wip/sigma-dss` | IN | 2026-10-22 | 14 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/sigma-dss -- solver/matter/data/sigdss_seed_l1_D4_kc23_D4.0000.npy solver/matter/data/sigdss_seed_l1_D4_kc31_D4.0000.npy solver/mat` |
| `wip/supercrit-nnlo` | IN | 2026-10-22 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/supercrit-nnlo -- ` |
| `wip/supercritical` | IN | 2026-10-22 | 15 | content in main: code and docs 0.88 covered, 100% of new identifiers in main | `git diff --stat origin/main origin/wip/supercritical -- solver/supercrit/eqmap.py solver/supercrit/lo_check.py solver/supercrit/logs/eqmap.log` |
| `wip/xf-757` | IN | 2026-11-14 | 1 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/xf-757 -- proof_status_lint.py` |
| `wip/xf-kappa` | IN | 2026-11-14 | 3 | every file the + commits touch is byte-identical to main's or has all its added lines in main | `git diff --stat origin/main origin/wip/xf-kappa -- matter/CSS_STABILITY.md solver/matter/css_inner_pert.py` |

## 4. Acceptance control (planted)

Built in a separate clone (`~/out1071/ctl_repo`, `git clone --shared` of the object store, refs local to it; nothing was written to this
repository's refs) from `origin/main` `5f6039a5`: branch `ctl/1071-control` at `15921653` (the parent of main's `7f8dce1f`; main is 6 commits ahead of it) with two commits:

1. `6751359e` adds `notes/CTL_1071_NEW.md`, 9 lines of planted prose that exist nowhere in main.
2. `bf51e614` is `git cherry-pick -n 7f8dce1f` (main's `hp/freezing_cut.py` and `hp/data/freezing_cut.csv`) with three wording edits
   ("Freeing" -> "Releasing", "about" -> "roughly", "is not computed" -> "is interpolated, not computed", "a clone" -> "a local clone").
   Its patch id differs from main's, so `git cherry` prints `+`.

Planted failures that must not read IN: `ctl/1071-mut10` (the same cherry-pick with every 10th word replaced) and `ctl/1071-mut4` (every 4th);
`ctl/1071-plain` is the unedited cherry-pick, which `git cherry` prints as `-`.

| branch | commit | file | classifier | coverage | expected | pass |
|---|---|---|---|---:|---|---|
| ctl/1071-control | `6751359e` new file | `notes/CTL_1071_NEW.md` | MISSING | 0.00 (169 shingles, 0 in main) | MISSING | yes |
| ctl/1071-control | `bf51e614` edited cherry-pick | `hp/freezing_cut.py` | IN | 0.97 (1068 of 1098) | IN | yes |
| ctl/1071-control | `bf51e614` edited cherry-pick | `hp/data/freezing_cut.csv` | IN | 1.00 (same blob) | IN | yes |
| ctl/1071-mut10 | `87ed5d11` | `hp/freezing_cut.py` | MISSING | 0.30 (330 of 1096) | not IN | yes |
| ctl/1071-mut4 | `fdc8a4a2` | `hp/freezing_cut.py` | MISSING | 0.00 (0 of 1096) | not IN | yes |
| ctl/1071-plain | `8eec9af7` | (none) | no `+` commit | | `-` in `git cherry` | yes |

Full output: `control/control_output.txt` (`git cherry` lists, then `scripts/control_report.py` and `scripts/classify.py --files` on
`work/ctl_analysis.json`). The commands to rebuild it are in section 8.

## 5. What I did, in order

1. `git fetch origin '+refs/heads/*:refs/remotes/origin/*'` (505 heads at origin, 504 besides main).
2. `git cherry origin/main <b>` on each: 161 with a `+` (the loop in section 8).
3. `scripts/collect2.py` reads, for every file the `+` commits touch, the branch tip, the merge base and main's tip (`git cat-file --batch`)
   and counts how much of what the branch added over its merge base is in main: (a) 7-word shingles, whitespace-normalised, so a re-wrapped
   paragraph still matches (`wrap_prose.py --write` re-wraps notes); against the same file, its rename target, and every text file of
   main; (b) added lines of 16 or more characters, the same way. `scripts/classify.py` turns that into IN (at least 0.90 of the new
   shingles in main), PART (0.35 to 0.90), MISSING (below 0.35) per file and a first suggestion per branch.
4. Three independent checks: `scripts/idcheck.py` (do the python/rust function and class names, `--flags` and note headings the branch adds
   exist in main), `scripts/subjmatch.py` (is there a main commit with the same or a 0.86-similar subject for each `+` commit), and
   `scripts/quoted.py` (are the branch's new decimals, matched on leading 5 or more digits, in main's README, notes, `.md`, `.tex`,
   `findings.csv`, `all_values.csv`, `named_values.csv`).
5. `git merge-tree --write-tree --name-only origin/main <b>` per branch (`scripts/mergetree.py`), and `git grep` of the branch's name in
   main's README, notes, findings.csv, AGENTS.md, proof, matter, paper (is main pointing at the branch).
6. Issue states: `GET /issues/1071` and its comments (2 calls), `GET /issues?state=all&per_page=100` pages 1 to 11 (11 calls; pages 1 to 10 return
   967 issues numbered 1 to 1184, page 11 returns HTTP 422 because GitHub caps this list at 1000 items). One more call listed the
   raw-data repository's root (1000 entries, GitHub's cap). 14 calls in all, under the limit of 50.
7. Classes: 66 branches meet a written rule (every touched file already identical or covered; or every `+` commit has a same-subject
   commit in main; or code and docs are at least 0.85 covered and at least 0.85 of the new identifiers are in main). The other 95 I
   read by hand (commit messages, the notes' verdict tables, `git grep` of main for the branch's distinctive names) and decided in
   `scripts/overrides.py`, which also holds each note and deciding command. `scripts/assemble.py` joins everything into `branches.csv`.
   The classifier's first suggestion changed for 63 of 161
   branches after reading (crosstab in section 6).

## 6. Error bars and cross-checks (what each is)

* **Shingle coverage** is a ratio of counts, not an estimate: it has no ± . Its cuts (0.90, 0.35) are my choices. The spread of the first
  suggestion over the choices is an *estimator range*, not a bound:

| cut (IN at least, MISSING below) | MISSING | PART | IN |
|---|---:|---:|---:|
| 0.85, 0.25 | 77 | 52 | 32 |
| 0.9, 0.35 | 77 | 55 | 29 |
| 0.95, 0.45 | 78 | 64 | 19 |

  The MISSING count is stable (77 to 78); the IN/PART boundary is not (19 to 32 IN), which is why I read the borderline branches.
  Source: `scripts/extras.py`, `work/extras.json`.
* **Cross-check by independent signals** (they share no code with the shingle test except reading the same blobs): of the 62 final
  MISSING branches, 61 have code/doc coverage below 0.35, 55 have under 0.6 of
  their new identifiers in main, 57 have no `+` commit with a same-subject commit in main. Of the 74 final IN branches,
  53 have code/doc coverage of at least 0.85, 69 have at least 0.85 of their identifiers in main, and
  39 have a same-subject main commit for every `+` commit. The IN branches below those marks were decided by another test: 25 by same-subject main commits (rebased with edits) and 11 by hand
  (`layer-a-cert-m`, `layer-a-cert-m5`, `layer-a-lemmas-m`, `loader-fix`, `mixed-precision`, `mode-count`, `layer-b-docs`, `hp-recip-md`, `i1124-resid`, each with a main commit named in section 3, and `i1175-audit` and `i1178-kstar-gain`, which main merged after the snapshot).
* **Planted control** (section 4): the new file is MISSING, the edited cherry-pick is IN at 0.97, and two heavier edits (every 10th and 4th
  word replaced) are not IN (0.30 and 0.00). That bounds what the IN cut can mistake: three edited phrases (30 of 1098 shingles)
  are IN; one of every 10 words is not.
* **Blind spots**: a branch whose content moved to another file under another wording passes as MISSING in the shingle test and is
  caught only by the identifier and subject tests; the identifier test reads only python, rust, `--flags` and markdown headings
  (not lean, shell or C); `quoted.py` counts constants both texts share (a published value) as quoted, so its ratio is an upper bound
  on how much of the branch's own result main quotes; the paragraphs name the numbers main lacks.
* Crosstab, classifier suggestion -> final class: IN->IN: 29, MISSING->IN: 4, MISSING->MISSING: 62, MISSING->PART: 4, MISSING->SCRATCH: 1, MISSING->STALE: 6, PART->IN: 41, PART->PART: 7, PART->SCRATCH: 5, PART->STALE: 2.

## 7. Discrepancies


1. **Changes after the snapshot (fetch 23:25 UTC, rechecked 2026-12-05 00:06 UTC).** `origin/main` moved from `5f6039a5` to `977c17dd` by 15 commits (the float64 audit: `ee384357` ... `977c17dd`, and `ceb2298a` kstar_gain.py). That merged two branches I had as unmerged: `wip/i1175-audit` (read MISSING; its files are now byte-identical to main's) and `wip/i1178-kstar-gain` (read PART; `ceb2298a` is its commit). Both are IN in `branches.csv`, with the snapshot class in the note. `git cherry origin/main <b>` was repeated for all 161 branches against the later state: no other branch's `+` set changed. One branch is new and is **not classified**: `wip/i1178-b` (2 commits made 23:54 and 23:55 UTC: `export_lowD.py: a record with a long series tail is not a value`, `export_delta_all.py: first-order err_kinds no longer say bound`; 11 files differ from main). My refs `origin/*` now show the later state (a second `git fetch` updates them opportunistically); the work files are the snapshot's.
2. **#1071's body against main.** The body names `wip/od-broyden`, `wip/inexact-newton`, `wip/plan-auto` as holding LARGE_D_WALL findings main lacks. Main has all three: Broyden's updates (`notes/LARGE_D_WALL.md` line 1403, commit `cf859b8b`), "Lower-precision Newton matrices: valid only where they save nothing" (line 1282) and "The Taylor order by the cost of planned steps" (line 1386). The branches' patches differ from main's only by edits (`od-broyden`: identifiers 34/34 in main, every `+` commit has a same-subject main commit; `inexact-newton`: 28/28; `plan-auto`: 64/66). All three are IN. `wip/exact-recip-1043-4204c9f9` is IN as well: `--od_start_F` is in main (`82cf936f`), with `EXACT_RECIP.md` (`394c9f2d`).
3. **#1071 is open with no comment and no acceptance table** (`api/i1071.json`: comments 0, updated 2026-11-22). Its "about 35 branches" is the count for branches touched since 2026-11-12; the same `git cherry` over every remote branch gives 161.
4. **Closed issues with unmerged results.** 23 MISSING or PART branches name only closed issues: `feat/mode-equil`, `wip/i1078-dm`, `wip/i1117-jvp-s`, `wip/i1117-nk`, `wip/i1117-nk-fastmul7`, `wip/i1119-relax`, `wip/i1125-fit`, `wip/i1127-ell-mc`, `wip/i1129-factored`, `wip/i1131-connection`, `wip/i1154-xi`, `wip/i1156-ellcollapse`, `wip/i259`, `wip/i668`, `wip/i713-subagent`, `wip/i744`, `wip/i800`, `wip/m752-854`, `wip/mode-horizon-1083`, `wip/qd-mode-1082`, `wip/xf-884`, `wip/xf-900`, `wip/xf-902`. Closing the issue did not bring the branch's result into main. Another 18 name no issue: `claude/qd-horizon-on-main`, `claude/qd-mac-on-main`, `feat/jet-run-sizes`, `fix/project-start-pred`, `hp/mixed-corrector`, `wip/ac38-subagent`, `wip/ac53-subagent`, `wip/bench-local`, `wip/f64-residual`, `wip/gpu-feasibility`, `wip/large-d-form-s`, `wip/large-d-inner`, `wip/m7-radius`, `wip/modecount-local`, `wip/qd-horizon`, `wip/qd-mac`, `wip/t101-mac`, `wip/tau-map`.
5. **Main cites branches as the home of code it lacks.** `feat/jet-run-sizes` (1 line(s)); `hp/mixed-corrector` (1 line(s)); `wip/i1098-sing` (3 line(s)); `wip/i1129-factored` (1 line(s)); `wip/i744` (2 line(s)); `wip/large-d-inner` (1 line(s)); `wip/lit-gaps-eeg` (1 line(s)); `wip/m752-854` (1 line(s)); `wip/qd-horizon` (4 line(s)); `wip/t101-mac` (1 line(s)). Examples: `notes/LOW_D.md:526` says `feat/jet-run-sizes` keeps the jet sizes; `notes/OCTO_DOUBLE.md:250` says `hp/mixed-corrector` is "not merged"; `notes/CRAWL.md` says `wip/m752-854 394e45b0, not merged`; `notes/FACTORED_HORIZON.md:332` quotes runs of `--ks_w` on `wip/i744`, and main has no `ks_w`. Deleting these remote branches (#1071's step 5) would leave those citations pointing nowhere.
6. **A re-quote that differs from main.** `wip/pade-duals-requote` (`61639afd`) gives the P_gap lower end 2.2e-7 in `notes/PADE_FAR_END.md`; main's `0fb2d03b` gives 6.2e-7 (`git show origin/main:notes/PADE_FAR_END.md | grep -n 'P_gap | P_hi/P_lo'`, line 870). Main's value follows a full double-double rerun, so the branch is STALE, not a competing result.
7. **Commit trailers.** AGENTS.md forbids `Co-Authored-By` lines; `claude/qd-horizon-on-main` (23), `claude/qd-mac-on-main` (43), `feat/jet-run-sizes` (1), `wip/f64-residual` (1), `wip/t101-mac` (22), `wip/tau-map` (4), `wip/qd-horizon` (23), `wip/qd-mac` (24) carry them in commits that are not in main. Merging by rebase would carry the trailers in unless reworded.
8. **Numbers in commit messages that are not issues of this repository.** `#22` (`claude/qd-*-on-main`: "multidouble's (PR #22"), `#65` (`wip/qd-mode-1082`: "multishoot#65"), `#194` (`wip/hp-adopt-md`: "nmoinvaz/multidouble#194"), `#209` and `#210` (`wip/i1119-relax`: "multidouble#209", "multidouble PRs #209, #210") are pull requests of the multidouble and multishoot repositories. They are not in the API's list of 967 issues of this repository and `branches.csv` shows them as `not-in-API-list`. `notes/ISSUE_NUMBERS.md` maps the old numbers #22, #65, #194, #209, #210 to other tasks (#310, #346, #419, #426, #427); those mappings do not apply to these references.
9. **The issue list has 217 numbers missing** (1184 numbers, 967 returned): `notes/ISSUE_NUMBERS.md` says tasks without comments were made again under new numbers on 2026-11-10. A `#n` in a commit older than that day can therefore name a task under its old number. The two such numbers on MISSING/PART-adjacent branches, #242 (`wip/i252`, "Make modecount_wind check every interval of an edge") and #259 (`wip/i259`, "Compute modecount_cx's series terms in quad-double"), exist as closed issues whose titles fit the branches.
10. **Local `main`** in the worktree repository is `34fc08e3` (2026-12-02), not origin's `5f6039a5`: a `git cherry main <b>` run there would over-report.

## 8. Reproduce, and what I could not do

Pin the snapshot first (`origin/main` has moved; `5f6039a5` is what the worktree is on). Git commands run in `~/w1071`, python commands in `~/out1071`:

```
SNAP=5f6039a5
git -C ~/w1071 fetch origin '+refs/heads/*:refs/remotes/origin/*'
cd ~/out1071; mkdir -p work api
git -C ~/w1071 for-each-ref refs/remotes/origin --format='%(refname:short)' | grep -v -e '^origin$' -e '^origin/HEAD$' -e '^origin/main$' | sort > work/all_branches.txt
while read b; do printf '%s\t%s\t%s\t%s\n' "$b" "$(git -C ~/w1071 cherry $SNAP "$b" | grep -c '^+')" "$(git -C ~/w1071 rev-list --count $SNAP.."$b")" "$(git -C ~/w1071 log -1 --format=%cI "$b")"; done < work/all_branches.txt > work/cherry.tsv
awk -F'\t' '$2>0{print $1}' work/cherry.tsv > work/plus_branches.txt           # 161 lines
python3 -I scripts/collect2.py ~/w1071 $SNAP work/analysis2_all.json --branches work/plus_branches.txt   # about 15 min on one process for 130 branches
python3 -I scripts/classify.py work/analysis2_all.json --json work/classes.json > work/classes.txt
python3 -I scripts/idcheck.py ~/w1071 $SNAP work/analysis2_all.json work/idcheck.json
python3 -I scripts/subjmatch.py ~/w1071 $SNAP work/analysis2_all.json work/subjmatch.json
python3 -I scripts/quoted.py ~/w1071 $SNAP work/analysis2_all.json work/quoted.json
python3 -I scripts/mergetree.py ~/w1071 $SNAP work/plus_branches.txt work/mergetree.json
python3 -I scripts/signals2.py > /dev/null; python3 -I scripts/auto_rule.py
# issue states: curl 'https://api.github.com/repos/nmoinvaz/choptuik-large-d/issues?state=all&per_page=100&page=N&sort=created&direction=asc' > api/issues_pN.json, N = 1..10
python3 -I scripts/issues_map.py work/analysis2_all.json; python3 -I scripts/stacks.py work/analysis2_all.json work/plus_sets.json
python3 -I scripts/assemble.py; python3 -I scripts/extras.py; python3 -I scripts/generate_report.py
bash control/build_control.sh "$(git -C ~/w1071 rev-parse --git-common-dir)" /tmp/ctl2     # the planted control
```

`collect2.py` was run as one process for the first 130 branches (15 minutes, stopped there) and as three more for the rest; the pieces `work/analysis2*.json`
are merged into `analysis2_all.json`, the file every later step reads. `scripts/overrides.py` holds the hand decisions; `rec.py`, `show_bad.py`,
`notes_view.py`, `wide.py`, `table_signals.py` and `brief.py` are the viewers I read the branches with. The control, rebuilt from
`control/build_control.sh`, gives the same four tree ids as the one in `control/control_output.txt` (`92005f36468e`, `2c2c8f9f7e28`,
`c702a7bad4b8`, `eef3ea46915e`).

Not done, and why:

* **I did not judge whether a MISSING result still holds** (#1071's step 2 asks for review of what still holds): I checked only that main lacks it.
  Reviewing the 62 MISSING branches' results is the merge pass proper.
* **The per-branch "finding or number"** is from the commit messages for most branches, and from the notes' verdict tables only for `lowd-sonic`,
  `large-d-inner`, `large-d-factored` and `i668`; I did not read the other notes through.
* **The raw-data repository was not cloned** (no class depends on it, and its size is unknown). One root listing (1000 entries, the API cap) shows
  folders for the runs the MISSING notes name (`I997-mac-sonic`, `I1090-mac`, `I1115-mac`, `I1116-mac`, `I1088-mac`, `I668-macm3`, `I1162-*` and
  others); `T69` and `T71` of the qd family are past the cap and were not checked.
* **Nothing was built or run.** hp (Rust) was not built (instruction); the branches' Python tools were not run. A clean `merge-tree` is a textual statement.
* **Binary files** (530 `.npz` on the qd family) were compared by blob only: they differ from main's where main has the path, and are absent where it has none.
* **`wip/i1178-b`** appeared after the snapshot and is not classified.
* **`git merge-tree --write-tree`** writes tree objects into the repository's object store (no refs, no commits). The only other writes to `.git`
  are the two fetches (remote-tracking refs and objects); the `refs/later/*` refs of the second one were deleted.
