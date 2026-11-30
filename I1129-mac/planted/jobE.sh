#!/bin/bash
# jobE.sh TRIGGER TAG SERIES N: once runs_i.txt has TRIGGER, evalA.sh TAG SERIES N (6 h cap)
{
cd "$(dirname "$0")"
n=0; while ! grep -q "$1" runs_i.txt && [ $n -lt 1440 ]; do sleep 15; n=$((n+1)); done
if [ -f "$3" ]; then ./evalA.sh "$2" "$3" "$4"; else echo "== jobE $2: no $3 after its trigger $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; fi
exit
}
