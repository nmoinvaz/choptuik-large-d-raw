# I366-mac/arc_scan: B8 in arc mode (b8m_scan.py --outer=arc), the scan P7_scope.md 4.4.6 (d) left for later

Written before any run (2026-12-18). Command, from solver/proof, main at the commit named in run.log:

    python3 b8m_scan.py 4 L0,... --outer=arc --rA=2e-6 --rW=2e-6 --log=<this folder>/arc_K4.log

L0 = ln n0 on 73.89, 62, 58, 50, 40, 30, 25, 20, 16, 14, 13, 12, 11.7, 11.63, 11.5, 11.

Reading, fixed before the runs:
- A row closes when b8m_scan.py records closure (P(h) < h componentwise). That certifies Lemma B8 in arc mode at that
  L0 with the constants h, under the arc-mode hypotheses of b8m_bounds.py (B8 only out to |x| = n^0.3).
- The prediction in P7_scope.md (a conjecture): arc mode closes for ln n >= 11.63 and fails below.
- Verdict PREDICTED if the lowest closing row of the scan is 11.63 or 11.7 and every row from there up closes;
  LOWER or HIGHER if the lowest closing row is below or above that; NOT MONOTONE if a failing row lies between
  closing rows.
- Control (must fail): the same command with --outer=full at L0 = 58, which the stored full-mode scan records as
  failing (b8m_scan_K4_box.log). Control (must reproduce): --outer=full at 73.89 equal to the stored record.
