#!/bin/bash
# part 1 of #1189: every run of planted_dinf_w67.py (the real data, T1-T6 at seeds 1-3, T6 at 1e-3 seed 2), ten at a time
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
PY=/c/Users/nathan/Source/venv-i1169/Scripts/python.exe
OUT=/d/choptuik-i1098-logs/i1189_part1
cd /d/choptuik-i1178g/hp || exit 1
echo "$(date -u '+%H:%M:%S') start commit $(git rev-parse --short=9 HEAD)" >> $OUT/steps.log
jobs="real:1 T1:1 T2:1 T3:1 T4:1 T5:1 T6:1 T1:2 T2:2 T3:2 T4:2 T5:2 T6:2 T1:3 T2:3 T3:3 T4:3 T5:3 T6:3 T6big:2"
for j in $jobs; do echo $j; done | xargs -P 10 -I{} bash -c 'j={}; n=${j%%:*}; s=${j##*:}; t0=$(date +%s); '"$PY"' -X utf8 planted_dinf_w67.py run $n $s --out='"$OUT"' > '"$OUT"'/${n}_s${s}.log 2>&1; echo "$(date -u +%H:%M:%S) $n seed $s exit $? after $(( $(date +%s) - t0 )) s" >> '"$OUT"'/steps.log'
echo "$(date -u '+%H:%M:%S') all runs ended" >> $OUT/steps.log
touch $OUT/runs.done
