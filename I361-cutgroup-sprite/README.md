# I361-cutgroup-sprite: logs of route3_cut_group.py, the cut tails in B2's multinomial identity

Machine: Fly sprite (x86-64 Linux, 8 cores), the session of t5's agent for issue #361 (https://github.com/nmoinvaz/choptuik-large-d/issues/361).
Script `solver/proof/route3_cut_group.py` at branch `wip/i361-cutgroup`. Tables: `crude351.pkl` from `route3_super.py --crude_cache 351`,
`t99_2910.pkl` is `~/out361q/tab/t99_2910.pkl` (`route3_lemmaz_rev.py --rebuild 99 2910 crude351.pkl t99_2910.pkl --crude53`).

- `all_final.log`: `--all t99_2910.pkl crude351.pkl --procs=4`, exit 0 (16:23 UTC, 2026-12-23).
- `mut_slot.log`, `mut_rest.log`, `mut_gate.log`, `mut_tight.log`: the same with `--mutate=...`, each exit 1 (stops at its first failing check).
- `mut_rest_direct553.log` (`--direct 553 --mutate=rest`, exit 1), `mut_tight_directcut.log` (`--direct_cut --mutate=tight`, exit 1),
  `mut_gate_direct553.log` (`--direct 553 --mutate=gate`, exit 0: the direct run is blind to the gate, the slack is hundreds of nats).
- `forecast.md`: the forecasts.
