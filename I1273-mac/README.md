# I1273-mac: |F1| and beta of the stored low-D states, D 3.01075-4, and the D -> 3 fits

Machine: Apple M5 MacBook Air (coordinator). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1273
Code: choptuik-large-d 76755ca16 (solver/lowD_endgame.py), solver/lowD_spectrum.py at the same commit, venv-md720.

- spectrum.jsonl, spectrum.log: `lowD_spectrum.py --fit=21:63` on the highest-M state per D in main's
  hp/data/lowD_states (D 3.05-4). spectrum_low.jsonl, spectrum_low.log: the same on the states below D 3.05, read
  from this repository at 059416f84 (paths in sources.csv).
- sources.csv: each state file's source. `lowD_endgame.py table` joins it with the spectra into main's
  hp/data/f1_beta_lowD.csv.
- readings_fixed_first.md: the forms, controls and reading rule, written before the fits.
- fit_main.log: `lowD_endgame.py fit` (rc 0): controls pass, reading L (logarithm). fit_mut.log: `--mutate=plant_P`
  (rc 1, the first control fails as it must).
