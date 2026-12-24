# forecast (written 2026-12-24 03:3x UTC before any chain command)
- full chain u* = 0.00855 (real box 1e-9 x5781, complex 2e-9 x16080, targets 0.0033 0.0048 0.00855), 4 procs: 1.5 to 3 h
- every number equal to the stored records to 1e-12 except the complex-run records that now read the complex B8 (J-arc, H8) records
- mismatches in today's records: 3 to 6, none weakening ln n0 = 102.5

## scoring of the first pass (written 2026-12-24 03:53 UTC)
- first pass (phases 1 to 3, one failing J6): 03:25 to 03:51 = 26 min wall, 4 processes. Forecast 1.5 to 3 h: **miss**, 3.5 to 7 times too high (the label flows are 11 min each, the rest minutes).
- every record equal to the stored one: so far yes to 1e-12 (every number of 24 records); the two exceptions foreseen (complex B8 side) are not yet compared.
- mismatches in today's records: forecast 3 to 6, none weakening: got 3 waived (J-arc and (H8) read by the complex close and start, B7's record at kappa 1) and 1 note (r_p 0.1); none weakens.

## 2026-12-24 03:53 UTC, before the resumed pass and the fresh pass
- resumed pass (new script, old records kept): 10 to 20 min. Fresh pass `b3_chain.sh ~/out364ch/chain2 ~/raw364ch`: wall 28 to 40 min (phase 1 about 12 min with the two label flows in lanes of their own, phase 2 5 min, phase 3 5 min, phase 4 5 min);
  all exit codes as wanted; compare: every number equal except cx/close, cx/start (J-arc and (H8) of the complex box instead of the real ones) within 1e-6 and 1e-3.

## 2026-12-24 04:05 UTC, the final pass (chain4, final script, fresh folder; chain3 was stopped at 04:05 after 8 min when two read lists changed)
- wall 28 to 40 min (phase 1 about 12 min, 2: 5, 3: 5, 4: 5); 74 links exit as wanted; compare: every number equal to the stored one except the three EXPECTED records.
- trace: every link's opened data files equal its declared reads (the two @RAW reads of J6 and C6 included); check on the chain's own map: 0 mismatches.

## scoring of the final pass (2026-12-24 04:35 UTC)
- chain4 (final script, fresh folder): 04:05 to 04:27 = 22 min wall on 4 processes; the links' own times add to 4031 s = 1.12 h. Forecast 28 to 40 min: **miss**, 22 min is below it (phase 1 took 17 min: the two label flows in lanes of their own took 11 min each; phases 2 and 3 took 3 and 3 min).
- exits: 73 links, every exit as wanted (64 with 0, 9 controls with 1). In range.
- compare: 51 records, 8045 numbers, 48 equal to every digit, 3 EXPECTED (close 1.5e-12, start 7.3e-7, b7cx 1.8e-6). In range (forecast: the first two; the third, b7cx, was not foreseen: the stored record predates fcdec207).
- trace: every link's data files equal its declared ones: yes, after the two @RAW reads were declared (found by the trace of the first passes: a miss of the first declarations).
- check on the chain's own map: 0 mismatches, 0 waived: as forecast.
- first pass (03:25 to 03:51, with 4 corrections of commands and declarations: J6's --lnn, the h8 list, P3's sibling folders, S0's place) took 26 min against a forecast of 1.5 to 3 h: **miss**.
