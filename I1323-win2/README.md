# I1323-win2: the growth rate lambda = 1/gamma at large D from form S's stored states (#1323)

Machine: desktop-pc (Windows, 20 cores), from 2026-12-21 23:42 UTC; three streams at 10, 5 and 5 threads.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1323
Code: hp/form_s_gamma.py with hp's kernel built from the branch wip/form-s-rate (9c3ba128 to af88a16f).
States: I1098-mac-a/ladder_records/D<D>/ and the folders its README names; `lad23/HASHES` has each file's hash.

- `g_D250_kf23.jsonl`, `g_D1000_kf23.jsonl`, `g_ladA.jsonl` to `g_ladF.jsonl`: the readings, one line a D, harmonics above 23
  frozen, quad-double LU. hp/export_gamma_form_s.py reads these.
- `g_check*.log`, `gcheck.*`: form S against form A at D 30.0688, and the control that must fail.
- `g_D250*.jsonl`, `g_D1000.jsonl`: the tests at D 250 and 1000 (another bracket, the double-double LU, the cutoff on the
  frozen harmonics, more Taylor orders, the exact rate 0, the control).
- `g<k>.sh`, `g<k>*.log`: the scripts that ran the streams, and their exit codes.

`mem_probe.py`, `memrun*.sh`, `memprobe*.log`: the peak memory of one determinant against ks and the thread count, measured to choose D 32000's threads.
`g8e.log`, `g9g.log`: the outer logs of the D 10000 run and of D 32000's start.
- `forecast_3214.md`, `r3214.sh`, `r3214_kf19.*`: the reading at D 3214 again at kfreeze 19 (R1, confirmed).
- `forecast_kf19.md`: the forecast for D 4000, 4628, 10000 and 32000 at kfreeze 19, written before those runs.
- `r3214_dkt8.*`: R2 (Taylor order 44), refuted. `kf19.sh`, `starts19.txt`: the kfreeze 19 runs; `g_ladG_kf23_stopped.log`: D 32000 at kfreeze 23, stopped after an hour.
- `g19_D4000.*`, `g19_D4628.*`, `kf19.log`: the first two readings at kfreeze 19. D 4000, the control, moved by +2.7e-26 (bar 5e-26): pass. D 4628 is
  -1.4e-25 from its forecast (bar 2e-25): pass. Both are within 6e-26 of the first column of `forecast_kf19.md`.
- `g19_D8000.*`, `g19_D10000.*`, `kf19_cause.py`: D 10000 passes its bar of 5e-24 (-4.42e-24) and D 8000 fails its bar of 2e-24 (-2.86e-24). The cause found is the
  forecast's own error through D 3214's reading; `forecast_kf19.md`'s last part has it, with new predictions for D 20000 and 32000 written while both were running.
- `g19_D20000.*`: the reading at D 20000, kfreeze 19, 22:27 UTC. It is -4.8e-25 from the prediction 2.000151551867411687747913433875 (7.1e-25,
  made without D 3214) and -7.1e-24 from the older forecast (bar 3e-23). The prediction is confirmed: within 3 of its errors, 10 from the older one.
