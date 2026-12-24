# I364-b7m3-cx-sprite: records of the label side of B7(3) over a complex parameter box (#364)

Machine: Fly sprite (x86-64 Linux, 8 cores), task t5 / b7m3-cx, 2026-12-23 and 24. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364
Branch `wip/i364-b7m3-complex`; note `proof/B7_M3_complex.md`, scripts `solver/proof/b7_M3_complex.py` and `b7_M3_complex.sh` (the commands of every record are in the script; python-flint 0.9.0, FLINT 3.6.0).

Names: `<step>_cx_<b>[...]` is a record over the box |Re|, |Im| <= b about each of A, omega/omega_inf, B3, C3 (b = 1e-9, 1.5e-9, 2e-9, 5e-7; the tube factor of each is in the record).
- `tube_cx_*`: lemma S's tube over the complex box (sums of absolute values); `tube_cx_M1_*` the same at one harmonic.
- `seg_`, `eps_`, `flow_`, `path_*_J1|U`, `peak_`, `h2_`, `h2chain_`, `inputs_`, `start_`, `region_`, `close_`: the steps of J1_close_M3 re-run with that tube; `b7cx_*`: B7's bounds on the real and complex records.
- `m1start_*`, `flow_cx_M1_*`: the planted truth at one harmonic. `points/`: the segment and the label flow at complex points of the box. `work_*`: the records under the names b7_M3.py opens.
- `done_<b>.txt`: the exit code of each step; `*.log`: its output.
- `b8/`: B8(3)'s side at b = 1.5e-9 (LC(3) arc scan and Lipschitz record, (H8)(ii), the J-arc with the box guard widened): `b7_M3_complex_b8.sh`.
- `*_nofar.*`: the label flows of my first runs, without `--U_far=1900 --piece_far=0.05` (Sigma, Xi, w_P 0.3 to 5 % larger than the real ones; the other numbers are the same). Kept, not used.
- `flow_cx_1.5e-6_gate.log`, `flow_cx_6e-7_gate.log`: the flows that stop at lemma S's gate (exit 1). `logs/`: logs of the steps run by hand, the forecast and its scoring.
