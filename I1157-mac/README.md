# I1157-mac: where the octo-double mode matrix spends its time at M 48, a profile of multishoot 5.3.1's build

Machine: the Mac (Apple M5, 10 cores, shared with other jobs: about 4.5 cores free during the run).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1157

`profile_py.sh` runs `hp/mode_o_check.py --only agree` (hp `wip/i1157-mode-octo` 7ee16bff, release-dev build, NEON,
multishoot 5.3.1) on `I238-macm3/D55/hp_data_after/modecount_state_D55.0351_M48_kf23.npz` with 8 threads, logs the
cores in use every 5 s (`cores_timeline.txt`: seconds since the start, cores) and takes three 5 s stack samples with
macOS `sample` once the build has run below 1.5 cores for three samples in a row (`sample_1.txt` to `sample_3.txt`).

- The octo-double build took 3186 s (`mode_o_check_agree_profile.log`): about 4.5 cores to 830 s, then one core to
  the end.
- `sample_threads.txt` (`sample_threads.py`): in all three samples one thread is in `left_state` (the centre block's
  columns, `centre_series` to order 420) inside rayon's `consume_iter`, one run of adjacent column tasks, and the 8
  others wait. multishoot `perf/column-tasks` gives each column its own rayon task (`I1157-win2/`).
