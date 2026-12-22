# I1217-mac-close: two closing readings of stored data for #1217, the centre series at hp's order and the weak vectors on the asked step plan

Machines: the coordinator's Mac (Apple M5) for `series_read.py` and `node_profile.py`, win2 (desktop-pc, 2 threads, hp at
af88a16f) for `plan_read.py` and `plan_read_v2.py`. 2026-12-22 03:18 to 04:36 UTC. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1217. The text is notes/LOW_D.md section 22 of choptuik-large-d.

No solve, no Jacobian and no factorization: the kernel's own centre series, and double-double products J x of stored
vectors. The rules, controls and forecasts are in `criteria.md`, each written before its run (`registered.sha256` holds the
hashes and times).

| file | content | exit |
|---|---|---|
| `criteria.md` | the two rules, a change and an amendment to the first, each made before the values it governs were read | |
| `series_read.py`, `series.json`, `series_read.log` | largest order-k term of the centre series at the first node, five M 320 states of `I1153-dh610/pilot/` | 0 |
| `series_mutate.json`, `series_mutate.log` | its control, the same series at 4 x | 1 |
| `plan_read.py`, `run.sh`, `plan_read.log`, `out_3.032.json` | J x of the stored weak vectors on the stored, the asked and the halved steps, D 3.0320 | 0 |
| `plan_read_v2.py`, `run_v2.sh`, `plan_read_v2.log`, `out_3.022.json`, `out_3.028.json` | the same at D 3.0220 (the known value) and 3.0280 | 0, 0 |
| `out_mutate.json`, in `plan_read_v2.log` | its control, random vectors at D 3.0220 | 1 |
| `dry/dry.log`, `dry/dry_ctl.log` | v2's indices checked with stand-in products at all three D, and with block 7 read whatever the nodes | 0, 1 |
| `node_profile.py`, `node_profile.log`, `node_profile_mutate.log` | size of the stored weak vectors at each node over the centre's (post hoc, no rule) | 0, 1 |

`plan_read.log` also holds the crash of `plan_read.py` at D 3.0220, where the chart has no node at 0.01. Its line "D 3.028 rc 0"
belongs to a run that was stopped with nothing read. `plan_read_mac_stopped.log` is the first start on the Mac, stopped by
hand with nothing read.

The inputs are this repository's files at the paths named in the scripts, copied to a folder `in/` that is not kept.

## Results

| D, chart, M 384 | stored steps | J x_1, stored | asked steps | J x_1, asked | r | b | share in the tilted segment | R1 |
|---|---|---|---|---|---|---|---|---|
| 3.0320, fixed tilt | 4983 | 1.3300e-8 | 5325 | 1.3310e-8 | 1.0007 | 5e-10 | 0.0028 | not the plan's |
| 3.0280, re-noded | 2871 | 2.1714e-9 | 3301 | 1.9919e-7 | 91.7 | 3e-11 | 7e-10 | the plan's |
| 3.0220, re-noded | 2855 | 8.3296e-13 | 3587 | 4.8157e-7 | 5.8e5 | -2e-16 | 1e-20 | the plan's |

R2 is refuted. J x_1 on the asked steps bounds the smallest singular value there from above and is not that value.
The centre series at order 100 is ruled out as a cause (second reading).

## Forecasts scored

| forecast | probability | outcome |
|---|---|---|
| D 3.0320: r between 3 and 40, at least 10 | 0.6 for at least 10 | miss, 1.0007 |
| D 3.0280: r at least 10 | 0.85 | hit, 91.7 |
| abs(b) below 1e-6 | | hit |
| w7 at least 0.9 at all three D | 0.6 | miss, at most 0.0028 |
| the centre series ruled out | 0.95 | hit |
