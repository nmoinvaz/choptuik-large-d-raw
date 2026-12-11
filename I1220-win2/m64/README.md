# I1220-win2/m64: the six D below 216 whose M 48 solves failed B3 (D 166, 167, 170, 171, 172, 176), rerun with the tail at M 64

win2 (Windows 11, 20 threads), https://github.com/nmoinvaz/choptuik-large-d/issues/1220. `m64_1220.sh` ran
`ladder_tail_1220.sh D 146 5 OUT 64 25` (blob e96a7eed, hp d40a9c62) on each D from its own M 32 h13 state
(`D<D>/rls13`, copied from `I1220-win2/D<D>_chain/rls13`), three lanes of 5 threads, D 171 first as the pilot.
`loop.log` is its log. Its record step failed at every D ("record rc 1"): the shift was formatted with `:.4e`, which
mpmath's mpf does not take, so `--xcheck` got an empty value. `rec_m64.sh` redoes that step with the shift taken
through float, and `rec.log` is its log. Each `D<D>/record.jsonl` is hp/ladder_record.py's record with
err_xcheck_M = |Delta(M 64) - Delta(M 48)|, the M 48 solve being `I1220-win2/D<D>_chain`; `rec0.jsonl` holds the
probe records that gave Delta(M 64) (one line per run of the record step). The pass rules were posted
on the issue before the run (R1 to R5).
