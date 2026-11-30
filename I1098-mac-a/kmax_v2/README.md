# I1098-mac-a/kmax_v2: the kmax rule for patched tails, its planted test and D 20000's reading

Machine: Nathan's Mac (coordinator). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1098

`tools/kmax_rule.py` v2 takes harmonic k's own change as c_k = P_k - P_(k-2), with P_k = Delta after k's accepted steps
plus the pending dDelta at k's release. On an unpatched tail this is v1's c_k to within the pendings. On a patched tail
(patch_held2.py), where h17..h23 are released with no step, it is the move of the pending. When |c21| and |c23| are both
at or below --floor 1e-27, r is not measured and kmax 23 suffices if h23 took no step.

- `planted.log`: `tools/kmax_rule_planted.py` on 7 synthetic tails (2 geometric, 1 patched at noise, 4 controls that
  must extend) and the 11 stored tails of `ladder_records/`, where v2 must give v1's verdict (`tools/kmax_rule_v1.py`,
  the v1 script) with |r_v2 - r_v1| < 0.001. 18 of 18 pass. With the floor clause's step test removed, the control
  "h23 took a step" fails (6 of 7).
- `D20000.log`: v2 on `I1098-mm5/ladder/D20000/tail_nk/release_ls.jsonl`: c19 +5.9e-30, c21 +6.1e-30, c23 -1.0e-29,
  all under the floor; kmax 23 suffices (exit 0).
- `D20000_floor1e-31_control.log`: the same log at --floor 1e-31 must extend (exit 2): r 1.04, the ratio of two noise
  terms.
