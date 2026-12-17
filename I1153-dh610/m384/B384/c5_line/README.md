# I1153-dh610/m384/B384/c5_line: |F| at B384's state 4, evaluated on call 5's plan and settings

Machine dh610, issue https://github.com/nmoinvaz/choptuik-large-d/issues/1274 (t5's order m479, 2026-12-17).

B384's call 5 ended in "no step: line search" at 19:32:52 UTC. Its trial values and its kept step were never written: the
pilot keeps them in memory (`hist`, `junk["trials"]`) and the failed record is not appended to the jsonl. This folder holds
the part of the check that needs no Jacobian: the residual at state 4 twice, and once with Delta nudged by 1e-12.

- `probe_t0.py`: runs pilot.py's own `main` with the kit's flags, resuming from a copy of B384's state-4 checkpoint (the
  script copies it here and the jsonl; they are removed after the run). `junk_call` is replaced by the probe, which
  stops before the Jacobian. A mismatch of the start fingerprint would start at state 0, and the probe stops unless its
  state equals B384's checkpoint bit for bit.
- `probe_t0.json`, `probe_t0.out`: the three evaluations. `probe_pilot.log` and `probe_pilot_record.json`: pilot.py's
  own log and record of the probe run (reason "probe", not a solve; a copy of nothing in B384).
- Run: see the docstring of `probe_t0.py`. 81 s wall, 10 threads on CPUs 10-19, nice 10, unit i1153c5line.
