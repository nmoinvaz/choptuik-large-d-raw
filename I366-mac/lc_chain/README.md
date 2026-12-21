# I366-mac/lc_chain: B8 and (H8)(ii) in arc mode in the light-cone gauge (d0 = 1e7), and Lemma LC in arc mode at 45, 50

Machine: the Mac (t5), 2026-12-21. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366
Code: branch fix/i366-followups at 67d32049 (worktree t5-366f), python-flint 0.9.0. Every run is one process under nice 10.

- `lc45.*`, `lc50.*`: `b8m_lc.py 4 L0 --outer=arc --rA=2e-6 --rW=2e-6 --lip --lipout=lcL0_lip.json --log=lcL0.log`. Both close
  (ratios at most 1.1 slack) with d0 = 3586305.5 <= 1e7; certified theta 0.0483 at 45, 0.0479 at 50. lc50 is identical to
  `followups/F3_lc_arc_L50.log` apart from the time fields.
- `arcL0_d0.jsonl`: `b8m_scan.py 4 L0 --outer=arc --rA=2e-6 --rW=2e-6 --d0=1e7 --log=...` for L0 50, 45, 40.
- `h8_L0_d0.out`: `b8m_h8.py 4 L0 --log=arcL0_d0.jsonl --outer=arc --rA=2e-6 --rW=2e-6 --d0=1e7`. The bootstrap is re-verified
  and (H8)(ii) is PROVED at 50 (delta_Phi 114.664) and 45 (180.125); NOT PROVED at 40 (358.117 > 200).
