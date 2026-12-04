# I1157-win2: the octo-double mode matrix at M 48 and its LU on the D 55 state, its checks, their costs and #542's Beyn residues at the three controls

Machine: win2 (Intel Core Ultra 7 265K, 20 cores, Windows; 15 threads at below-normal priority beside #1098's job).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1157

State: `I238-macm3/D55/hp_data_after/modecount_state_D55.0351_M48_kf23.npz` (D 55.0351, M 48, kf 23, L 1153).
hp: branch `wip/i1157-mode-octo` (the commit is the first line of each log), multishoot 5.3.1 (5.3.2 from d8bbaad8),
multisolver 0.3.1, multidouble 6.4.0.

- `mode_o_check_agree.log`: `hp/mode_o_check.py --only agree` on the release build of multishoot 5.3.1 (agree passes;
  its JSON was lost to a serialization error since fixed). Each octo-double build took 748-987 s, 650-900 s of it on
  one core: rayon's default split left the run of centre-block columns to one thread.
- `mode_o_check_all_released_partial.log`: the full check on the same build, stopped by hand during the curve check
  for the rerun on the build below.
- `*_cols*`: the build against multishoot `perf/column-tasks` (52ccf5f, one rayon task per column), whose results are
  bit-identical (`bits_cols_*.log`: `hp/highm_check.py` ref, scaled and jets against the stored references, with the
  jets control). Each octo-double build takes about 150 s.
  - `mode_o_check_agree_cols.log`, `mode_o_check_agree.json`: agree on that build.
  - `mode_o_check_all_cols.log`, `mode_o_check_conjugate_control.json`: the full check whose solve control, the LU at
    the conjugate rate, did not fire.
  - `mode_o_check_all_cols2.log`, `mode_o_check_backward_error.json`: the same with the LU of the matrix built with the
    tangents swapped as the control, which did not fire either. The solve was gated on the backward error
    max |M x - b| / (max |M| max |x| n), which cannot see an error along the directions that M nearly annihilates:
    they dominate x (max |x| 3.7e27 for max |b| 3.5), and both wrong solutions left about 1e-15.
  - `mode_o_check_all_cols3.log`, `mode_o_check.json`: the full check with the solve gated on max |M x - b| / max |b|
    (at most 1e-90; the control more than 1e-6).
- `bits_*.log`: the same bit-identity checks on the release build of multishoot 5.3.1 (hp's bump to 5.3.1).
- `cores_released_agree_control.log`, `cores_cols_agree.log`: cores in use every 10 s (`process CPU seconds / 10`)
  during the release build's agree control build (two samplers interleaved, 1.0 core from 04:33 to 04:48 UTC) and
  during the patched build's agree (about 14.7 cores throughout).
- `bits532_*.log`: the same bit-identity checks after hp's bump to multishoot 5.3.2 (d8bbaad8; 5.3.2 is the release of
  `perf/column-tasks`): ref 72 of 72 and jets 28 of 28 outputs bit-identical, scaled passes; the jets control
  (`--mutate=kappa`) differs in 28 of 28 and the scaled control fires.
- `beyn_o_planted.log`, `beyn_o_planted.json`, `beyn_o_planted_nodes.npz`: `hp/beyn_o_planted.py`, #542's planted
  pre-check in octo-double. The pencil is S0 = S(1.7) with column 988 replaced by tau y, so its one zero is tau = 0 with
  residue r e_988, r = -2.275e-4. 67 nodes on |tau - 0.3| = 1 and on |tau - 3| = 1 (34 of each solved, the rest their
  conjugates), weights matched to the moments at the rounded nodes. max |S^-1 b| over the nodes 3.9e24. The sum's floor
  is 1.4e-82 of |r| with the octo-double solves, and 6.7e16 of |r| with the double-double solves and 5.9e11 with the
  trapezoid weights (controls, which fail #542's 1e-12 as they must). 225 s.
- `beyn_o_phys.*`, `beyn_o_gauge.*`, `beyn_o_zero.*`: `hp/beyn_o_controls.py` (53ea659c), #542's Beyn residue at its
  three controls on the D 55 state: 67 nodes on |lam - c| = 0.2 (phys, c = 2.04768412771239; gauge, c = 1 + <c1> =
  0.8903164674) and 0.1 (zero, c = 0), 34 solved (`beyn_o_NAME_nodes/`: octo- and double-double solutions for two
  probes), the residue in `beyn_o_NAME_x.npz`, the record in `beyn_o_NAME.json`; about 89 min each.

  | | phys | gauge | zero |
  |---|---|---|---|
  | lam* | 2.04768412771209 | 0.89031646753511 | -4.99e-9 |
  | probes, 1 - abs cos (gate 1e-6) | 4.1e-96 | 5.8e-53 | 1.7e-51 |
  | sigma_true, Ruiz-scaled (gate 1e-18) | 6.2e-36 | 1.1e-28 | 1.1e-28 |
  | 1 - abs cos(x, d/dtheta z) (gate 1e-6) | | | 0.998: FAIL |
  | m1, m2, k* (Ruiz-scaled) | 0.038, 1.3e-3, 1 | 0.78, 2.2e-3, 23 | 0.98, 2.2e-4, 23 |
  | r(40), r(64) | 3.4e-10, 9.0e-12 | 3.7e-9, 6.3e-11 | 1.9e-8, 3.9e-10 |
  | trapezoid control, probes and lam* off | 6.8e-4, 1.2e-3: fires | 1.3e-9, 1.2e-6: does not fire | 1.7e-16, 4.4e-9: does not fire |
  | 1/N and double-double controls | fire | fire | fire |
  | exit | 0 | 1 | 1 |

  The trapezoid control leaks about 1e-17 of max |S^-1 b| (7e24 to 8e25), under #542's gates wherever the residue is
  large (6.8e13 at gauge, 3.8e16 at zero; 5.1e10 at phys). At zero the residue is a rank-one null vector at lam* =
  -5e-9 but lies 98% on the weak ladder of p1 (k* 23), nearly orthogonal to d/dtheta z (m1 3e-19 in #542).
- `diag/`: `hp/beyn_o_dtheta.py` (a15db7dc; `diag/dtheta_null.py` is the copy that ran, the same but for its usage
  line and one wrapped line), whether d/dtheta z is a null vector of the octo-double S(0): |S(0) y| / |y| Ruiz-scaled
  3.3e-12 for d/dtheta z and 2.7e-11 for the 0 control's residue x, S(0) d/dtheta z in the rows of blocks 20-23, and
  1 - abs cos(x, d/dtheta z) 0.49 Ruiz-scaled with p1's harmonics 14..23 removed from both; 3 min. The findings are in
  notes/OCTO_DOUBLE.md 7 (e64fdb54).
