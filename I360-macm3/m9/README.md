# I360-macm3/m9: the M = 9 inner zero in multiprecision, with its tune, Newton and control records

Machine: macm3 (MacBook Air M3, macOS 26.3.1, python-flint 0.9.0), one thread per run, nice 19, 2026-12-23.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360. Order: t5, over hc.

Code: branch wip/i360-m9, up to 3635d2db. Runs from `solver/proof` with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`;
each `logs/NAME.out` gives its command and exit code, `logs/NAME.log` the run's own log. Exit 143 is a run stopped by
hand after its last record was written.

- `tune_p3_k1.json`: the zero's record (`zeros_by_M.py csv --m9=`): its last p plus the full step there.
- `tune_r11_final.json`, `tune_r10b.json`, `tune_r09.json`: the M = 7 zero with harmonics 3 to 9 tuned at radius 0.11,
  0.10, 0.09 (`zeros_by_M.py r1 --rec=`; `r1_by_radius.txt`).
- `tune_p1*`, `tune_p2*`, `tune_p3*`: the three Newton points. `*_k0`, `*_k1` are copies after that evaluation.
- `newton_p3_320.json`: the last step at 320 bits.
- `newton_r10_flip.*`, `logs/newton_r11_flip.*`: the control with one coupling sign flipped.
- `newton_r11*`: the plain alternating Newton, superseded (its small full step at an untuned state was false).
- `tune_r12` (logs only): radius 0.12, stopped after the integrator's step collapsed.
- `m7_repro_mp.json`: the stored M = 7 zero re-evaluated.
- `forecast.md`: written before the runs, scored after. `retune.py`, `retune.txt`: first re-tuning numbers.
