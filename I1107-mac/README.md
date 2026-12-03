# I1107-mac: form S at negative n = D - 2, the symbolic checks of step 1 and the solves toward Delta's singularity near e = -0.055

Machine: the Mac (macOS, Apple M-series laptop; at most 2 processes at nice 10). Run by t5o, a helper of the
coordinator t5, from 2026-12-02. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1107

Code: branch `wip/i1107-negn` of choptuik-large-d, scripts in `hp/i1107/`, the note `notes/NEG_N.md`. Python:
`~/venv-314/bin/python` (sympy 1.14.0, mpmath 1.3.0, numpy 2.5.4, scipy 1.18.1).

## step1/ (2026-12-02 16:05 UTC)

`negn_derive.py` from `hp/i1107/`, five symbolic checks, each with a control `--mutate=N` that must fail its check:

```
python3 negn_derive.py             # step1/negn_derive.log: 5 PASS, exit 0
python3 negn_derive.py --mutate=N  # step1/mutateN.log: check N FAIL, the others PASS, exit 1 (N = 1..5)
```

| log | 1 coupling 2n | 2 P = sqrt(n) p | 3 slow solution at n < 0 | 4 centre resonances | 5 SSH sigma | exit |
|---|---|---|---|---|---|---|
| negn_derive | PASS | PASS | PASS | PASS | PASS | 0 |
| mutate1 (kappa = n) | FAIL | PASS | PASS | PASS | PASS | 1 |
| mutate2 (a p^3 term) | PASS | FAIL | PASS | PASS | PASS | 1 |
| mutate3 (K > 0 at n < 0) | PASS | PASS | FAIL | PASS | PASS | 1 |
| mutate4 (parity broken in E4) | PASS | PASS | PASS | FAIL | PASS | 1 |
| mutate5 (g = K in sigma) | PASS | PASS | PASS | PASS | FAIL | 1 |

What they establish is in `notes/NEG_N.md` section 1.

## step2/ (2026-12-02, from 16:20 UTC)

The double-double solver `negn_dd.py`, the continuation driver `negn_cont.py` and the march `negn_march.py`, all in
`hp/i1107/`. The bars are in the amendment https://github.com/nmoinvaz/choptuik-large-d/issues/1107#issuecomment-7352052112.

`planted.csv` (bars 1-2; logs in `planted/`): Bratu's fold and the pole control `u'' + mu u = 1`, both through the same
driver and classify. Each is also judged by the other's criteria, which must FAIL (exit 1).

```
python3 negn_cont.py planted bratu                    # PASS, exit 0
python3 negn_cont.py planted pole                     # PASS, exit 0
python3 negn_cont.py planted bratu --criteria pole    # FAIL, exit 1 (the control fires)
python3 negn_cont.py planted pole --criteria bratu    # FAIL, exit 1
```

`validation_D30.csv` (bar 3; logs in `validation/`): Newton at D 30.0688 from hp's M 48 state
`hp/data/modecount_state_D30.0688_M48.npz`. M 16 ran on the Mac with the full-grid code (a6c3238d), and M 20 on dh610
with the half-grid code (9483221c). The full-grid code's residual had noise of about 1e-20 from the horizon series,
because L_k is near-singular on the even subspace, which p does not use. That noise is why M 16 stopped at 1.3e-20.

`validation_D30_jP.csv` (amendment 2; logs in `validation/`): the same Newton at M 16 with P₁ truncated to its odd
harmonics j ≤ jP (`negn_dd.py --jP`, cfc675f5), on the Mac. `diff_full_M16` is against the untruncated M 16 solve above.

```
python3 negn_dd.py state ../data/modecount_state_D30.0688_M48.npz --M 16 --kc 220 --ks 160 --xm 0.46875 --jP 9 --it 8 --procs 2
```

## step3/ (2026-12-02, from 18:30 UTC): n < 0

The series' radii (|a_k|^(−1/k) at k 120–240, M 16; `negn_march.py radius`, at hp's states for e > 0 and at the jump's
extrapolated states for e < 0), which set the matching at n < 0 (amendment 3):

| D or e | centre | horizon |
|---|---|---|
| D 30.07 | 0.66 | 0.72 |
| D 67.8 | 0.89 | 0.51 |
| D 100 | 1.07 | 0.46 |
| D 173.5 | 1.36 | 0.40 |
| e −0.01 (extrapolated state) | 0.47 | 0.73 |
| e −0.02 (extrapolated state) | 0.30 | 0.50–0.57 |

`diag124/` (`run.sh`, `run2.sh`; code in `code.txt`, `code2.txt`): the jump to e = −1/124 (n = −124) in several
variants, each seeded with hp's states (D 30 from `hp/data`, D 67.8–173.5 from raw T73, T75, T138-win2), M 16 unless
named, kc 260, ks 200, x_h 0.6875, steps of order 80. #1098's series (a₀…a₁₃) gives 1.556794379553021 at this e, with
a band of 3e-13 from its coefficient ranges.

| variant | x_m | steps | Δ | Δ − series |
|---|---|---|---|---|
| `jt3`: jP 11, the D 30 point solved (hpraw + solved start; 9ed85085) | 0.21875 | 12 | 1.556794177248565 | −2.0e-7 |
| `m16j11`: jP 11 | 0.21875 | 12 | 1.556794107618052 | −2.7e-7 |
| `m16j11xm`: jP 11 | 0.1875 | 16 | 1.556793518518031 | −8.6e-7 |
| `m16j9`: jP 9 | 0.21875 | 12 | 1.556792507687743 | −1.9e-6 |
| `m20j11`: M 20, jP 11 | 0.21875 | 12 | 1.556792964253023 | −1.4e-6 |
| `m16j11xm3125`: jP 11 (`run2.sh`; max|F| 6.2e-24, smin 2.3e-18) | 0.3125 | 12 | 1.556837186793191 | +4.3e-5 |

Each converged to max|F| ≤ 1.2e-26, and every matching condition, including the P components outside jP, holds to
1e-27. The residual on the straight line between the first two is a parabola, 1.2e-14 at the midpoint: two distinct
roots. The reading (amendment 3): at n < 0 the selection against the centre's subdominant x^(1−n) acts at x_m only
through a factor that shrinks like a power of x_m to the |n|, so in double-double the solutions at |n| = 124 form a
family about 2e-6 wide in Δ.

An earlier jump to e = −0.008 is n = −125, a centre resonance: Δ 1.557567815584167, 4.7e-5 from the series, with
exactly 16 (= M) weak directions (`res125/`, killed after its first Newton phase). The code now refuses an e within
0.1 of an odd n. `run2.sh`'s second variant (x_m 0.375) was stopped after seeding, to free the Mac for the probes
below.

`diag124/probe/` (code ffae906c; `weakprobe2.py`, `weakprobe3.py`): the Jacobian at a converged n < 0 state, by central
differences at two steps (1e-10 and 1e-8 relative to max(|z|, 1e-2)).

| state | n | s_max | 4 weak | 12 smallest, step 1e-10 | 12 smallest, step 1e-8 |
|---|---|---|---|---|---|
| `m16j11` jump (jP 11) | −124.0 | 46.8 | 6.8e-6 – 1.6e-5 | 6.7e-17, 11 × 4.0e-15 | 4.6e-19 – 1.8e-16 |
| dh610 `neg16j11` fix1 point 4 (jP 11) | −72.3 | 3.07 | 1.6e-4 – 3.7e-4 | 5.0e-17, 11 × 2.6e-16 | 7.4e-19 – 1.8e-16 |

The 12 smallest move with the difference step: they are the formula's floor, not the problem's. Along each of the 8
weakest right vectors v, max|F(z + εv)| grows as κε² with κ = 9e-4 to 2e-2 (ε 1e-8, 1e-6, 1e-4), not as sε. The
vectors lie in M_h (0.4–0.99) and the P₁ coefficients a, with Δ components of 0.02 to 0.47. The control, the two
strongest vectors (W, a), gives max|F| = 0.55–0.93 sε, linear (`m16j11.log`, `j11fix4.log`).

Family or degenerate root (`fam_j11fix4.log`, at n = −72.3): displace z by ε along v, then re-solve in the strong
subspace only (s ≥ 1e-9 s_max, the weak directions held):

| v | v_Δ | ε | max|F| after the displacement | after the chord | Δ − Δ(z) | ε v_Δ |
|---|---|---|---|---|---|---|
| v₆₀ | −0.473 | 1e-6 | 4.4e-14 | 5.8e-27 | −4.730e-7 | −4.730e-7 |
| v₆₀ | −0.473 | 1e-4 | 4.4e-10 | 7.4e-28 | −4.730e-5 | −4.730e-5 |
| v₆₀ | −0.473 | 1e-3 | 4.4e-8 | 9.6e-29 | −4.729e-4 | −4.730e-4 |
| v₅₉ | +0.189 | 1e-3 | 9.0e-9 | 1.3e-27 | +1.891e-4 | +1.891e-4 |
| v₅₈ | −0.016 | 1e-3 | 6.7e-10 | 1.1e-29 | −1.594e-5 | −1.595e-5 |
| v₀ (control) | +0.008 | 1e-3 | 2.2e-3 | 3.0e-30 | +8.8e-22 | +8.0e-6 |

Along a weak vector the chord returns to the residual floor with Δ moved by ε v_Δ: the solutions form a family of 12
dimensions (= nP for jP 11) in double-double, at least 1e-3 wide in Δ. Along the strong vector the chord undoes the
displacement. So at n = −72 the discretized problem does not determine Δ, and the marches' departure from #1098's
series (5e-4 at n = −72, the same for jP 11 and jP 9) is motion along this family, set by the predictor.

`j9fix4.log`: the jP 9 march's point at n = −72.3 (nz 59, nP 10): 10 singular values at the floor (9 × 2.6e-16 and
6.6e-17 at step 1e-10; 5.7e-18 to 2.1e-16 at 1e-8) and 6 at 1.4e-4 to 3.7e-4. The null count is nP in both
truncations.

`pinpilot/` (`pin_pilot.py`, the second pilot's; the first read three return values): `negn_pin.pinned_solve` on two
states with known behaviour, Jacobian step 1e-8.
`pilot1.log` (code 421fcdb1, diagnostics from the Jacobian at the predicted start):

| state | pinned Δ | max|F| | rD | free step's Δ part |
|---|---|---|---|---|
| e > 0, D 125, x_m 0.6875 (dh610 `step2/hp16j11`) | own Δ | 4.7e-25 | 1.0e-5 | −2.5e-18 |
| same | own Δ + 1e-8 | 7.0e-14 | 1.0e-5 | −1.000e-8 |
| n = −72.3, jP 11 march point (family) | own Δ + 1e-4 | 2.7e-29 | 9.9e-8 | −9.9e-23 |

The e > 0 rows behave as a determined point should. In the third row the family absorbs the 1e-4 (max|F| at the
floor), but rD read at the predicted start, off the family, is 1e-7, not the floor: there the null directions are not
null. From 5b24b4b1 the diagnostics come from a Jacobian at the converged state. `pilot.log` is that second pilot,
stopped after its e > 0 rows (the same numbers) when the work moved to dh610 (`I1107-dh610/step3/pin/`, amendment 4).

`ratio/` (`negn_ratio.py`, code in `code.txt`): the Domb–Sykes ratio test on #1098's coefficients (`real_D16x.json`,
copied from `I1098-mac-sing/taylor/`), the prediction of the singularity's place and type before the free march
reaches it. `ratio.txt`: e* and α from each pair of orders (k − 1, k), for the mid coefficients and for a_k ± range_k/2.
With the mid coefficients, e* moves from −0.0515 (k 4) to −0.0547 (k 13) and α from 0.75 to 0.52, both monotone in k;
the ± range sets agree with them to k 10 and scatter from k 11 on, where range_k/|a_k| is 1% (k 11) to 31% (k 13). The spread is
over fit choices, not an error bar. The planted checks: a fold (1 + e/0.055)^½ is recovered exactly
(`planted_fold.txt`, exit 0), and the same series judged against α = −1 fails (`planted_fold_as_pole.txt`, exit 1).

### step3/graphs/

- `pin_rdf.svg`: rDF (Δ's gain on the residual) and max|F| against n on the pinned marches, accepted points only, with
  the visibility bar 1e-12 and jP 11's first visible point (n −39.76) marked. Drawn on the Mac by
  `hp/i1107/plot_pin.py I1107-dh610/step3/pin -o pin_rdf.svg` from dh610's CSVs (`checks3.csv`, `pin16j11/pinc.csv`,
  `pin16j9/pind.csv`): first at code 9640248a with the CSVs of 23:25 UTC, then with x_m^(1−n) (x_m 0.21875) added and
  the CSVs of 01:10 UTC (jP 9 to n −52.9). Redrawn at 03:15 UTC on 2026-12-03 with a corrected title: from n −61.2 on, the pinned
  states are roots of the ks-200 truncation only (horizon tails 2.4e-14 to 9.5e-3, `I1107-dh610/step3/pin/tails_j11.txt`),
  so the rise of rDF and max|F| measures the truncation, and the point marked at n −39.76 is not a visible selection
  (the withdrawal is on #1107).

### step3/qd/

Amendment 12's checks of the mixed solver (`hp/i1107/negn_qd.py`: the centre series and outward Taylor steps in
quad-double, `qdarr.py`, matched at x_m2 = 0.453125) that ran on the Mac. The rest run on dh610 (`I1107-dh610/step3/qd/`).

- `c1.txt` and `c1ctl.txt` (code `code_c1.txt`, exits `c1_exits.txt`): C1, qdarr against mpmath at 90 digits. The
  worst relative error is 9.2e-62 against a bar of 1e-60, exit 0. The control `--mutate trunc` rounds every result to
  double-double: 3.6e-30, exit 1.
- `c2*.txt` (exits `c2_exits.txt`): C2, the quad-double outward steps from x_c = 0.21875 to x_m2, against the centre
  series summed at x_m2 directly (D 67.8, where its radius is 0.89) or against twelve steps (n < 0). `c2*` ran at
  2a474bf5 (`code_c2.txt`) and `c2b*` at ae34ae10 (`code_c2b.txt`), which makes a non-finite value fail the check.

  | file | state | against | relative difference | bar | exit |
  |---|---|---|---|---|---|
  | `c2_D67` | `hp16j11/hp_152051` (D 67.8) | series at x_m2, order 260 | 2.9e-63 | 1e-50 | 0 |
  | `c2ctl_D67` | the same, `--mutate qdstep` | the same | 0 (the NaNs dropped out) | 1e-50 | 0 |
  | `c2_n56` | `fix320/fix3_0001` (n −55.9) | twelve steps | 8.3e-40 | 1e-30 | 0 |
  | `c2_n72` | `neg16j11/fix1_0004` (n −72.3) | twelve steps | 3.0e-40 | 1e-30 | 0 |
  | `c2b_D67` | `hp16j11/hp_152051` | series at x_m2, order 260 | 2.9e-63 | 1e-50 | 0 |
  | `c2bctl_D67` | the same, `--mutate qdstep` | the same | inf | 1e-50 | 1 |

  The first control passed because its diverged steps (tail 1.9e20) gave NaN values, which Python's max drops. At the
  n < 0 states, which are members of the double-double family and not roots of the mixed problem, the steps' tail at
  order 100 is 1.0e-38 and 1.2e-38, from a singularity of their centre solutions near x 0.5.
- `hdry_n72.txt` and `hdry_n56.txt` (`negn_qd.py homotopy --dry --ks 320`, code 1024c348): the double-double states
  `neg16j11/fix1_0004` (n −72.3) and `fix320/fix3_0001` (n −55.9) evaluated by the mixed solver at matching points
  x_m2 = 0.25 to 0.453125, without Newton. At n −72.3 max|F| grows from 1.0e-24 at 0.25 to 1.2e-7 at 0.40625 and
  1.8e-3 at 0.453125. At n −55.9 it grows from 8.8e-17 (that state's own double-double residual) to 2.2e-3.
- `jc0_n72_1e-11.*` and `jc0_n72_1e-12.*` (`negn_qd.py cols`, code 42a5a267, `code_jstep_c0.txt`): the columns
  c0[0] and z[20] of the Jacobian at the stalled n −72.3 root (`c5b/pts/c5_n72_0000`) with steps 1e-11 and 1e-12,
  beside dh610's at larger steps (`I1107-dh610/step3/qd/cols/jstep_n72_*.npz`). The c0 column's difference error falls
  100× per 10× smaller step (truncation), 2.2e-7 at 1e-8 and about 7e-13 at 1e-11, hence `--jstep_c0 1e-11`
  (amendment 13).
- `series_err.txt` (`hp/i1107/series_err.py real_D16x.json -72.2776 -55.9056 -48.9 -43.57 -39.29`, code a95fdab0):
  #1098's series at the C5 points with its last term, the next term's estimate and the coefficient band. Amendment 15's
  bars are 3 × (last term + band): 1.3e-6 at n −39.3 and 3.5e-7 at n −43.6.
- `xh/` (`negn_qd.py homotopy --dry --ks 320`, code 18372728): amendment 15's seeds `pin320/pts/pin_0003` (n −39.3)
  and `pin_0002` (n −43.6) at x_m2 = 0.453125 with other horizon points and step counts, without Newton. max|F| does not
  change (0.257 and 0.0485); the tails do.

  | seed | x_h | outward, inward steps | tail h | tail o | tail r | file |
  |---|---|---|---|---|---|---|
  | n −39.3 | 0.6875 | 15, 15 | 1.1e-9 | 4.0e-51 | 5.3e-67 | `dry_xh_n39.txt` |
  | n −39.3 | 0.71875 | 15, 17 | 2.8e-24 | 4.0e-51 | 3.3e-85 | `dry_xh_n39.txt` |
  | n −39.3 | 0.75 | 15, 19 | 1.6e-40 | 4.0e-51 | 3.9e-88 | `dry_xh_n39.txt` |
  | n −39.3 | 0.734375 | 10, 9 | 3.4e-32 | 8.5e-38 | 8.1e-67 | `dry_geom16.txt` |
  | n −39.3 | 0.734375 | 8, 9 | 3.4e-32 | 2.5e-31 | 8.1e-67 | `dry_geom16.txt` |
  | n −43.6 | 0.734375 | 10, 9 | 1.3e-39 | 1.1e-42 | 6.0e-67 | `dry_geom16.txt` |
  | n −43.6 | 0.734375 | 8, 9 | 1.3e-39 | 6.3e-36 | 6.0e-67 | `dry_geom16.txt` |

  At C5's registered geometry (x_h 0.6875, 6 and 6 steps; dh610's `c5f/dry_n39.txt` and `dry_n43.txt`) the tails are
  h 1.1e-9 and 3.6e-17 and o 4.4e-24 and 5.0e-28, above the bars 1e-25 and 1e-30.
- `probe/` (`hp/i1107/step_probe.py`, code b000a097 in `code.txt`): C5's first Jacobian at amendment 15's seeds
  (dh610's `c5f/jac_c5f_*/jac_00.npz`). `probe.svg` is drawn by `hp/i1107/plot_probe.py`, which writes
  `hp/i1107/negn_probe.csv`; `c5_ends.svg` by `plot_c5.py` from `hp/i1107/negn_c5.csv`.
  - `lam_n39.txt`, `lam_n43.txt`: max|F| at fractions 1e-10 to 1e-2 of the Newton step at C5's cut 1e-14. At n −39.3 it
    falls as the linear model says up to 1e-9 and rises from 1e-8 on: by 2.4e-7 at 1e-7 and 2.6e-5 at 1e-6, as the
    square of the fraction. At 1e-2 the residual overflows. At n −43.6 it falls up to 1e-4 and is 447× the start at
    1e-2. So the Jacobian is right along the step, and the step is far longer than the region where the model holds.
  - `lin_*_{none,rows,both}.txt`: the linear model's residual max|J dz + F| and the step's size by block for cuts
    1e-2 to 1e-16, unscaled, rows equilibrated, or rows and columns. Unscaled, the directions with s ≥ 1e-10 s_max
    leave 55% (n −39.3) and 105% (n −43.6) of max|F|. The cut 1e-14 leaves 1.5% and 0.4%, with steps of 99% and 31%
    of M_h's size, 7.7% and 4.8% of Δ, and 7% and 45% of W.
  - `old/`: the first n −39.3 probes, made with uncommitted code that printed less; the same numbers.
