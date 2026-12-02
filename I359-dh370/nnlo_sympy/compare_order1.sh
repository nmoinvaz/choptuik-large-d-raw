#!/bin/bash
# #359 run A: its order-1 lines against expand_fast.py's (must be identical) and against the free-f run's (the
# control, must differ). Arguments: run A's log, expand_fast's f = const log, expand_fast's free-f log (the last two are
# solver/supercrit/logs/expand_fast_K2_zero_fconst.log and expand_fast_K2_zero.log of the code repository's main).
{
a=$1 fast=$2 free=$3
diff <(grep '^order 1' "$a") <(grep '^order 1' "$fast") > /dev/null; s=$?
echo "run A order-1 lines vs expand_fast f = const: diff exit $s (0 = identical, required)"
diff <(grep '^order 1' "$a") <(grep '^order 1' "$free") > /dev/null; c=$?
echo "control, run A vs expand_fast free f: diff exit $c (1 = differ, required)"
echo "lines compared: $(grep -c '^order 1' "$a")"
[ $s -eq 0 ] && [ $c -eq 1 ] && { echo PASS; exit 0; }
echo FAIL; exit 1
}
