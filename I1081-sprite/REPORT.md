# REPORT: #1081 item 2, c1check's tolerance must scale with h (t5, 2026-12-04, 23:26 to 23:58 UTC)

Machine: Fly sprite, 8 CPUs, every run under `nice -n 10`. **I exceeded the 4-process limit twice:** 5 processes for about 4 min
(`m5.sh`'s four runs beside the full guard script) and for seconds (`step5_inventory.py check` beside four rays). Python 3.14.4, python-flint 0.9.0, numpy 2.5.4
(`~/venv`). Code under test: main 5f6039a5 in `~/w1081`. "Old code" is `git archive d78d770e~1` (b7302a1e, the fixed 1e-11),
extracted to `~/out1081/old_tree`. Raw outputs are in `~/out1081/{logs,runs}`; nothing was pushed or committed (no credentials).

## 0. The premise is out of date: item 2 is already on main

Issue #1081's last two comments (7409180005 and 7409198002, 2026-12-04 10:46 and 10:47 UTC) report item 2 done and merged
(fast-forward to 8b7923e1). 8b7923e1 is an ancestor of this worktree's HEAD.

| commit | date | what |
|---|---|---|
| d78d770e | 12-03 13:34 | `c1_tol(h)`: 0.1 h capped at 1e-11, floor 1e-13 (the floor equalled h at 1e-13) |
| 432a4b23 | 12-04 02:40 | 0.1 h from 1e-13 to 1e-10, 1e-11 above and below; prints the largest and the smallest excess; `--c1tol=T` |
| b0e20ec5, feb0ce6d | 12-04 02:40 | step 5 steps `cover_M3_h{11,13}_*`; guard 6 controls |
| 57e43806, 8b7923e1 | 12-04 02:40 | stored M = 3 logs; A_lemmas_M.md text |

So I **wrote no new tolerance rule and changed no code**. I did the other parts of the task against main's rule: the scale
argument (§1), requirements (a) to (d) (§3), the stored files (§4). The task asked for the argument before any code change, and
none was made. The one change in the worktree is a refreshed stored log (§4, finding 2).

## 1. What c1check compares, and its scale in h

Per row j (1, 6, 9, 11) and component k (real and imaginary parts apart), with x̂ the centre and δ = h(1 − 1e-6):

- C = centre set, a Lohner enclosure of y⁺(s_j; x̂). Midpoint m, radius r_c. **r_c does not depend on h**: 3.68e-15, 6.07e-14,
  4.91e-13, 4.18e-12 at rows 1, 6, 9, 11 at h = 1.1e-9, 1e-11 and 1e-13 alike (`logs/scan2_fund_*.txt`).
- V = enclosure of ∂y/∂xᵢ over X. The full set is S = C + V·[−h, h]ᴹ⁺¹ (mean value theorem; `validated_int.Lohner.box`).
- p±ᵢ = double-precision y⁺ at x̂ ± δeᵢ (`c1_values`: series at ρ₀, then DOP853 at rtol 1e-12, atol 1e-14).
- excess(S, p) = the smallest inflation of S that contains p (`c1_excess`).

The quantity compared is the displacement of the moved point from the centre set:

```
p±ᵢ − m  =  ±δ·∂ᵢy(x̂)  +  R  +  e                     (first-order term, C¹ remainder, error)
```

| term | size | h-dependence |
|---|---|---|
| ±δ·∂ᵢy | h·∣Vᵢ∣, with min ∣Vᵢ∣ = 0.335 (fundamental), 0.309 (excited 1), 0.213 (excited 2), all at row 1 | linear |
| R = ½δ²∂ᵢᵢy(ξ), the Lipschitz/C¹ remainder; V's radius is h·sup∣∂ᵢᵢy∣ | at most 3.0e-6 of the first-order term at h = 1.1e-9 (the `rel` column) | h² |
| e = r_c-sized enclosure slack plus the double-precision error of the path | r_c above; unabsorbed part 0 (excited), 1.9e-13 (fundamental, row 11, centre-only set), 6.5e-15 (M = 5, h = 1e-18) | none |

Two verdicts follow:

| check | set | passes iff | scale |
|---|---|---|---|
| unmutated | S | e_clean ≤ tol, with e_clean = max(0, ∣e∣ − r_c − h·rad V − …) | tol must exceed an h-independent noise floor |
| `nov` | C only | e_nov = min over moved points of (h·∣Vᵢ∣ − r_c − …) > tol | tol must stay below a signal that is linear in h |

Hence tol(h) = ρh with ρ < min∣Vᵢ∣ − (r_c + ε)/h, and h·ρ ≥ the noise floor. A constant tol c can fire the control only for
h > c/min∣Vᵢ∣: 3.0e-11 (fundamental), 3.2e-11 (excited 1), 4.7e-11 (excited 2) for c = 1e-11. That is the finding-10 failure;
the old code gives exit 3 at h = 1e-11 at both excited zeros, and `--c1tol=1e-11` (the same inflation) at the fundamental centre (§2b).

**Rule on main, `c1_tol` (`lemma6b1_cover_M.py:474-486`):** tol = 0.1 h for 1e-13 ≤ h ≤ 1e-10, and 1e-11 outside that range.

| piece | justification (checked here) |
|---|---|
| 0.1 h | at most min∣Vᵢ∣/2.1. Signal over tol: 3.35 (fundamental), 3.07 (excited 1), 2.07 (excited 2) at h = 1e-11 |
| 1e-11 above 1e-10 | leaves the fundamental zero's printed numbers unchanged (§2a). The signal is already 37 times tol there |
| 1e-11 below 1e-13 | M = 5's h = 1e-18 needs tol ≥ 6.5e-15 for the clean check; `nov` cannot fire there (points equal x̂ in doubles) |

## 2. Requirements

All commands run from `~/w1081/solver/proof`, `PY=~/venv/bin/python`, `P3` = `ray.json`'s `x` of `lemma6b1_runs_M3_cert`
(`scripts/env.sh`). M = 3 `c1check` takes 14 s per run here.

### (a) the fundamental zero, h = 1.1e-9 (`scripts/fund.sh`; logs `logs/fund_{old,new}{,_nov}.log`)

`$PY lemma6b1_cover_M.py c1check --M=3 --h=1.1e-9 --tag=_cert --x=$P3 [--mutate=nov]`

| run | exit | verdict | line added by the new code (the only difference from old) |
|---|---|---|---|
| plain | 0 | `every point inside its set: True` | `largest excess of a point over its set: 0.0e+00, inflation 1.0e-11` |
| `--mutate=nov` | 0 | `every off-centre point outside: True` | `smallest excess of an off-centre point over the centre set: 3.7e-10, inflation 1.0e-11` |

`diff fund_old.log fund_new.log` is one added line (`4a5`) for each of the two runs. Every set radius and every in/OUT entry is
identical. **Every changed line is that one added line; none is a changed number.** The inflation is 1e-11 at h = 1.1e-9, so
the tolerance itself is unchanged there.

Against stored files (`scripts/cmp_stored.py`; `logs/cmp_stored_M3_h1.1e-9.txt`, `logs/cmp_stored_M5.txt`):

| stored | files | result |
|---|---|---|
| `lemmas_M_runs/c1check_M3_cert.log`, `_nov.log` (main) | 2 | byte-identical to my new-code output |
| step 5 step logs `cover_M3_c1check{,_nov}.log` (7 folders of dh370, mm5, win2) | 22 | 2 identical (dh370 `step5-main2`), 20 differ by exactly the one added line |
| step 5 step logs `cover_M5_c1check{,_nov}.log` (h = 1e-18; M = 5 run here, 61 s, `scripts/m5.sh`) | 14 | 2 identical, 12 differ by the one added line. M = 5 old against new: the same one added line |

M = 5: plain exit 0 with largest excess 6.5e-15; `nov` exit 3 with smallest excess 1.3e-15. The `nov` log reads False, as step 5
expects (`exp=3` in the inventory).

### (b) `--mutate=nov` fires at h = 1e-11 at both excited zeros (`scripts/exc.sh`; `logs/exc{1,2}_h11_*.log`)

Stored C¹ rays of raw `I1079-macm3/h2/lemma6b1_runs_M3_exc{1,2}/ray.json`.
`c1check --M=3 --h=1e-11 --x=<ray x> --runsdir=<that dir> --mutate=nov`

| zero | new code (inflation 1e-12) | `--c1tol=1e-11` | old code | smallest excess / tol |
|---|---|---|---|---|
| excited 1 | exit 0, True, 3.1e-12 | exit 3, False | exit 3, False | 3.1 |
| excited 2 | exit 0, True, 2.1e-12 | exit 3, False | exit 3, False | 2.1 |
| fundamental centre (own ray, `ray --c1 --h=1e-11`) | exit 0, True, 3.4e-12 | exit 3, False | old code not run (`--c1tol=1e-11` has the same inflation) | 3.4 |

The two controls that must fail (fixed 1e-11, and the old tree) do fail, so the check can fail.

### (c) the unmutated check passes at h = 1e-11 (same runs)

Exit 0 and `C1 PLANTED TRUTH: ... True` at excited 1, excited 2 and the fundamental centre, new and old code. Largest clean
excess 0.0e+00 everywhere. The stored I1079 logs `I1079_h2_c1check_exc{1,2}.log` (old code) differ from the new output in
the four set radii and one added line. Each radius is smaller by 9.0e-12, the inflation going 1e-11 → 1e-12 (e.g. row 1 of
excited 1: 2.54e-11 → 1.64e-11). The verdict line is the same. Raw files; not rewritten.

### (d) at h = 1e-9 the control still fires (`scripts/rays.sh`; `logs/c1_*_h9_*.log`)

My own C¹ rays at h = 1e-9 (237 to 291 s each). The tolerance there is 1e-11, the same as the old code's.

| centre | plain | `nov` smallest excess | excess / tol |
|---|---|---|---|
| fundamental | True | 3.4e-10 | 34 |
| excited 1 | True | 3.1e-10 | 31 |
| excited 2 | True | 2.1e-10 | 21 |

All exit 0. (The certificate's h = 1.1e-9: 3.7e-10, ratio 37, §(a).)

## 3. The h-scan and the measured scale (`scripts/scale_scan.py`, `scripts/summarize.py`; `summary_table.md`)

C¹ rays made here: fundamental 1e-9, 1e-11, 1e-13; excited 1 at 1e-9, 1e-13; excited 2 at 1e-9, 1e-12, 1e-13. Each took 178 to
317 s. The 1e-11 excited rays are the raw ones. "nov excess" is the minimum over rows 1, 6, 9, 11 and the 8 moved points.

| centre | h | tol | nov excess | /h | /tol | clean max excess | `nov` fires |
|---|---|---|---|---|---|---|---|
| fundamental | 1.1e-9 | 1e-11 | 3.69e-10 | 0.335 | 36.9 | 0 | yes |
| fundamental | 1e-9 | 1e-11 | 3.35e-10 | 0.335 | 33.6 | 0 | yes |
| fundamental | 1e-11 | 1e-12 | 3.35e-12 | 0.335 | 3.35 | 0 | yes |
| fundamental | 1e-13 | 1e-14 | 3.22e-14 | 0.322 | 3.22 | 0 | yes |
| excited 1 | 1e-9 | 1e-11 | 3.09e-10 | 0.309 | 30.9 | 0 | yes |
| excited 1 | 1e-11 | 1e-12 | 3.07e-12 | 0.307 | 3.07 | 0 | yes |
| excited 1 | 1e-13 | 1e-14 | **0** | 0 | 0 | 0 | **no** (exit 3) |
| excited 2 | 1e-9 | 1e-11 | 2.13e-10 | 0.213 | 21.3 | 0 | yes |
| excited 2 | 1e-11 | 1e-12 | 2.07e-12 | 0.207 | 2.07 | 0 | yes |
| excited 2 | 1e-12 | 1e-13 | **0** | 0 | 0 | 0 | **no** (exit 3) |
| excited 2 | 1e-13 | 1e-14 | **0** | 0 | 0 | 0 | **no** (exit 3) |

The first-order law in §1 holds against the stored derivative columns. The smallest displacement over h equals
min∣Vᵢ∣ to 3 digits at h ≥ 1e-11 (0.335, 0.922, 5.78, 25.5 by row). The departure `rel` is at most 3.0e-6 at h = 1.1e-9. It
grows as h falls (1.8e-4 at 1e-11, 4.4e-2 at 1e-13: 60 and 240 times), the signature of noise η/(h∣V∣); a remainder would
shrink. So 3.0e-6 is an upper bound on the C¹ remainder's relative size, not a measurement of it.

## 4. Stored files and step 5

The rule changes `c1check`'s printout (one added line) and the inflation at h < 1e-10. Stored files that hold its output:

| stored file | changed by the rule | status on main | regenerate |
|---|---|---|---|
| `lemmas_M_runs/c1check_M3_cert.log`, `_nov.log` | +1 line each. Main's older version also had rows 9 and 11 radii 5.46e-08, 5.08e-07; the cause is the #1159 `ray.json`, not the rule: old code on today's ray gives 5.41e-08, 5.03e-07 | current (57e43806); equals my rerun | `$PY lemma6b1_cover_M.py c1check --M=3 --h=1.1e-9 --tag=_cert --x=$P3 [--mutate=nov]`, 14 s |
| `lemmas_M_runs/mutations_M.json` (`c1_truth_M3`, `c1_nov_M3` tails) | +1 line each in `tail` | current (87350bf1) | `mutations_M.py --all`, 3741 s: not run |
| step 5 step logs `cover_M{3,5}_c1check{,_nov}.log` | +1 line | step 5 outputs are compared; these two kinds have no `out=`, so only the step logs are. Folders made before 432a4b23 differ from newer by that line (§2a) | `step5_run.py`, stage 2 and 3 |
| `lemmas_M_runs/fixed_point_guards.log` | guard 6's first line and two new controls | **stale**: regenerated 12-03 17:07, before feb0ce6d | below |

`step5_inventory.py check`: exit 0, 0 unlisted (`logs/step5_inventory_check.txt`); `selftest` passes.

## 5. Findings and discrepancies (numbered)

1. **The task's premise is stale** (§0). Not a defect.
2. **`lemmas_M_runs/fixed_point_guards.log` is stale.** The stored log lacks the new guard-6 text and the two controls
   "(the earlier fixed 1e-11, not caught)". Nothing in step 5 or the checks reads it. Full regeneration took 6.5 min:
   `cd solver/proof && PY=~/venv/bin/python RAW=../../../choptuik-large-d-raw ./fixed_point_guards.sh > lemmas_M_runs/fixed_point_guards.log`
   (needs the raw files `I103-macm3/A_M2_6a_M5_sub1e-18.json`, `I184-macm3/B_M5_sub1e-18_phat.json` and `I1079-macm3/h2`).
   Result: exit 0, "ALL AS EXPECTED", 37 controls OK, 0 skipped. It differs from the stored log in exactly those 3 lines.
   **It is applied in the worktree, uncommitted: this is the whole of `changes.patch`.**
3. **"The control fires at 1e-9, 1e-11 and 1e-13" holds only at the fundamental centre** (the coordinator's closing comment;
   the `c1_tol` docstring; `A_lemmas_M.md:920-922`; `fixed_point_guards.sh:10`). At the excited centres it fires at 1e-9 and
   1e-11 but not at 1e-13 (both zeros) or 1e-12 (excited 2; excited 1 not tried): the smallest excess is exactly 0 at rows 6,
   9, 11. The cause is r_c, which is h-independent and larger there (row 11: 1.15e-11 and 3.11e-11, against 4.18e-12): a point
   moved by h∣V∣ < r_c stays inside the centre set. **No tolerance can fix this, even tol = 0.** At excited 2 the threshold lies between 1e-12 and 1e-11
   (r_c/∣V∣ at rows 6 to 11 gives about 3e-12: an estimate, not run). A covering below it has no firing control from
   `c1check`. The recorded coverings are at 1e-11, so item 2's aim is met.
4. **"By at least 0.3 h" holds at the fundamental centre (0.335) and excited 1 (0.309), not at excited 2 (0.213, 0.207 at
   h = 1e-11).** The margin there is 2.07, as the coordinator's table says, not the 3 that 0.3/0.1 suggests.
5. **`nov` does not test its own premise.** In `nov` mode `c1check` returns `offout` only; the centre's membership is printed and
   ignored. At the fundamental h = 1e-13 the centre point is outside the centre set at row 11 (`centre OUT`, in my log and in
   win2's `I1081-win2/step5/step_logs/cover_M3_h13_c1check_nov.log`), by 1.9e-13 against tol 1e-14. 1.9e-13 is the
   double-precision error of the M = 3 centre set at row 11 and does not depend on h. The docstring's floor argument names only
   M = 5's 6.5e-15 for the clean sets. The verdict is not affected: rows 1, 6, 9 have the centre in and every moved point out
   (smallest 3.2e-14, from row 1). `A_lemmas_M.md:919` says "the centre stays inside", which is not true of this run.
   Option, **not applied, not run** (it makes `cover_M3_h13_c1check_nov` exit 3, so C1_HMIN would rise to about 2e-12):
   ```diff
   +    cin = True                              # next to allin, offout
   -            if name == "centre":
   -                allin = allin and inside
   +            if name == "centre":
   +                allin = allin and inside
   +                cin = cin and inside
   ...
   -        return offout
   +        return offout and cin
   ```
6. **M = 5 has no firing `nov` control among the steps** (h = 1e-18, exit 3 expected; reproduced: 1.3e-15 against 1e-11). As
   win2 reported. I did not rerun the stored h = 1e-9 M = 5 run of I112 (needs an M = 5 ray at 1e-9).
7. `step5_inventory.py` gives `est` = 5 min for `cover_M3_c1check` (1 min for the h11/h13 ones); measured here 14 s. A stale
   estimate, minor.

## 6. Not done

| item | why |
|---|---|
| `check_numbers.py --selftest` | needs `hpkernel` (the Rust build; told not to build hp). `logs/check_numbers_selftest.log`. The worktree change holds no quoted number |
| `mutations_M.py --all` (3741 s) | over 20 minutes |
| M = 3 at h < 1e-13; excited 1 at h = 1e-12; an M = 5 ray at 1e-9 | not run; no prediction made beyond finding 3 |
| the excited zeros' stored I1079 / review C1CTRL logs (63 logs of win2's comparison) | I compared 22 + 14 step logs and 2 stored I1079 logs; not win2's other 25 |

## 7. What each number is

| kind | numbers |
|---|---|
| bound (rigorous ball arithmetic, from the stored sets) | r_c, R_full, set radii |
| estimator (double-precision path of `lemma6b1_estimate_M`, DOP853 at rtol 1e-12; `c1check` itself says "NOT rigorous, a control") | every excess, the dev/h column, eta_c, exC0. Printed to 2 digits by `c1check`, 3 by `scale_scan.py`; no ± is attached |
| cross-check | `rel`: the double-precision displacement against the stored variational column. The two paths are separate code (series plus DOP853 against `start_data_u` plus `validated_int.Lohner`). They share the centre x̂, the design rows and, I did not verify, how far their model equations are independent |
| ratios (excess/h, excess/tol) | quotients of two estimators; the minimum over rows, components and the 8 moved points |

## 8. Files in `~/out1081`

`REPORT.md`, `changes.patch` (3-line change to a stored log), `summary_table.md`, `scripts/` (env.sh, fund.sh, exc.sh, rays.sh,
rays2.sh, m5.sh, scan_all2.sh, scale_scan.py, summarize.py, cmp_stored.py), `logs/` (every run's log, the h-scan, the guard
runs `guards_full.log` and `guard6.log`), `runs/` (8 C¹ rays, 35 MB), `old_tree/`, `api/` (2 API calls used of 50). Suggested raw
folder name: `I1081-t5/`. To redo the raw side: sparse clone of `choptuik-large-d-raw` at `~/choptuik-large-d-raw` with
`I1079-macm3`, the two guard-4 files and `**/step_logs/*c1check*.log`.
