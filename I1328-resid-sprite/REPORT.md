# REPORT: an independent residual of the RT solver's states in 45 digits (#1328, #1195)

Branch `wip/i1328-residual` in `~/w1328res`, from bb1c595f6. Start 2026-12-25 09:47 UTC (`start.txt`), report written about
11:55 UTC. Raw output is staged in `~/out1328res/raw/I1328-resid-sprite/` (not pushed: no credentials, and the shared
raw-data clone has someone else's uncommitted change in `I363-r12-sprite/`, which I did not touch).

## Verdict

1. **The tool works and the four solved states hold the solver's floor.** Largest block mismatch of the state against the
   equations (5), in 192-bit arithmetic: D 4 3.3e-43, D 8 3.5e-39, D 40 with exact constants (`d40_new`) 1.1e-32, D 3.003
   3.5e-30 (centre block; its other blocks 1.7e-31 and below). Each is numerical evidence, a midpoint with no enclosure.
2. **The planted truth failed as the task set it.** The bar fixed from the four others before `d40_old` was run was 1e-29
   (`bar.md`, 10:30 UTC, 2.9 times the largest of them). `d40_old` has 1.1e-30 and passes. Why: D 3.003's floor
   (3.5e-30) forces the bar up, and the defect is 100 times its twin's centre block, which is not enough to clear it.
3. **The defect is nevertheless seen** by comparison with `d40_new` at the same D and M: all ten blocks are 92 to 3.0e5
   times larger (`--vs`, exit 1). From ξ 0.5 on, old is 2.2e-34 and above and new is 1.4e-39 and below (D 3.003: 5.1e-39).
   `--fbar=1e-37` uses that gap, and it was set **after** `d40_old` was seen, on five states. It makes `d40_old` exit 1 and
   `d40_new` and the three others exit 0. It is not independent evidence.
4. **`--mutate=dconst` as specified is a no-op for these states**: D is a double (lo 0.0), so D − 1, D − 2, D − 3 and
   (D − 3)(D − 2) are exact in double-double. I made it put the four constants off by 2⁻¹⁰⁷ of themselves (the largest
   rounding error); it then fails on `d40_new` by `--fbar` (2.0e-33 against 1e-37) and by `--vs`, not by `--bar`
   (3.1e-32 against 1e-29).
5. **The defect's origin is not identified.** In `eqs.rs` a double D gives exact n2, n3 and c3 = n3·n2 in double-double;
   only 1/(n + n2) (line 260) and 1/n3 (line 297) are rounded. My emulation of line 260 moves the centre block by under
   1e-35. The old state's interior needs about 4e-34 relative in c3, which this cannot give. Either the solver's `T::P`
   arithmetic is not exact on these constants, or its D at the solve differed from the file's. I cannot build the solver.

## Commits (`git log bb1c595f6..HEAD`; patches in `~/out1328res/patches/`)

```
4a1f0ea8b notes: add RT_RESIDUAL_HP, the RT states' residual in 45 digits
b39998827 rt_shoot_check_hp: add --fbar for the segments from xi 0.5 on
f4d4eb2ca rt_shoot_check_hp: add --compare_eqs, set the bar, document the options
f49737409 rt_shoot_check_hp: report the Nyquist amplitude, dconst as the largest rounding error
3d8f1da8a rt_shoot_check_hp: add --only, --vs, the dconst mutation
4d19ed668 rt_shoot_check_hp: probe the centre's matrix on zero fields, add --vary
aa89f90a4 rt_shoot_check_hp: add the 45-digit residual of the RT shooting states
```

## Commands, exit codes, decisive lines

Script `S = solver/rt/rt_shoot_check_hp.py`; states in `~/in1328/in1328/`; logs in the raw folder. Final runs were made with
the script at b39998827 (`final.version`), 4 processes, `--ends=1`.

| command | exit | decisive line |
|---|---|---|
| `S --compare_eqs=1` | 0 | Eq. (5) here against rt_shoot_check.py's, 5 settings, 50 points: largest difference 1.4e-14 |
| `S d40_new.rts --ends=1` (112 s) | 0 | largest 1.1e-32; constraint 9.4e-17, Ω₅ 1.7e-16; from ξ 0.5 on 1.4e-39 |
| `S d40_old.rts --ends=1 --vs=d40_new.json` (126 s) | 1 | largest ratio 3.0e5; 10 blocks above 10 times; largest 1.1e-30 |
| `S d40_old.rts --ends=1` | 1 | largest 1.1e-30 passes `--bar`; from ξ 0.5 on 2.2e-34 fails `--fbar` |
| `S s1_d4_M48.rts --ends=1` (237 s) | 0 | largest 3.3e-43; constraint 5.1e-13, Ω₅ 9.0e-14 |
| `S s2_d8_M48.rts --ends=1` (209 s) | 0 | largest 3.5e-39; constraint 1.2e-13, Ω₅ 3.3e-14 |
| `S s1_d3003_M48.rts --ends=1` (612 s) | 0 | largest 3.5e-30; constraint 2.2e-3, Ω₅ 8.6e-6; from ξ 0.5 on 5.1e-39 |
| `--vary=1` on d40_new, d40_old, D 4, D 8 (ends and segments) | 0 or 1 | values differ by at most 2.8e-54 |
| `--vary=1`, D 3.003 segments (1213 s) and, at 384 bits, ends | 0 | 5.8e-54 and 1.2e-63 |
| `--mutate=o1`, `o2`, `o3`, `o4` on d40_new (segments 4 to 5) | 1, 1, 1, 1 | 4.1e-6, 7.3e-5, 6.5e-4, 1.9e-5 |
| `--mutate=end --ends=1` (centre, cone) | 1 | 1.3e-6 |
| `--mutate=dconst --ends=1` (full run, 102 s) | 1 | largest 3.1e-32; from ξ 0.5 on 2.0e-33 |
| the same with `--fbar=1` | 0 | by `--bar` alone it passes |
| the same with `--fbar=1 --vs=d40_new.json` | 1 | ratio 5.4e6, 2 blocks |

Lint, from the root: `wrap_prose.py --since bb1c595f6` 0, `proof_status_lint.py` 0, `check_links.py` 0, `make_doc_index.py
check` 0 (after `write`, which added the note and one count), `solver/proof/check_la_sites.py` 0, `check_csv_makers.py` 0
(no CSV added).

Earlier versions of the script (in `old_try/` and `mut_*.log`): the first centre solver probed on the fields and failed
("singular matrix") at D 3.003 because it subtracted numbers of the series' size; the fix is in 4d19ed668. Arb balls grew
to 9e-27 over a step, so the integrator keeps midpoints.

## Forecast scored (`forecast.md`)

Block mismatches were forecast 3 to 13 digits too large at D 4, D 3.003 and D 8; right at D 40. The constraint and Ω₅ were
right at D 4, wrong at D 8 (forecast 1e-6, actual 1e-13) and at D 3.003. The "35% chance old does not stand out from the
bar" case is what happened. Times were right except D 3.003 (612 s against 3 to 5 minutes).

## What is not done

* The cone's 1/(D − 3) rounding (line 297) is not emulated; the W-variable files (`vars W`) are refused.
* Only M 32 meets 3 minutes: M 48 takes 209 to 612 s on 4 processes.
* I did not run `eqs.rs`. The gap in RT_SHOOT_REVIEW ("nothing runs eqs.rs against the symbolic equations") is closed at
  the level of its output: states it produced hold Eq. (5) to 1e-43 at D 4. The code itself, and `dims` at a D whose low
  part is not 0, are untested.
* The absolute bar cannot hold every state: the defect-size separation needs `--vs` or the post-hoc `--fbar`.
* Not pushed; the raw folder must be copied by t5 (no `make_index.py` in the raw clone's root, so no INDEX update).

## Anything wrong in the notes

* The task text says the defect rounded D − 3 and (D − 3)(D − 2) "at a D that float64 does not hold exactly". The two
  `d40` files carry `D 40.020065 0.0`: a double, for which both are exact in double-double. Either the files do not carry
  the D that was solved, or the rounding is elsewhere (verdict 5).
* RT_FORMULATION 17.5 gives the first solution's constraint at D 3.003, M 48 as 1.0e-4; the state `s1_d3003_M48.rts` has
  2.2e-3 (it may be another state).
* I did not check the float64 numbers of 17.1 (9.8e-12 at D 4). Mine for Ω₅ (9.0e-14) and the constraint (5.1e-13) agree
  with 17.1 and the 17.2 table.

## Proposed findings row (status: numerical evidence; 389 characters)

RT shooting states checked in 192-bit arithmetic against Eq. (5) of arXiv:2611.07007: largest block mismatch 3e-43 (D 4),
4e-39 (D 8), 1e-32 (D 40, constants exact), 4e-30 (D 3.003). The D 40 state made with rounded constants misses by 1e-30:
100 times its twin's centre block, 3e5 times far from the centre, yet below a bar fixed from the others. Only a comparison
with its twin finds it.

## Proposed issue comment (#1328)

The independent residual is in: `solver/rt/rt_shoot_check_hp.py`, 192-bit python-flint, Eq. (5) typed from the paper,
notes/RT_RESIDUAL_HP.md (branch `wip/i1328-residual`). On the five states, largest block mismatch: D 4 3.3e-43, D 8
3.5e-39, D 3.003 3.5e-30, `d40_new` 1.1e-32, `d40_old` 1.1e-30. The bar I fixed from the other four (1e-29) does **not**
fail `d40_old`: D 3.003's floor sets it. Against `d40_new` every block of `d40_old` is 92 to 3e5 times larger, so the
defect is visible by comparison, and from ξ 0.5 on by a bar of 1e-37 (chosen after seeing it). I could not tell which
constant of `eqs.rs` did it: D − 3 and (D − 3)(D − 2) are exact in double-double for a double D, as these files hold.
Please say what D the old solve was given. 112 s at M 32 on 4 processes. Raw output: `I1328-resid-sprite/`.
