# forecast.md: 1326s78, solutions 7 and 8 on a grid (written 2026-12-25 16:35 UTC)

Basis: win2's I1326-win2-ladder REPORT.md (6 marched at M 48, 4 threads, about 4 to 8 min a point; 7 at M 48 never converged),
notes/ECHO_LADDER.md section 7, and the index start run here at D 74 (7: Delta 1.633125, +7.4e-4 from the old M 32 state).

| item | forecast |
|---|---|
| Delta of 7 at D 74 | 1.6338 +- 2e-4 (series); an M 32 solve lands near 1.6325 (win2) |
| Delta of 8 at D 74 | 1.6354 +- 2e-4 (series) |
| M 32 stage run, D 74 | 20 to 40 min on 1 thread |
| M 48 lift, D 74 | unknown; win2's attempts stalled with gains 1e17 and up. Chance it converges at first try: 25% |
| D in the list | 50 values; 7 and 8 each need about 50 solved points plus walk steps, so about 120 rows in all |
| time per walk point | 10 to 20 min at M 48 on 2 threads (5 threads: two walks side by side) |
| total if no wall | 120 x 15 min / 2 walks = 15 h, so the cap (16 h) allows about the D 45 to 1291 range at best |

Score of each line goes in REPORT.md.
