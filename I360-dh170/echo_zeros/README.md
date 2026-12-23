# I360-dh170/echo_zeros: Theorem A(3) at the zeros of the second, third and fourth echoing solutions (M = 3)

Machine: dh170 (Fedora, python-flint 0.9.0, FLINT 3.6.0, venv-m937). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/360
(task #1326). Branch `wip/i360-echo-zeros`; the write-up is `proof/A_lemmas_M.md` 7.2 and the table
`solver/proof/data/excited_echo_zeros_M3.csv`. Run 2026-12-23 12:59 to 23:12 UTC.

The large outputs behind 7.2; the certificates and the hypothesis runs themselves are in the code repository. Tags: `e2b`
second zero, `ez1b` Z1, `ez2b` Z2 (`e2`, `ez1`, `ez2` are the first centres, before the second refine).

- `boxes/`: every box and point run, with its Krawczyk log, including the failed boxes.
- `frame/{e2b,ez1b,ez2b}/`: the six frame-test runs of each zero (`REVIEW_PERTURB=qr`, seeds 1 to 6).
- `cov/{e2b,ez1,ez2}/`: the 6b1 covering's rows, inputs, ray run and check files (`ez1` was built at Z1's first centre,
  4.3e-15 from the record's in A; `ez2` at the record's; `e2_oldcentre` is the second zero's first covering, not used).
- `h0/ h1/ h3/ quick/ levers/ z1/`: start-data, lemma S, lemma 6a, quick-check and lever runs.
- `logs/`, `steps/`: logs and the command of each unit. `*.sh`, `*.py`: the wrappers (`run.sh` starts a systemd user unit;
  give it absolute interpreter paths, since the unit has no `$PY`). `centre_*.txt` hold the centres. `forecast.md` and
  `REPORT.md` are the forecast, scored, and the report.
