#!/bin/bash
# #1146: D 50000's h23 outer 0 scored by the stop rule's formulas (no registered band). Run from I1146-mac/. Arguments: the stop rule's D 50000 log with
# h23 in (live_0303c/run_0303c/ copied to a fresh directory and run with run_stop_rule.sh on the tree of build_root_0303c.sh) and the one
# after h21 (live_0303b/run_0303b/stop_rule_D50000.log, kept in the repository).
#   bash live_0303c/run_h23_outer0.sh <stop_rule_D50000.log> [--mutate]
{
RULE=${1:?stop_rule_D50000.log}; shift
L=live_0303c/D50000_live_0303c
python3 -I live_0303c/h23_outer0.py $L/nk.jsonl $L/release_ls.jsonl $L/rls.log live_0303c/far_shifts_D50000_0303c.csv far_shifts.csv "$RULE" \
  live_0303b/run_0303b/stop_rule_D50000.log "$@"
exit
}
