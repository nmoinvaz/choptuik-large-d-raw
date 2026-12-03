# I1107-dh610: form S at negative n (#1107), the runs on dh610

Machine: dh610 (Fedora 45, i7-12700), at most 4 threads at nice 10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1107

The scripts are in `hp/i1107/` of the branch `wip/i1107-negn` of choptuik-large-d; each CSV row names the commit it
ran on. The Mac's runs, the step 1 checks and the bars are in `I1107-mac/`.

## step2/

`planted3.csv` (bars 1-2 at 87554a0d, the code of record; logs and records in `planted3/`, script `run_planted.sh`):
Bratu's fold and the pole control on both paths of `negn_cont.py planted`: `arc` (arclength from lam = 1) and `fix`
(fixed-e march, then an arclength turn after a de_min stop; the path of the n < 0 march). Each is also judged by the
other's criteria, which must FAIL (exit 1).

| problem | path | kind | abs err e* | alpha | own criteria | other's |
|---|---|---|---|---|---|---|
| bratu | arc | fold | 3.8e-08 | 0.488 | PASS 0 | FAIL 1 |
| bratu | fix | fold | 9.1e-14 | 0.4998 | PASS 0 | FAIL 1 |
| pole | arc | pole | 0 | -1.000 | PASS 0 | FAIL 1 |
| pole | fix | pole | 1.4e-13 | -1.000 | PASS 0 | FAIL 1 |

Earlier runs, kept for the record: `planted.csv` and `planted/` (cfc675f5 and d5b584c0, the arclength path only, same
numbers at both); `planted3.old2/` (00f6ed98) and `planted3.old1/` (db99e165), where the pole on the arclength path
FAILED its own criteria: after 88a6fad4 the corrector refreshed its Jacobian at the residual floor, the step control
shrank ds, and the run stalled at |Delta| 6e5-9e5 within 300 steps. Fixed at 3a32caf1 (no refresh at the floor);
the pole on the fixed-e path then needed 87554a0d (judged with the march's points).

`hp16j11/`, `hp16j9/` (script `run_hp16.sh`, code b9b5f610): Newton at fixed e from hp's stored states, D 67.77 to
173.5, M 16, jP 11 and 9, x_m 0.6875, kc 260, ks 200; `hp.jsonl` has one `hp_done` record per D and `pts/` the states.
`bar3b_hp16j11.csv`, `bar3b_hp16j9.csv`: bar 3b, Delta against hp's `delta_all.csv` interpolated in e
(`negn_poscheck.py --tag hp`). All 10 points judged: max |diff| 4.9e-11 (jP 11) and 3.4e-11 (jP 9), bar 1e-9, PASS
(exit 0). Control `--mutate 1e-8`: max 1.0e-8, FAIL (exit 1). The differences are the truncation in M and jP against
hp's M >= 48, not error bars. The `.old1`/`.old2` folders are attempts at x_m 0.46875 (the horizon series diverges
from D 68 on) and with the save threshold of the first code.

`march16j11/`, `march16j9/` (script `run_pos16.sh`): the e > 0 arclength marches of amendment 2, stopped: the corrector
failed at steps above about 2e-4 in e.

## step3/

`run_neg16.sh` (code a2595fc7, unit `i1107-neg16`): for M 16 at jP 11 and jP 9, 2 processes each, the seed from hp's
states, the jump to e = −1/124, the fixed-e march to −0.03 (`fix1`), bar 4's solves at −0.02, −0.025, −0.03, bar 5's
control, and the march on to −0.065 with the turn (`fix2`). Logs `neg16j11.log`, `neg16j9.log`; records and states in
`neg16j11/`, `neg16j9/`.

- jP 9's `fix1` ended at its point 4 (e −0.01384): the next predicted start overflowed the residual, the Jacobian's
  workers raised, and the march stopped instead of halving its step (fixed in d90708a0). Its `at` solves failed the same
  way from that point (exit 1). Its `fix2` continues from point 4.
- The probes in `I1107-mac/README.md` (step3) show that from n = −124 to n = −72 the solutions form a family of 12
  dimensions in double-double, along which Δ moves freely. These marches' Δ is therefore set by their predictor, and
  they are not runs of record for bars 4–6.

### step3/pin/: Δ pinned to #1098's series across the family (`hp/i1107/negn_pin.py`, amendments 4 and 5)

Δ on this stretch is #1098's series (`real_D16x.json`, a_0 … a_13 in e), an input: nothing here is a result about Δ.
The outputs are where Δ becomes visible and the states there. Each pinned solve is a row of a CSV (n, rDF, rD, max|F|,
the pinned Δ). `checkA/` holds the e > 0 solve (D 125, from `step2/hp16j11`) and `checkB/` the jP 11 family state at
n −72.3 (from `step3/neg16j11`).

`run_pin.sh` (code f6628537; jP 9 restarted by `run_pin9.sh`, 1296cd34, and `run_pin9b.sh`, 9f1092b7; units stopped
21:19 UTC): the bar on rD, read off the difference Jacobian (step 1e-8). `checks.csv`, `checks.log`, `pin16j11/pin.csv`.

| point | e | n | max\|F\| | rD | visible |
|---|---|---|---|---|---|
| checkA, Δ + 1e-8 (must pass) | 0.00813 | 123.0 | 7.0e-14 | 1.0e-5 | yes (exit 0) |
| checkB, Δ + 1e-4 (must fail) | −0.01384 | −72.3 | 2.6e-29 | 3.6e-16 | no (exit 1) |
| jP 11 pin 1 | −0.01634 | −61.2 | 4.0e-24 | 9.2e-16 | no |
| jP 11 pin 2 (rejected) | −0.01890 | −52.9 | 1.2e-19 | 4.2e-16 | no |

At n −52.9 the residual stopped above the 1e-20 acceptance while rD stayed at the Jacobian's floor: the residual sees a
selection that rD cannot resolve. jP 9 did not leave n −72.3: its linear predictor through the drifted free states
`fix1_0003` and `fix1_0004` started at max|F| 0.027 (`pin16j9.log`). `dgap.py` → `dgap.txt`: Δ − series at the start
states (+5.4e-4 jP 11 and +5.2e-4 jP 9 at n −72.3, +1.9e-4 jP 9 at −84.2), and max|F| 1.2e-4 with Δ set to the series.

`run_pin2.sh` (code f764382a, unit `i1107-pin2`, from 21:26 UTC): the bar on rDF, Δ's gain measured from the residual
(the pinned solve repeated at Δ ± 1e-8, max|F(+) − F(−)|/2e-8), visible at rDF ≥ 1e-12. `checks2.csv`, `checks2.log`.

| point | e | n | max\|F\| | rDF | rD | visible |
|---|---|---|---|---|---|---|
| checkA, Δ + 1e-8 (must pass) | 0.00813 | 123.0 | 7.0e-14 | 7.0e-6 | 1.0e-5 | yes (exit 0) |
| checkB, Δ + 1e-4 (must fail) | −0.01384 | −72.3 | 2.6e-29 | 1.5e-19 | 3.6e-16 | no (exit 1) |
| jP 11 pin 1, Δ = series | −0.01634 | −61.2 | 4.0e-24 | 1.4e-19 | 9.2e-16 | no (exit 1) |

At n −61.2 rDF is at its resolution, as at the family state: the residual of 4.0e-24 there comes from the held weak
coordinates other than Δ. The marches (`pinb`) start from one state each: jP 11 from `pin_0001` (n −61.2), jP 9 from
`start_0004` (a copy of `fix1_0004`, n −72.3); records `pin16j{11,9}/pinb.csv`, logs `pin16j{11,9}b.log`.

`run_pin3.sh` (code f764382a, τ 4e-6, amendment 6) and its sequels (amendments 7–9). **The pinned states from n −61.2 on
are roots of the ks-200 truncation only, so their rDF, max|F| and the "visible" point at n −39.76 measured the
horizon series' truncation and are withdrawn** (amendment 10's discrepancy post):
- `checks3.csv`: the gates at τ 4e-6 (checkA rDF 5.3e-4 pass, checkB 1.5e-19 fail, n −61.2 1.4e-19).
- `pin16j11/pinc.csv`: n −52.9 to −39.76; `pin16j11/pine.csv` (`--free_try`, code 9ec8ddfe): the free chord at
  n −39.76 does not move (1.3e-13), then pin_fail; `pin16j11/frat.csv` (`--free_at`, code 3ce77146): every start at
  e −0.030 to −0.045 overflows. `pin16j9/pinc.csv`, `pind.csv` (`--pin0`, `run_pin9d.sh`, stopped 01:03): jP 9.
- `dgap.txt`, `spec_*.txt` (`spec.py`), `nanstart.py`, `nanpin.txt`, `dscan.py`, `dscan2.py`: the starts' diagnostics.
- `domain.txt` (`domain.py`): starts past e −0.0258 have horizon tails 5e-2 or overflow.
- `tails_j11.txt`, `tails_j9.txt` (`tails.py`): the tails at the stored states; `ksdep_j11.txt` (`ksdep.py`): max|F|
  re-evaluated at ks 260 and 320 (7.9e-17 at n −61.2, 1.1e-9 at −46.7, 6.3e-5 at −39.76; the free state at −72.3 keeps
  2.7e-27).

`free/` (`run_free.sh`, code d66af3bd, amendment 7): stage 2's free solves at n −39.76 (`a`, `b`, `bc`, `c`, `judge2.py`
exit 1, `free.log`) and `spec2_visible.txt` (`spec2.py`: the full Jacobian's spectrum there).

`fam/` (`run_fam.sh`, amendment 10): NEG_N.md 2.7's family test at ks 320 at jP 11's free state at n −72.3
(`weakprobe4.py`, `fam_ks320.log`): every member up to ε 1e-3 re-solves to ≤ 5.8e-27, keeps it at ks 380, tails
≤ 6e-52, Δ moved by ε v_Δ; the strong control is undone. The family is the ODE problem's in double-double.

`fix320/` (`run_fix320.sh`, amendment 11): jP 11's free march continued at ks 320 from its fix1 states (n −84 to −59),
`fix3.log`, `fix3.jsonl`, then `tails.txt` and `ksdep.txt` (ks 320 and 380) of its points.
It was stopped at 02:58 UTC on 2026-12-03 on t5's word (the last line of `fix3.log`): past n −55.9 every solve's first
full Newton step jumped about 9e-3 along the family, and five retries brought the step in e down to 7.8e-5 with no
point accepted. A turn found at that step would be an artifact. Its last accepted point, `fix3_0001` (n −55.9), has
max|F| 8.8e-17 in double-double, the same at ks 320 and 380 (`ksdep.txt`; horizon tail 2.2e-37 and 4.9e-44).

`qd/` (`run_qd.sh`, and `run_qd2.sh` on the threads (a) freed; code in `code.txt`; amendment 12): the checks of the
mixed solver (`hp/i1107/negn_qd.py`: the centre side in quad-double out to x_m2 = 0.453125) and its march. `checks.txt`
has every exit code with its time, and `real_D16x.json` is #1098's series again.
- `c3/` and `c3b/`: C3, the mixed solver against the stored double-double roots at D 67.8 and D 100 (`hp16j11`), with
  x_m2 = 0.6875 (logs `c3_D67.log`, `c3ctl_D67.log`, `c3_D100.log`).
- `c5/` and `c5b/`: C5, Newton from `fix320/fix3_0001` (n −55.9) and `neg16j11/fix1_0004` (n −72.3), Δ against the
  series, and the control at the first root.
- `c4/`: C4, the Jacobian's spectrum at C5's root, and its control.
- `march/`: the march from C5's root toward e −0.065, run only if every check passes and every control fails.
- `cols/`: single Jacobian columns at both C5 starts (`negn_qd.py cols`). `*_old` (code 331ab56a, W scaled at x_c):
  the W columns are non-finite and the others finite. `*_new` (code 5b25f4fb, W scaled at x_m2): all finite.
- `old/`: the logs of C5's first run (code d4a6ab20). At n −72.3 numpy's SVD of the Jacobian did not converge, because
  the W columns overflowed; n −55.9 was stopped at 03:34 UTC before its Jacobian ended.
- `run_qd3.sh` (code `code3.txt`): the rerun with W scaled at x_m2: the column test, C5 at both starts, C5's control,
  C4 and its control, then the march with C4 at n −72.3 beside it.
  Its column test passed (all finite). C5 at n −72.3 failed: max|F| 1.8e-3 → 4.8e-6 → 2.2e-7, then no damped step
  lowered it, with Δ 1.490586, 9.0e-4 above the series (`c5_n72.log`, state `c5b/pts/`). C5 at n −55.9 took four
  Jacobians from 2.2e-3 to 1.7e-3 and was stopped at 04:43 UTC (`c5_n56.log`).
- `cols/jstep_n72_*` (code `cols/code_jstep.txt`): ten Jacobian columns at the stalled n −72.3 state with relative
  steps 1e-8, 1e-9 and 1e-10 (`.npz` holds the columns). The c0 block's error falls 100x for a 10x smaller step, so
  it is truncation-limited (2.2e-7 at 1e-8); the other blocks' are rounding-limited.
- `run_a13.sh` (code `code13.txt`, amendment 13), with the c0 block's step at 1e-11 (`--jstep_c0`):
  - `c5r/`: C5 restarted from the stalled n −72.3 state, every Jacobian kept in `c5r/jac_c5r_n72/`. FAIL: the fresh
    step lowered max|F| (2.21e-7) at no λ down to 1/64 (`c5r_n72.log`);
  - `hom72/` was to be its second run; it stopped at once, its folder not made (`old/hom72_nodir.log`), so the
    line `hom72 exit 1` that `run_a13.sh` writes to `checks.txt` is that attempt's.
- `run_b13.sh` (code `code13b.txt`): `hom72/`, the homotopy in x_m2 (stages 0.28125, 0.34375, 0.40625, 0.453125)
  from `neg16j11/fix1_0004`, with the same Jacobian (`hom72.log`).
- `run_b56.sh` (code `code13c.txt`): `hom56/`, the same homotopy from `fix320/fix3_0001` (n −55.9, `hom56.log`).
  Both homotopies stopped (`homotopy: stopped at stage 1` and `stage 0`): once family directions became visible, no
  damped step along them lowered max|F|.
- `run_a14.sh` (code `code14.txt`, amendment 14): `c5s/`, C5 with second-order corrections and every direction kept
  (`--soc 4 --tau 1e-18`) from the stalled n −72.3 state and from `fix3_0001`; both FAIL at the first step (full steps
  6.3e-2 and 0.12; `c5s_n72.log`, `c5s_n56.log`).

`pin320/` (`run_pin320.sh`, amendment 15): seeds for C5 near n −40, the double-double family with Δ pinned to #1098's
series (an input) from `fix320/fix3_0001` at ks 320 (`negn_pin.py --pin0`, Δe 2.5e-3 to e −0.0255; `pin.log`,
`pin.csv`, states `pts/pin_*`). `old1/` is a first start, stopped after 13 s because it began before amendment 15
was registered.

`qd/` continued (amendment 15): `run_c5f.sh` (code `qd/code15.txt`) waits for the seed march and, if it ended at
e_stop, runs for the seeds nearest n −39.3 and −43.6 (`qd/c5f_seeds.txt`): `homotopy --dry` (`qd/c5f/dry_*.txt`),
C5 (`qd/c5f_*.log`, bar 1.3e-6 and 3.5e-7), its control (series moved by 1e-5), and C4 with its control (`qd/c4f/`).

Amendment 15's results. The seed march (code a95fdab0) ended at e_stop, exit 0 at 07:06 UTC (`pin.csv`):

| point | n | double-double max\|F\| | n_null | Δ's gain rDF |
|---|---|---|---|---|
| `pin_0000` | −55.9 | 9.5e-23 | 12 | 2.1e-19 |
| `pin_0001` | −48.9 | 1.7e-18 | 12 | 6.7e-17 |
| `pin_0002` | −43.6 | 5.0e-16 | 10 | 2.2e-14 |
| `pin_0003` | −39.3 | 6.4e-14 | 8 | 2.6e-12 |
| `pin_0004` | −39.2 | 7.2e-14 | 8 | 2.7e-12 |

C5 (code 413f4cf5) took `pin_0003` and `pin_0002`. Their mixed max|F| (`qd/c5f/dry_*.txt`) grows from 7.8e-11 and
1.6e-12 at x_m2 = 0.25 to 0.257 and 0.0485 at 0.453125. Each solve formed one Jacobian (759 and 776 s). No fraction of
its step from 1 to 1/64, nor the full step with four corrections, lowered max|F|, and both ended with exit 1 at 07:23
(`qd/c5f_n39.log`, `qd/c5f_n43.log`, `qd/c5f/jac_c5f_*/`). The controls ran on the unchanged starts and failed (exit 1),
as any check of a state that is not a root does, so here they test nothing. C4 did not run. At this geometry the tails
are h 1.1e-9 and 3.6e-17 and o 4.4e-24 and 5.0e-28, above the bars 1e-25 and 1e-30. The probe of the step is in
`I1107-mac/step3/qd/probe/`.
