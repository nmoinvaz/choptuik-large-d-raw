# I1176-dh170: pilot of the quad-double polish of double-double Delta rows (D 10, 40, 70) and the sweep plan

Machine: dh170 (Fedora 45, i7-7700, 4 cores, 8 threads, 31 GB), Linux x86-64.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1176
Code: `hp/qd_window.py` on branch wip/i1176-pilot (`--kfreeze`, `--plant`), kernel of `~/Source/choptuik-1169-bump-venv`
(hp 154aa4ea, multidouble 6.8.0). Every run: 2 threads, `nice -n 10`, 3 to 4 jobs at a time (load 5 to 6).

Files

- `BAR.md`: the rows, the bars and the planted control, written 20:46 UTC before the first run.
- `inputs/`: the stored states used (copies; sha256 of the three bar rows in BAR.md).
- `run1176.sh TAG STATE KFREEZE [PLANT]`: the call (`MODE=pinned` for the pinned system); `run_<TAG>.log` is its log,
  `rec_<TAG>.jsonl` its record, `states/` the polished states of the unplanted converged runs.
- `rec_D10`, `rec_D40`, `rec_D70`: the three unplanted polishes of the bar rows. `rec_D10p`, `rec_D40p`, `rec_D70p`: the
  same with the planted Delta (+10 x err). `pilot.jsonl` is those six, the input of `check_bar.py`.
- `check_bar.py PILOT.jsonl DELTA_ALL.csv`: applies the bars, exits 1 when one fails; `--selftest` is its two controls.
- `pilot_table.py` / `pilot_table.txt`: every record against its stored row (steps, seconds, |F|, polished Delta,
  difference in units of err).
- `sweep_plan.py` / `sweep_plan.txt`: the plan's counts, seconds per row and state folders, read from a git revision of
  the raw-data repository (origin/main 8c1149fce at 21:08 UTC). `sweep_basin.py` / `sweep_basin.txt`: the pinned rows'
  expected cost from #940's convergence rate by D.

Probes, not bar rows (no bar applies; none is in `pilot.jsonl`)

- `rec_P7`: a pin-7 state (T73/t73/pin7_D69.7686.npz, row D 69.768626) polished once; full mode stalled at |F| 5.9e-17.
- `rec_D70pm`: the D 70 state in `--mode pinned`; converged in 70 s, 1.44 err from the stored Delta (another quantity).
- `rec_D60`: up14_D60.3063.npz (row D 60.306291, check), the class of 107 dd rows at D 59.8 to 61.
- `rec_D70q2`, `q01`, `q001`, `q0001`: the D 70 plant at 2, 0.1, 0.01 and 0.001 x err on the stored start; none converged.
- `rec_D70v`: B3 (BAR.md addendum), the start P + c (S - P) with c = 4.49 (`inputs/pin5_D70.1146_valley.npz`, built by
  `valley.py build`); its record has plant 0 because the plant is in the input file. Stalled at its first step.
- `rec_D70P8.1e-18`, `P8.1e-20`, `P8.1e-22`, `P8.1e-24` (B4): the plant added to P, the polished state
  (`inputs/pin5_D70.1146_P.npz`, a copy of `states/pin5_D70.1146_full.npz`). 8.1e-20 and smaller converge back to P
  (polish - P 9e-29 or less); 8.1e-18 does not.
- `valley.py`: `build`, `check` and `--selftest` of B3 (needs the kernel venv for hpkernel.driver; `python -I`).

`superseded_rounded_plant/`: the first planted runs, whose plant was added to the leading f64 of Delta only and was
rounded (0.89x of the request at D 10, lost at D 70). `--plant` now adds the plant as an exact sum over the four parts;
the old records are kept as the control that the new check can tell the two apart.
