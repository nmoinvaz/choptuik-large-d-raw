# I1177-sprite: why the pivot is weak at D 253-260 (step 1), probes of stored files

Machine: a Fly sprite (x86 Linux, 8 shared cores), a Sonnet agent run for t5, 2026-12-04 21:24-21:45 UTC. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1177 (report posted as comment 7425096288).

- `REPORT.md`: the agent's report; `run.log` its log.
- `probes/`: the probe scripts, logs and CSVs (p0-p7), each command in REPORT.md section 8.
- `predict/`: `hp/i1087/predict.py` on the 22 records of `I1098-mac-a/ladder_records`, at the pilot's three D.
- `MANIFEST.sha256`: the raw files the probes read, fetched one at a time from this repository at b1a37593 (the
  copies themselves are left out; they are in their own folders).
