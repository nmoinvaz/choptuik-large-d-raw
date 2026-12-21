# I1239-mac/rulings/pr8_review: t5's review checks of #1239 PR 8 (pull request #1315)

Machine: MacBook Air M5, the branch's native release build in ~/Source/venv-i1239o. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1239. Merged as main 92d83c0b.

The review changed four things after CodeRabbit's findings, each with a check and a control:

| change | check | result | control | control result |
|---|---|---|---|---|
| a ladder error sends engine auto to the Python loop | `newton_od_check.py`, case fallback | PASS, 9.8e-60 from z*; rust raises | `--cases=fallback --mutate=offset` | rc 1 |
| the octo-double stage's last iterate converges when its correction is below tol_dz | case junk, the rerun at its own step count | PASS, converged, end bit for bit equal | `--cases=junk --mutate=cap` (tol_dz 100 times smaller) | rc 1 (`junk3_cap.log`) |
| `weak_subspace(lu="od")` refuses an LU of another order | `subspace_check.py --cases=od_s` | PASS, refused order 577 against 769 | `--mutate=order` | rc 1 |
| it_max 0 runs the Python loop | `zero_route.py` | PASS, auto has no rust records, rust raises | none: a routing check | |

`newton_od_check.log`, `newton_od_cap.log` and `newton_od_fallback_offset.log` were made with the last-step rule for
every stage and `<=`. The rule was then limited to the octo-double stage with `<`, and the junk case and the new cap
control were rerun on it: `junk3.log`, `junk3_cap.log`. `cap_verbose.py` printed the ladder's own stop, `max_iter`, for
the converged rerun at it_max 1 (correction 9.0e-32 against 1e-30). `route_check.py` checked that engine auto takes the
ladder for the plain path and the Python loop for junk_w. `done.txt` lists each run's rc and seconds.
