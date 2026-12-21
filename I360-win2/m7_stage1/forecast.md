# Forecast, written before the runs (t5, 2026-12-21)

| item | forecast | range | basis |
|---|---|---|---|
| usys self-tests | pass | | they test M = 3 and 5, which this stage does not change |
| largest r0 where point, box and cbox hold | 0.06 | 0.05 to 0.065 | R0_38 is 0.1, 0.085, 0.07 at M = 1, 3, 5 |
| lemma S: largest rp that holds at k = 20 | 0.065 | 0.05 to 0.075 | 0.1 at M = 3 and 0.08 at M = 5 (stored runs) |
| seconds per box run | 120 | 40 to 600 | 44 s at M = 5 |
| wall time | 45 min | 15 min to 3 h | |

Stop: if no r0 down to 0.045 holds on the real box, or no rp in the scan holds, M = 7 needs a change of design (a
smaller start radius or more terms). The stage then ends and t5 reports it on #360; nothing further is started.
