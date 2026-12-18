# I1302-mac: stage 0 of the stretched θ grid below D 3.009 (the walk states read under the optical-time map)

Machine: the coordinator's Mac (MacBook Air M5, macOS 27). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1302

Inputs, read with `git show` from this repository's `I1153-mm5/frontier/h22/W<n>/` (not copied): the converged M 320
walk states W2, W13, W23, W33, W43, W48, W52, W56, W61, W66. Commands from the code repository at main 9c370561:

- `python3 solver/lowd_form/pulse_forms.py selftest` (PASS) and `--mutate=tmap` (exit 1), before any state was read.
- `python3 solver/lowd_form/pulse_forms.py tmap <the ten states> --csv=hp/data/tmap_walk_lowD.csv` -> `stage0/tmap.out`
  (the CSV is in main).
- `cd hp && python3 tau_map_study.py <dir> --state <W56> --eps 1e-10,1e-12 --sine "" --arctan 1.0,0.6,0.5,0.42,0.35,0.3,0.25`
  -> `stage0/study_W56.{out,json}`, and the same at `--eps 1e-4,1e-6,1e-8 --arctan 1.0,0.6,0.5,0.42,0.35`
  -> `stage0/study_W56_e468.{out,json}`.

Result: the centre pulse's β under the optical-time map rises 2.62x at W56 (bar 2x) and 2.55x -> 2.69x from W43 to
W66: PASS. The whole-state study is uninformative: the uniform M 320 state needs 319-320 modes at every eps, so it
holds nothing a map could save, and the outer nodes carry the pulse at other θ. Stage 2's mapped solves decide.
