# Order (k13) forecasts, written 2026-12-11 17:48 UTC before the start

Basis: mm5c/mm5b M 512 lifts on this machine (5 threads, beside other jobs): D 3.0875 pass 1 13.7 ks, pass 2 12.2 ks; D 3.08125 27.9 ks total; D 3.0625 28.9 ks
total; D 3.1 on macm3: pass 1 40.5 ks, pass 2 45.1 ks (slower machine). Here 8 threads a lane, two lanes, the machine otherwise idle.

1. Wall time, D 3.1125 (8 threads): pass 1 11 ks (range 8-18 ks), pass 2 10 ks (range 7-16 ks), timing step 1 ks; total 22 ks (range 16-36 ks). Inside the 36 ks cap: 90%.
   D 3.11875: same, 22 ks (range 16-36 ks), a little slower (both lanes at once): 24 ks.
2. |F| at the end of pass 1: 1e-21 (range 1e-24 to 1e-19); at or below 1e-25: 5%. |F| at the end of pass 2: 4e-28 (range 6e-29 to 2e-27), at or below the 1e-25 bar: 90%, ends on the floor rule: 70%.
3. Delta(512) - Delta(384), from the M 384 - M 320 change (D 3.1125 -5.50e-16, D 3.11875 -3.65e-16) times 1/300 (ratios of 1/80 to 1/450 at D 3.0625, 3.0875, 3.08125; 1/370 at D 3.1), a factor of 10 either way:
   D 3.1125 -1.8e-18 (range -1.8e-17 to -1.8e-19), D 3.11875 -1.2e-18 (range -1.2e-17 to -1.2e-19). Sign negative: 75%. Size: the table's err of the 512 rows then is at the floor-rule scale (about 1e-16 of the hi+lo rounding): the pass-2 hi+lo difference may be below the |F| floor's reach; |dDelta| under 1e-16 in the record: 85%.
4. Peak RSS of a lane: 8 GB (range 6-10 GB); both lanes together under 24 GB: 85%.
5. Pilot passes (pass 1 ok, |F| in the 1e-24 to 1e-19 band): 90%.

## Addendum 2026-12-11 18:47 UTC, after the pilot's pass 1 (3453 s, |F| 4.1e-19), before any pass 2 ended
t5 (hc, after the pilot report): reading of the gate confirmed (1e-25 is pass 2's bar); scale the next time forecast by the measured 3453 s.
1. D 3.1125 pass 2: 3.2 ks (range 2-5 ks; D 3.0875 pass 2 / pass 1 was 0.9). Its total with the timing step: 7 ks (range 5-10 ks).
2. D 3.11875 pass 1: 3.5 ks (range 2.5-6 ks, the second lane shares the memory bus); pass 2: 3.3 ks (range 2-5 ks); total 7.5 ks (range 5-11 ks).
3. Unchanged: |F| end of pass 2 4e-28 (6e-29 to 2e-27); Delta(512) - Delta(384) -1.8e-18 / -1.2e-18 (factor 10 either way); D 3.1125 pass 1 alone gave -7.0e-19.

## Scored 2026-12-11 22:58 UTC

| | D 3.1125 forecast | D 3.1125 actual | D 3.11875 actual |
|---|---|---|---|
| pass 1 wall | 3.45 ks (rescaled; first 11 ks) | 3453 s | 5138 s (other lane in pass 2) |
| pass 2 wall | 3.2 ks (2-5) | 10006 s, 4 calls | 8549 s, 4 calls |
| lift total | 7 ks (5-10) | 15538 s | 14965 s |
| \|F\| end of pass 2 | 4e-28 (6e-29 .. 2e-27), floor rule 70% | 2.4e-28, floor rule | 3.4e-28, floor rule |
| Delta(512) - Delta(384) | -1.8e-18 (-1.8e-17 .. -1.8e-19) | -6.82e-19 | -4.27e-19 |
| peak RSS | 8 GB a lane | 9.8 GB both lanes | same |

Hits: |F| floor and its rule, the Delta shift (inside the range at both D, 2.6x and 4.2x below the point forecast), pass 1 (after
rescaling). Miss: pass 2 wall, 3x, from assuming 1-2 calls where a pass 2 at M 512 needs 4 (each call cuts |F| by 2e4 .. 1e5 per
step from 1e-19 to the 1e-28 floor), and RSS a lane 8 GB against 4-5 GB.
