# I1164-mm5: the second-platform check of dh170's det_ivp pilot at xi1 = 0.3, on the Mac mini M5 Pro

Machine: mm5 (Mac mini M5 Pro, aarch64, macOS 27.2.1; python-flint 0.9.0, FLINT 3.6.0, venv-314). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1164 (comment 7406194744, section "Pilot, xi 0.3"; t5's order).

`run_i1164.sh` runs the comment's three commands from `solver/proof` of a worktree at efcd81e9 (wip/i1164), the x-hat
run and the p-hat run side by side at nice 10 beside the #1098 k* re-converge, then the digest line. `xhat.log`,
`phat.log` and `phat.json` are the outputs, `hashes.txt` the digest line, `exits.txt` the exit codes and times.

## Bar (written 2026-12-04 08:39 UTC, before the run)

| quantity | expected (dh170) | fails if |
|---|---|---|
| digest line | `05f194f01b79ef03 9b77e50bf83a70ef b3973e25dd66ea27` | any of the three differs |
| p-hat `start box at xi1 = 0.3` radius | 4.29e-09 | another value |
| exits | 0 and 0 | another exit code |
| time | 674 s and 564 s on dh170; 5-20 min here | no finish after 2 h |
| control: five digits of xhat.log flipped | digest differs | digest equal |

A difference is reported with the three hashes as they are, not fixed or explained away.

## Result (run 2026-12-04 08:41-08:44 UTC)

| quantity | expected | got | verdict |
|---|---|---|---|
| digest line | `05f194f01b79ef03 9b77e50bf83a70ef b3973e25dd66ea27` | `05f194f01b79ef03 9b77e50bf83a70ef b3973e25dd66ea27` | equal, all three |
| p-hat `start box at xi1 = 0.3` radius | 4.29e-09 | 4.29e-09 | equal |
| x-hat start box radius, steps, final radius, B | 7.98e-6, 450, 7.57e-5, 0.471 | 7.98e-06, 450, 7.57e-05, 0.471 | equal |
| p-hat steps, final radius, B, rho_6a | 449, 2.08e-7, 4.92e-3, 0.04989 | 449, 2.08e-07, 4.92e-03, rho_6a 0.04989 < 1 | equal |
| p-hat json H_max, Gslow_inv_max | 12.953, 1.6444 | 12.95323520898819, 1.6444149650633335 | equal |
| exits | 0 and 0 | x-hat 2, p-hat 0 | see below |
| time | 5-20 min | 181 s (x-hat), 176 s backward leg (p-hat); both done by 08:44:03 | faster than the bar's lower end |
| control, five digits of xhat.log flipped | digest differs | 05f194f01b79ef03 against d10b34e526956034 | fired |

The x-hat exit 2 is the script's "lemma 6a NOT established" return: its last line is "G_slow: invertibility not
proved; lemma 6a NOT established", the same as the stored log and as the comment's table (x-hat row). The comment
gives no exit code for the x-hat run, so the 2 is not compared with dh170's. The digests of the stored files at
efcd81e9 (`lemmas_M_runs/lemma6a_pilot_M3_xi0.3.log`, `_phat.log`, `_phat.json`) are the same three hashes.

Same environment as dh170's default one: no OPENBLAS, OMP or MKL variable set (`env.txt`). Platform: arm64 macOS,
python 3.14.10, python-flint 0.9.0, FLINT 3.6.0. Both runs shared the machine with the #1098 k* re-converge (load
about 17 on 18 cores).
