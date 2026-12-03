#!/bin/bash
# #1146: D 50000's h21 outer 0 scored by the stop rule's lines (no pre-registered band). Run from I1146-mac/ with the stop rule's D 50000 log
# (live_0303b/run_0303b/ copied to a fresh directory and run with run_stop_rule.sh on the input tree of build_root_0303b.sh) as the one argument.
#   bash live_0303b/run_h21_outer0.sh <stop_rule_D50000.log> [--mutate]
{
RULE=${1:?stop_rule_D50000.log}; shift
L=live_0303b/D50000_live_0303b
python3 -I live_0303b/h21_outer0.py $L/nk.jsonl $L/release_ls.jsonl $L/rls.log live_0303b/far_shifts_D50000_0303b.csv far_shifts.csv "$RULE" "$@"
exit
}
