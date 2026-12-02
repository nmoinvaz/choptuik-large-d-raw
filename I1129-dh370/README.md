# I1129-dh370: the 2601-bit horizon series at D 2000 to K 1899 (J 900 = 0.9 N), the independent reference for the join

Machine: dh370 (Fedora 45, i7-8700, 6 cores / 12 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1129

Written 2026-12-01 09:53 UTC, before any run in this folder.

## What runs

The horizon series of form S at D 2000, a = 2 (Moebius), M 48, to order K 1899 at 2601 bits (dps 782): the same
computation as `I1129-mac/planted/fam_D2000_a2_b2601.npz` (ampl.py run, K 1450, 20277 s on the Mac), carried to
J = K - N = 900 so that band 1's split converges at t_J (at J 451 its last term at t_J is +0.6 decades over |W*|,
`I1129-mac/planted/step/b1prof_D2000.log`).

- `ser_clock.py`: the driver (ampl.py run's call of `profile_s.profile`, plus the order clock and the stop rule).
- `profile_s.py`: a copy of `solver/factored_s/profile_s.py` at choptuik-large-d main 2c754435.
- `mobt/mobius_mp.py`: the copy of mobius_mp.py that ampl.py uses (wip/large-d-inner 326ed1a9) with one added call per
  order, `CLOCK(k, U, V, X, c, G)`, which reads the finished orders and changes nothing.
- `D2000.npz`: the D 2000 state, `I1098-mac-a/ladder_records/D2000/release_ls_h25_D2000.0000.npz`.
- `ref_hash_D2000_b2601.json`: per-field sha256 of orders 0..50 and 0..1450 of the Mac's file
  (`ser_clock.py hash`), for the bit-for-bit compare.

Command (systemd user unit, nice 10, one core):

    systemd-run --user --unit=i1129-ser1899 --nice=10 -p CPUQuota=100% \
      --working-directory=/home/nathan/Source/raw1129-dh370/I1129-dh370 bash -c 'exec \
      /home/nathan/Source/choptuik-large-d/.venv/bin/python ser_clock.py run D2000.npz mobt 1899 2601 \
      ser_D2000_a2_b2601_K1899 --hmob=2 --ref_hash=ref_hash_D2000_b2601.json > ser_D2000_a2_b2601_K1899.log 2>&1'

## Stop rule (inside the run)

The clock logs the time every 50 orders and at orders 1299 and 1450. At order 1450 the run fits T(k) = a k + b k^2 on
the horizon's own clock (T(0) = 0 at the end of order 0) twice: through the two points k 1299 and 1450 (J 300 and 451),
and by least squares over the clock points k >= 300. The forecast of the whole run is the start-up time plus the larger
T(1899) plus the string time (measured at 1450, scaled by 1900/1451). If it passes 12 h from the start, the run stops
and writes orders 0..1450; otherwise it goes on to 1899. The forecast and the decision are one line in the log.

## Bit-for-bit compare (one line in the log)

At order 1450 the run forms the strings of orders 0..1450 as ampl.py saves them (mp.nstr at dps 782) and compares each
field's sha256 with the Mac's. Pass: every field equal (mpmath 1.3.0 with the python backend on both machines; Python
3.14.7 on the Mac, 3.14.10 here). Control, on the same line: one digit changed at order 1450 in U must change U's hash.
A difference is reported, not fixed; the run goes on. After a full run, the written strings are compared again.

## Tests before the run (folder test/)

- `t1`: K 60, clock at 30 and 50, limit 0.0001 h: must stop at 50, compare bit for bit (orders 0..50) and fire the
  control.
- `t2`: K 60, same clock, limit 100 h: must continue to 60 and compare the written strings bit for bit.

## Output

`ser_D2000_a2_b2601_K1899_<field>.npz` for U, V, X, c, G (each under 90 MB), with prec, dps, K, a, D, Delta, and
`ser_D2000_a2_b2601_K1899.json` (clock, forecast, compare). The log is `ser_D2000_a2_b2601_K1899.log`.

## Result of the run: stopped at 1450 (written 2026-12-01 19:33 UTC)

From `ser_D2000_a2_b2601_K1899.log`:
- Bit for bit: orders 0..1450 equal the Mac's `fam_D2000_a2_b2601.npz` in every field (U, V, X, c, G); the control
  (one digit changed at order 1450 in U) fired.
- Forecast at 1450: two points (1299, 1450) 45213 s; least squares over 25 points 46897 s; the larger gives 13.03 h
  from the start against 12 h, so the run stopped at 17:39:07 and wrote orders 0..1450. It ended at 17:40:02, rc 0.
- The files keep the name `ser_D2000_a2_b2601_K1899_<field>.npz` but hold orders 0..1450 (K 1450 inside).

## Resume to K 1899 (written 2026-12-01 19:33 UTC)

t5 chose to resume from the stored strings rather than rerun. **The resumed series is not bit for bit with a straight
run:** it restarts from orders 0..1450 as 782-digit strings, which round each value by up to about 5e-782 of itself.
The bar, its control and the tests (D 250 and D 2000 on the Mac, all passed) are in `I1129-mac/README.md`, sections
"Resume test for dh370's D 2000 reference" and "Resume test: results".

- `resume/`: the package, the same files as `I1129-mac/planted/resume/` (`ser_clock.py resume`, `mobt_r/mobius_mp.py`
  with `resume_state`, `rs_cmp.py`, `profile_s.py`).
- Command (systemd user unit, nice 10, one core):

      systemd-run --user --unit=i1129-ser1899r --nice=10 -p CPUQuota=100% \
        --working-directory=/home/nathan/Source/raw1129-dh370/I1129-dh370 bash -c 'exec \
        /home/nathan/Source/choptuik-large-d/.venv/bin/python resume/ser_clock.py resume D2000.npz resume/mobt_r \
        1899 2601 ser_D2000_a2_b2601_K1899r --from=ser_D2000_a2_b2601_K1899 --hmob=2 \
        > ser_D2000_a2_b2601_K1899r.log 2>&1'

- Output: `ser_D2000_a2_b2601_K1899r_<field>.npz` (orders 0..1899), `.json` and `.log`.
- Judged by its log, not its exit code: the round-trip line must show 0 differ in all five fields, and the end line
  must read `ser_clock resume end ...; rc 0`.

## Resume to K 1899: result (written 2026-12-02 01:26 UTC)

- The unit ran from 2026-12-01 19:23:03 to 2026-12-02 01:24:57 UTC, 21718 s. The rebuild of orders 0..1450 and the
  first new order took 4453 s, and order 1899 was reached at 21620 s (`ser_D2000_a2_b2601_K1899r.json`, clock).
- Round trip: orders 0..1450 read back as written, with 0 differ in U, V, X, c and G. The end line reads
  `ser_clock resume end 2026-12-02 01:24:57; rc 0`. Both judged lines pass.
- Peak memory 4.14 GB. Output: `ser_D2000_a2_b2601_K1899r_<field>.npz`, 44.1-44.2 MiB each, orders 0..1899.
- This series is the D 2000 reference, resumed from 782-digit strings, not bit for bit with a straight run.
