# I1177-mm5: #1177's pilot, form-S full solves at three D of the weak-pivot band (255.055, 258.068, 259.8994)
Machine: mm5 (Mac mini, M5 Pro), run by t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1177

- `tools/`: #1087's ladder tools (copied from `I1087-mm5/tools`, pinned by blob), `run_point.sh` (one D) and
  `i1177_pilot.sh` (D 259.8994 first; the other two only after its rc 0). Kernel `~/Source/choptuik-1087/hp` at
  d40a9c62 with ks_gate 3b3bfc60, site `~/Source/fastmul7-site`, Python `~/venv-314`.
- `inputs/`: the ladder's source states D250_h31, D300_h31, D360_h23 (I1098 ladder, as in #1087).
- `D<D>/`: one point each, the layout of `I1087-mm5/D263/`.
- `launch_refused_rawout/`: a first launch outside a raw checkout, refused by `hp/raw_out.py` before any solve.

- `D<D>/record.jsonl`: ladder_record.py records (make_records.sh, d40a9c62); `D<D>/sv/sv_kf3.{log,csv}`: sv.py c9cf9248 at kfreeze 3 (`tools/sv_all.sh`, `tools/run_sv1177.sh`), with `D250/` the ladder state D250_h31.
- `b4/`: B4's fold fits (`b4_foldfit.py` on `rows.csv`, the five sv rows with D 263 from I1087-mm5) and the planted test at three smooth slopes (`b4_foldfit_sm.py`, logs `b4_sm*.log`; 0.05 is the posted one, the others are post hoc).

- `below250/`: #1177 step 2, direct solves below D 250 (desk with its bars, then the pilots at D 245.6366, 228.13 and 216.13, one at a time). Its README has the design, the bars and the times.
