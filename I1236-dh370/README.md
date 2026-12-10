# I1236-dh370: complex-D port of hp, stage 1 criteria, pilots P1-P3 and their outputs

Machine: dh370 (Linux, 6 cores / 12 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1236
Code: branch `wip/i1236` of choptuik-large-d, worktree `~/Source/choptuik-1236`.

## Stage 1 result (2026-12-09 17:47 UTC), code `wip/i1236` ff867d933

P1 passes on F1 (`synth_b::<12>`) and on F2 (M 96 at D 3.5 and 3.25, M 160 at D 3.1). Criteria and their three revisions: `criteria.md`.

- P1a, P1b: 0 bad real rows, 0 nonzero imaginary rows, 0 unmapped rows on all four states. The 2M LU gives the M LU's bits.
- P1c: `hp/src/model.rs` has no diff against main 62116e91; the only tracked change is `pub mod model_c;` in `lib.rs`.
- P1d, P1e: the error falls by 4.000 (P1d) and 3.97-3.999 (P1e) on all four states. M 160 at D 3.1 uses h = 2e-4, 1e-4 (Revision 3).
- Controls C1-C5 fire on every state.

Files in `p1/`
- `p1_synth_o1.log`, `p1_all_o1.log`: F1 runs (`p1_all_o1.log` is the run with the Revision 2 asserts).
- `p1_dumps_o1.log`: F2 at h = 1e-3, 5e-4; panics at P1d on M 160 (the 1e-5 bound, 2.7e-5), the reason for Revision 3.
- `p1_dumps_c_o1.log`: M 160 at D 3.1 with `P1_H=2e-4`. Its labels read h=1e-3, 5e-4 (hard-coded text, fixed in ff867d933); the h used is 2e-4, 1e-4.
- `*.bin`: the three `ctx` dumps made by `hp/dump_ctx.py` (venv-1169).

Stage 3 (2026-12-10): P2a-P2d on wip/i1236 16616a20, logs `p2_all_run1..4.log`, results and controls at the end of `criteria.md`; step 4 bit checks in `bitchecks_540/`.

S7 (2026-12-10): complex-D Newton and continuation at M 32 (double-double), logs in `s7/`. `cr` fails at its 1e-25 bound (1.4e-25): the cause is the dense dd solve's forward error, not
the tangent (`s7/rhs_diag.log`). `cont` passes (`s7/run3c.log`, `s7/run3d.log`).

Floor of Newton's step against Im D (M 32, dd, Newton from the lifted real state or the series' prediction; `|F|` at the floor):

| Im D | floor \|dz\|/\|z\| | \|F\| |
|---|---|---|
| 0.01 | 3e-28 | 1.5e-30 |
| 0.03 | 1.1e-27 | 1.5e-30 |
| 0.04625 | 1.9e-27 to 5.0e-27 | 5e-31 |
| 0.0625 | 2.2e-26 to 3.9e-26 | 1e-30 |

K1 predictions (written 2026-12-10 14:55 UTC, before the build; test `model_c::tests::k1_synth`, wip/i1236 aa8f4e77): the Re a_h and Im a_h columns of `jacobian_c` against the central difference of
`residual_c`, `synth_b::<12>` lifted, n_im 0.25, h = 2^-27 and 2^-28, worst block defect.
- Clean: both below 1e-12, ratio 4.0 (3.5 to 4.5 is the rule; J1's clean ratio on the same state was 4.000), size 1e-15 to 1e-13.
- Control `CX_MUT_FACTOR_KAPPA` (ComplexKappaImag: kappa's imaginary part dropped from the factors): both above 1e-12 (the rule), size 1e-6 to 1e-2 (P2b' gave 2.5e-4 along n), flat in h (ratio 0.5 to 2), since the error is in the
  system, not the difference. If it does not fire, K1 is blind in the a_h direction and K2 (mpmath, 60 digits) is required before any result depends on a complex kappa.

S9 at M 96 (2026-12-10): `s9/m96/` holds the logs, time files and json of runs 1-8 (stored state data/lowD_states/lowDhm_D3.5000_M96.npz, 8 threads, nice 10). Results table in criteria.md ("S9 at M 96: results"). `s9/m96/failed_guard/` holds the runs stopped by the dense-path size guard.
