# Report: close the circle |x| = 12, sector 12 and sector 13 (#363), 2026-12-23

Start 07:46 UTC (`start.txt`), walks stopped 15:28, report written 15:38. Everything here is *numerical evidence*.

## Verdict

**The circle was not closed.** Sector 12 reached arg x = -1.41704 (of -1.178) and sector 13, run backwards from sector 14,
reached -1.31709 on the circle, which is 0.139 rad past its own end (it passed -1.178 on a detour at |x| = 12.39). The two
fronts are 0.0999 rad apart. **Junction 12|13 was not run** (not passed). 13|14 holds by construction (seed). The winding of
F_3/A and F_-3/A is **not measured**. With the 0.0999 rad bridged by the principal phase step (and a Hermite interpolant
from the stored du/dx at the two fronts, which agrees with it) both windings read **+1**, not the forecast 0. That is a reading
of an open loop, not a result: the gap is not walked, and the radii at the two fronts differ (0.2 and 0.22041).

| Quantity | Value |
|---|---|
| Sector 12 forward, new accepted points / failed steps | 115 / 35, arg -1.54632 to -1.41704 (0.129 rad) |
| Sector 13 backward, accepted / failed | 162 / 35, arg -0.78540 to -1.31709 (0.532 rad), 49 points off the circle (radius 12.05 to 12.39) |
| Gap left | 0.0999 rad (1.2 in x) |
| Cost per radian, sector 12, last stretch (arg -1.4272 to -1.4170, cap and `--par2` on) | 21 points of 124 s at dx 0.0062: 3.1e5 s/rad (85 h/rad) |
| Cost per radian, sector 13, last stretch (-1.2514 to -1.3171, includes the return from the detour) | 33 points of 58 s at dx 0.032: 3.9e4 s/rad (11 h/rad); 6 h/rad between obstructions |
| Winding, F_3/A and F_-3/A, gap bridged by the principal step | +1.000000 each; steps of the walked part at most 0.097 rad, the gap's 0.097 (F_3) and 0.638 (F_-3) |

Closing needs about 66 h at sector 12's late pace, or sector 13's walk past three more obstructions like the three it hit.

## Branch wip/i363-close12 (base ae6bf8329), commits, oldest first

```
6e0cae55 complex_amp_winding: count the turns of F_3/A and F_-3/A on the circle
a2def074 complex_amp_sector: add go --r1const, one matching radius per sector
d881c4cd complex_amp_sector: add go --endarg, a run that ends at a given angle
0410e9ad complex_amp_sector: add r1ramp, a record at another matching radius
723fa248 complex_amp_sector: add go --cap for the weak-direction Newton step
2f5e7f8a complex_amp_winding: add a path mode for backward and detour walks
08339861 complex_amp_sector: add go --detourarc, the length of a resumed detour
7f704603 complex_amp_sing: add PAR2, the two lateral sums on two processes
75e4eb32 complex_amp_winding: add :sort for a sector walked backwards
93073c34 complex_amp_sector: update the circle tables, sectors 12 and 13
```
Patches: `~/out363t/patches/` (10). Raw data: commits in the clone `~/raw363t` (folder `I363-close12-sprite/`, local commits on
top of b3c2631; patches in `~/out363t/rawpatches/`). I did not regenerate its INDEX.md (a sparse clone would write a 4-folder
index over the full one); run `make_index.py` on a full clone.

Why each code change (all default off, so the base's runs reproduce):

- `go --r1const=R`: `r1_of(x)` is a 4-digit staircase in Re x. Each step of 9e-5 (at 0.9 r1) moves F_-3 by about 4e-4 and the stored
  du/dx does not carry it, so the Hermite guess is off by 1e-3 and steps over 0.012 fail the guard (jump 3e-3). Sector 13 with
  `0.9 r1_of(x)` ran at dx 0.005 to 0.009 (49 accepted points and 8 failed steps, -0.7854 to -0.8234, 53 min; kept in `stair_attempt/`). With one radius
  (0.22041, sector 14's last) the guess error is 1e-7 at dx 0.05 and a point takes 30 to 50 s.
- `go --cap=C`: the weak-direction cap of the Newton step. At sector 12, arg -1.46, C = 1e-5 finds the same root as 0.3 to
  7e-11 (F_-3) in 5 iterations and 90 s, against 14 and 416 s (`controls/captest_*.log`). I did not find why the weak step of the
  first iterations is 1e-3 to 1e-4 when the guess is 1e-8 from the root; the cap works around it.
- `complex_amp_sing.PAR2` / `go --par2`: the two lateral sums of an evaluation on two processes (fork). F and the Jacobian are
  bit for bit the serial ones (`controls/partest.log`: identical True True True) and 1.75 times faster (fj 10.4 to 5.8 s, f 7.1 to 4.3 s).
- `go --endarg`, `--detourarc`: a backward run can stop at a given angle; a run resumed off the circle started its detour's arc
  leg (0.15 rad) again at every resume, so the detour of a loop with `--tmax=1000` never ended (sector 13 at radius 12.39).
- `r1ramp`: a record at another radius by a ramp of r1 at fixed x (for the junction with different radii; it was not needed).
- `complex_amp_winding.py`: the winding of F_+-3/A by the sum of phase steps, the upper half by the mirror, a path mode for walks
  run backwards or off the circle, a selftest with a planted winding.

## Commands, exit codes, decisive lines

| Command (from solver/inner_stokes unless noted) | Exit | Decisive line |
|---|---|---|
| `join 12 16 ctrl --sectors=8,9,10,11,12,14,15 --mirror=2 --wrap=sector_0` on the unchanged records | 0 | `cmp` of the three tables against base's `data/complex_amp_sector_*.csv`: identical, identical, identical |
| the same without the mirror (`nomut.log`) | 0 | 8\|9 6.5e-12, 15\|0 5.3e-10 ok |
| the same with `--mutate=swap` (`swap.log`) | 1 | `junction 8\|9: F_+-3 2.39: FAIL` |
| `go 12 16 12 FILE --maxpoints=5 --goal=1e-7 --dxmax=0.03 --dx0=0.0125 --tmax=1800` (pilot, sector 12) | 1 (limit) | 5 points to -1.5367 in 601 s; 85 to 162 s a point |
| `go 12 16 13 FILE --rev --seed=14 --r1scale=0.9 --maxpoints=5 --goal=1e-7 ...` (first pilot, killed by me after 3 points) | - | the step fell 0.0125, 0.005, 0.002: my mistake, `--goal=1e-7` was for sector 12 only |
| `go 12 16 13 FILE --rev --r1scale=0.9 --maxpoints=5 --dx0=0.0125` (pilot, default goal) | 1 (limit) | 13 to 65 s a point, no switch; step 0.0125 to 0.0012 (the staircase) |
| `loop2.sh 12 ... --r1const=0.2 --cap=1e-5 --par2 --band=0.012 --goal=1e-6 --dxmax=0.012..0.015` (many passes) | 1 each | `stop` when two failed steps in a row, never reached |
| `loop2.sh 13 ... --rev --r1const=0.22041 --cap=1e-5 --par2 --dxmax=0.03..0.1` (many passes) | 1 each, then 3 (two failed in a row at -1.2765) | `sector 13: two failed steps in a row` |
| `complex_amp_restart.py s13 --failed=-1` and `--failed=-2` (the two failed steps at arg -1.27646) | 1, 1 | bands clear at the predicted point, first correction 1.16 and 1.19, sv 8.1e5 and 0.28: the guess was not across a band; the contour `(0.9,-0.15,1.02,0)` chosen before the tuning has another root ("the root would move by nan") |
| `join 12 16 jfinal --sectors=8,...,15 --mirror=2 --wrap=sector_0` | 1 | `junction 12\|13: \|dx\|/R 0.0999: arc end is not at the next sector's angle`; 510 points, 107 resolved with the mirror, sup \|G\| resolved 5.30 (68 allowed) |
| `complex_amp_winding.py path <8..11:sort> 12:sort 13:off:rev 14:sort 15:sort` | 1 | winding +1.000000, +1.000000; largest step 0.638 (the gap); the mirror closes to 2.5e-14 at -R and 4.8e-10 at R |
| the same with `--plant=1` | 1 | `found`: +2.000000 against +2.000000 expected, F_-3 +1.000000 against +1.000000 |
| the same with `--mutate=gap` / `--mutate=noswap` | 1 / 1 | gap 0.41 rad; the mirror closes to 2.0 |
| `complex_amp_winding.py selftest` (made-up u_3 = e^{2i phi}(1+0.3e^{i(phi+0.7)})) | 0 | 2, 2 found; with plant 3, 2 found; `--mutate=gap` 1, `--mutate=noswap` 1 |
| `r1ramp s15 75 0.24696 --steps=3` / `--mutate=nostep` to 0.12 | 0 / 1 | F_+-3 differ by 1.66e-6 (r1test's 1.7e-6 at this point); `the ramp stopped at r1 0.274400 of 0.12` |
| `wrap_prose.py --since ae6bf8329`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check` (after `write`), `check_la_sites.py` (solver/proof), `check_csv_makers.py` | 0 each | e.g. `check: pass`, `0 of 164 files gained prose lines` |

Controls that could fail and did: the swap (1), the winding's gap and noswap (1, 1), the nostep ramp (1). The plain join of the
final files also exits 1 (junction 12|13), so the swap control there does not discriminate; the base-file pair (0 against 1) does.
`check_numbers.py --selftest` was not run: I changed no quoted number.

## What went wrong, in the order it happened

1. The step. `--goal=1e-7`, `--dxmax=0.03` take sector 12 at 0.02 to 0.03 for a while, then fail at 0.015 to 0.03; a failed step
   cost 55 to 1182 s. Points cost 100 to 700 s with the default Newton cap, 60 to 140 s with 1e-5.
2. Sector 13, goal 2e-5: the staircase of r1_of (above). Sector 14's own steps (0.015 to 0.064, guess error 1e-4 to 8e-4)
   probably ran with a goal near 1e-3 and met the same staircase; 7.13 does not say.
3. Three obstructions on sector 13 where no contour of the family qualifies (at -1.1692: 134 of 66164 candidates tried in 402 s): arg -1.1692
   (contour 0.9 to 0.85, detour out to |x| 12.39, back at -1.2514 to a contour `(0.9, 0.05, 1, 0)`), -1.2765 (a contour
   chosen before the tuning has another root, then three failed halvings and a detour), -1.3171 (the contour search was still
   running when I stopped it, `stop_lower` at -1.31959). Each costs 40 to 60 min with the detour.
4. A hang: with the default band 0.015 the contour search at -1.3096 (and later at -1.3196) ran 9+ minutes with NaN in the cell
   integration (`complex_amp_cells`, overflow in Q); `--band=0.012` passed -1.3096. The cell integration has no time limit.
5. Sector 12's first contour switch is at -1.4234, `(0.7,-0.35,1.2,0)` to `(0.7,-0.4,1.2,0)` (479 s). Sector 13's are at -1.1692
   (`(0.9,0,1,0)` to `(0.85,0,1,0)`) and on the way back at -1.2514 (to `(0.9,0.05,1,0)`).

## Not done

- Junction 12|13 (independent, bar 1e-6 in F_+-3): not run. The radius solve at the junction: not run (`r1ramp` is ready).
- The walk of sector 12 to -1.178 and of sector 13 to an on-circle record at -1.178 (it passed on the detour).
- Winding of the closed circle. `twocont` for sector 12: not run.
- The tables `data/complex_amp_sector_*.csv` now hold 510 lower-half points (33, 33, 33, 34 for sectors 8 to 11, 125 for 12, 113 for
  13, 104 for 14, 35 for 15) and as many mirrored. Resolved to 10 %: 100 (was 90), 107 with the mirror (was 97). Sup |S_1| and its
  angle are unchanged; sup |G| resolved is 5.30 (was 2.74).

## Wrong or to be said in the notes

- 7.13 puts the stop of sector 12 down to the step length. It is also the Newton cost: at arg -1.42 a point needs 0.005 to 0.015
  in x and 124 s even with the cap, 85 h per radian; steps over 0.015 fail there ("damping below 1/64") whatever the goal. I did not find the cause.
- 7.13 and the task say `--dxmax` 0.03 for sector 12: steps over 0.015 fail at arg -1.42 to -1.48.
- AGENTS.md: "a failed step costs up to 10 minutes": 1182 s seen. The loop's `--tmax=1000` also restarts a detour (fixed by `--detourarc`).
- `r1_of` as a staircase is a floor on the predictor (2.7e-4 in F_-3 per step of r1) where Re x is above 4; any walk with
  `--r1scale` and steps over 0.01 meets it. 7.13's "r1 is a free choice only for Re x > 7" was for F at fixed x; for walks the
  staircase matters as much.
- The cell integration's NaN hang (point 4) is not in a note.

## Proposed text for 7.13 (at most 25 lines)

> **Update (2026-12-23, #363, branch wip/i363-close12).** The circle is still open: sector 12 reaches -1.41704 (of -1.178),
> sector 13, run backwards from sector 14, reaches -1.31709 on the circle (it passed -1.178 on a detour), 0.0999 rad of gap.
> Junction 12|13 is *not run*; 13|14 is by construction. *Numerical evidence* only.
>
> - Sector 13 with 0.9 r1_of(x) cannot take steps over 0.009: r1_of is a staircase in Re x (steps of 9e-5 at 0.9 r1), each moves
>   F_-3 by about 4e-4, the stored du/dx does not carry it, and the guess is off by 1e-3. With one radius (0.22041, sector 14's
>   last; `go --r1const`) the guess error is 1e-7 at dx 0.05 and a point takes 30 to 50 s.
> - The Newton step along the weak direction (cap 0.3) wanders: at arg -1.46 cap 1e-5 gives the same root to 7e-11 in 5
>   iterations against 14 (`go --cap`). The two lateral sums on two processes give 1.75 times, bit for bit (`--par2`).
> - Sector 12 at Re x 1.2 to 1.8 needs steps of 0.005 to 0.015, 124 s a point: 85 h per radian.
>   Contour switch at -1.4234.
> - Sector 13 meets three places where no contour of the family qualifies (-1.1692, -1.2765, -1.3171); each costs a detour
>   (about 1 h). Contours: (0.9,0,1,0) to (0.85,0,1,0) at -1.1692, (0.9,0.05,1,0) from -1.2514.
> - Winding of F_+-3/A, the open gap bridged by its principal phase step (+0.097, +0.638 rad): +1 for both, not the 0 forecast.
>   This is a reading of an open loop. Controls: planted e^{i phi} found (+2), made-up winding 2 found, gap and missing swap fail.

## Proposed findings row (at most 400 characters)

`#363 | circle |x|=12 | open: sector 12 to arg -1.417, sector 13 (backwards, r1 0.22041) to -1.317, gap 0.0999 rad, junction 12|13 not run | winding of F_+-3/A over the open loop +1 (gap bridged by the principal step), forecast 0 | numerical evidence | 0.9 r1_of staircase caps the step at 0.009; Newton cap 1e-5 and two processes cut a point 4.6 and 1.75 times`

## Proposed issue comment

Sector 12 and sector 13 of |x| = 12 are not closed. Sector 12 reached arg -1.41704 (115 new points, 85 h per radian at the
end), sector 13, run backwards from sector 14 at r1 0.22041, reached -1.31709 on the circle; 0.0999 rad is open and junction
12|13 was not run. 13|14 is by construction.

What I changed, all optional flags: `--r1const` (the staircase of r1_of(x) held sector 13 to steps of 0.009), `--cap` (the weak
Newton step wanders: same root, 14 to 5 iterations), `--par2` (two lateral sums on two processes, bit for bit, 1.75 times),
`--detourarc`, `--endarg`, `r1ramp`, and `complex_amp_winding.py`. Three places on sector 13 (-1.1692, -1.2765, -1.3171) have
no contour of the family with a clear band; each took a detour of about an hour. Sector 14's walk probably met the same
staircase.

Winding of F_3/A and F_-3/A with the gap bridged by the principal phase step: +1 for both (phase steps +0.097 and +0.638 rad over
the gap, the walked part's at most 0.097), against the forecast 0. This is the reading of an open loop with different radii at the
two fronts. Controls: the unchanged records reproduce the three tables bit for bit, `join --mutate=swap` exits 1, a planted
e^{i phi} is found, a gap or a missing swap makes the winding run exit 1. Data: raw-data folder `I363-close12-sprite/`.
