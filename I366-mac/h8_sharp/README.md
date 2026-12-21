# I366-mac/h8_sharp: (H8)(ii) from #1061's bootstrap h in arc mode, and a rerun of the arc rows 50 and 40

Machine: the Mac (t5), 2026-12-21. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/366

- `p2c_h.jsonl`: the h of #1061's bootstrap in arc mode (`review_366/arc_p2c.py`, raw `I366-mac/arc_review/p2c_arc_*.json`,
  order V, S, beta, c) written as b8m_scan records, one per closing ln n0.
- `h8p_<L0>.out`: `b8m_h8.py 4 <L0> --log=p2c_h.jsonl --outer=arc --rA=2e-6 --rW=2e-6` at main a244b001, for L0 40, 30, 20, 14.
  b8m_h8 first re-verifies h with the certificate's improvement map: that fails at every row (P(h)_S 6.0e5 > h_S 1.9e5 at
  40), so none of these is PROVED. The four deltas at 40 are below their references (delta_Phi 199.37 < 200); at 30
  delta_Phi is 1020.
- `h8_50.out`, `h8_40.out`: the same command with the certificate's own h (`I366-mac/arc_review/base_rows.jsonl`): PROVED
  at 50, NOT PROVED at 40, as in `arc_review/h8_arc_rows.out`.
