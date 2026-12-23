#!/bin/bash
# #1326 at D 8000: the control, and the search only when the control's verdict is PASS. LAST is the search's stop, two days
# after the first solve (2026-12-22 08:55 UTC); each solve's cap is cut to what is left of it.
{
cd "$(dirname "$0")"; export HP=C:/Users/nathan/Source/choptuik-second/hp PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
LAST=$(date -u -d '2026-12-24 08:55' +%s); hours() { h=$(( (LAST - $(date +%s)) / 3600 )); [ $h -lt $1 ] && echo $h || echo $1; }
T=${THREADS:-8}
bash second.sh known 8000 260 $T $(hours 24) 1.6450 1.6454 1.645190212271047273404497925102653469013
grep -q '^VERDICT known D 8000: PASS' known_D8000/run.log || exit 2
bash second.sh second 8000 260 $T $(hours 24) 1.4978 1.4983
grep '^VERDICT' second_D8000/run.log
exit
}
