# I364-b3hyps-sprite: the named hypotheses of Theorem B(3) and their review

Machine: Fly sprite choptuik-sprite1, x86-64 Linux, python-flint 0.9.0; b3chk_*.log on a MacBook Air (arm64)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364

- `author/`: records and exit codes of solver/proof/b3_hyps_check.py (proof/B3_hyps.md).
- `review/`: logs of solver/proof/b3_hyps_review.py, of the author's program rerun, and of b7_M3.py and b7_M3_check.py with the new constants
  (proof/B3_hyps_review.md). `rerun_b3_hyps_review.txt`: five checks and thirteen controls run again.
- `b3chk_L.log`: b3_chain_check.py check on the run of I364-b3chain-sprite with the theorem's ln n0 set to L. It passes for L = 100 to 102.5 and
  refuses 99.5.
