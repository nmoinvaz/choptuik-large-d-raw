#!/bin/bash
# #1146: D 50000's h19 outer 0 scored against the pre-registration. Run from I1146-mac/ with the stop rule's D 50000 log
# (live_0303/run_0303/ copied to a fresh directory and run with run_stop_rule.sh, as in README.md) as the one argument.
#   bash live_0303/run_h19_outer0.sh <stop_rule_D50000.log> [--mutate]
{
RULE=${1:?stop_rule_D50000.log}; shift
L=live_0303/D50000_live_0303
python3 -I live_0303/h19_outer0.py $L/nk.jsonl $L/release_ls.jsonl $L/rls.log live_0303/far_shifts_D50000_0303.csv live_0203b/h19_prediction.out "$RULE" "$@"
exit
}
