# I361-sprite-fd: raw output of the independent check of nk_point.py's bounds

Machine: a Fly sprite (x86-64 Linux, 8 cores, 8 GB), session of 2026-12-24 for t5, branch `wip/i361-finite-review`.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

The code under test is `solver/inner_conv/nk_point.py` at f075b38a (branch `wip/i361-convergent`). The runs of D = 2000 (`real?.log`,
`probe_realF.*`, `realG_*`) used a private copy whose only change is `its=6 if Eh is None else (2 if rig else 0)` in `defect` (finding 3 of
`proof/A_all_finite_review.md`); everything else used the file as committed. Probe: `solver/inner_conv/nk_point_probe.py`.

- `st/`: conv.py states (`inf.npz`; `D502_*`, `D52_*`; `second_*`), the starts of the planted centres.
- `final/`, `final3/`, `final4/`: planted probes P1-P3 (D 52, 502, inf), the controls (`M_*`, `T_cut`), `summary*.txt` with the exit codes.
- `Esearch/`: E at 200 bits on ten planted centres (`summary.txt`).
- `real?.log`: nk_point runs at D 502 and 2000 (A, B: as committed, stall; C-E: Newton; D, F: closing); `probe_realF.json`: the probe on the closing centre;
  `realG_*`: `--mutate=shift|inverse` on it. `center_D2000*.json`: saved centres. `plant_*.json`: planted centres.
- `residual_*.log`: F of the reference at conv.py states. `forecast.md`: forecasts and their scores. Scripts: `*.sh`, `tables.py`.
