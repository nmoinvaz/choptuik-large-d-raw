#!/bin/bash
# #1129: after jobLad4's step-2 runs end (P2, C2), stop it before its D 2000 a = 4 series (option (a) is out; t5's word).
{
cd "$(dirname "$0")"
n=0; until grep -q "step2 D1000 done" runs_step2.txt || [ $n -ge 2160 ]; do sleep 5; n=$((n+1)); done
grep -q "step2 D1000 done" runs_step2.txt || { echo "== jobStopLad4 gave up after 3 h $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; exit; }
kill 89677 2>/dev/null
sleep 2
pkill -f "ampl_D2000_a4_b326_K1350" 2>/dev/null
echo "== jobLad4 stopped by hand $(date -u '+%Y-%m-%d %H:%M:%S') after its step-2 runs (t5's word: option (a) is out, no new work on the moved join): ampl_D2000_a4_b326_K1350 not run or killed at its start, output unused (jobLad4)" >> runs_i.txt
exit
}
