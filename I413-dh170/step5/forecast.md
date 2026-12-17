# Forecast: step 5 of lemma 6a's certificates on dh170, nothing seeded (written 2026-12-17 09:56 UTC, before the first step starts)

One process at a time at nice 19, one thread, beside #1274's gamma job (4 threads at nice 10, one per physical core), so this process runs on a hyper-thread sibling.
Basis: the Mac's times (`I413-mac/step5/exits.tsv`, Apple M5 under load), the M 5 box chain on mm5 (about 33 min) and dh370 (80 to 108 min, #1159's runs on an i7-8700), the inventory's est (minutes).
dh170's i7-7700 is about 1.25 times slower than the 8700 per thread, and a sibling thread beside a busy core runs at roughly 0.6 to 0.7 of a full core. I scale the Mac by 2.5 to 3 for the short steps and 4 for the M 5 box chain.

| step | Mac seconds | forecast | range | basis |
|---|---|---|---|---|
| call 1: c1box_1e-10 | 733 | 33 min | 20 to 55 | 2.7 times the Mac |
| c1exp_M3, c1in_M3 | 0 | under 1 min | | |
| cover_M3_ray | 212 | 9 min | 5 to 16 | |
| jump_M3 | 195 | 9 min | 5 to 16 | |
| jump_M3_partial, jump_M3_coords, sc_lemmas_M3, sets_M3 | 1, 1, 2, 1 | 1 min each | | |
| call 2: m5_chart | seeded | 1 min | | est 1 |
| box_M5_1e-10 | seeded (33 min on mm5) | 130 min | 90 to 200 | dh370 80 to 108 min, times 1.25, times 1.2 for the sibling |
| kr_M5_sub, exp6a_M5_sub | seeded | 4 min together | 2 to 10 | est 2 and 1 |
| jump_M5 | 668 | 30 min | 18 to 50 | |
| jump_M5_partial, jump_M5_coords | 6, 6 | 1 min each (exit 0, exit 2) | | |
| jump_M5_swap | 390 | 17 min | 10 to 30 | |
| sc_lemmas_M5 | 24 | 2 min | 1 to 5 | |
| call 3: cover_M3_row0 to row11 | seeded | 10 min each, 120 min | 70 to 200 | est 5 each |
| mutations_M_all | 533 | 25 min | 15 to 75 | est 62 on the inventory's machine |
| total | 2,300 s on the Mac without the seeded rows | 6.3 h (about 380 min) | 4.3 to 10 h | sum of the rows |
| cap for the whole run | | 14 h (unit RuntimeMaxSec) | | 1.4 times the top of the range |

| other quantity | forecast | range |
|---|---|---|
| exit statuses | 15 steps at the Mac's (jump_M5_coords exit 2; the rest as expected); the 21 dependency steps as expected | P 0.85 |
| compare: stage 2 and 3 JSON leaves differing from the Mac outside the ignored timing keys | 0 | P 0.7: x86 against arm64 still differs for flint's sin and cos of wide balls (#1159 probes); #1164 routed those calls |
| peak resident set of the unit (systemd MemoryPeak) | 2 GB | 0.5 to 6 GB |
| effect on #1274's job | Newton step +5 to +20% against W43 (10,794 s) | scored in its forecast.md |

Pass (t5): exits as expected and every compared leaf, B string, box file, mutations_M.json entry and text log (times masked) bit-equal to the Mac's `I413-mac/step5`; a difference is reported as a defect.
