# I360-macm3/m9b: M = 7 tunes at the M = 5 zero, for the re-tuning pattern and delta_5 beside delta_7

Machine: macm3 (MacBook Air M3, macOS 26.3.1, python-flint 0.9.0), one thread per run, nice 19, 2026-12-23.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360. Order: t5, over hc.

Code: branch wip/i360-m9b. Each `logs/NAME.out` gives its command and exit code, `logs/NAME.log` the run's own log.

- `tune_m7p5_r11.json`, `tune_m7p5_r10.json`: harmonics 3 to 7 tuned at the M = 5 zero, radius 0.11 and 0.10.
- `m7_p5_start.txt`: the start p of the first one.
- Read with `solver/inner_stokes/zeros_by_M.py retune` and `delta`, beside the M = 9 tunes of `../m9/`.
