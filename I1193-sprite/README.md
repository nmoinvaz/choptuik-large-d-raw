# I1193-sprite: form S at low D on stored states: series radii, the scaling of B and the SSH exponent (#1193)

Machine: choptuik-sprite1 (Fly sprite, x86 Linux, 8 shared cores), a headless Sonnet agent for t5, 2026-12-05 07:00-07:36 UTC.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1193

- `REPORT.md`: the verdicts (section 0), the definitions of each number (section 1), E1, E2, sigma, the controls, and what #1194-#1197 should do (section 7).
- `scripts/`, `results/`: the scripts and their outputs. `i1193.patch`: the change to `solver/factored/fseries_s.py` the runs used (`centre(..., lam=...)`), applied to main 1e1d6e6c, not committed.
- `agent_run.log`: the agent's final message. Inputs are hp/data/lowD_states/ of main and the raw folders T82-win/states and I1153-dh610/pilot (not copied here).
