#!/bin/bash
# #1156: the gate table's dx 4e-4 references for the cures tried (unmodified, eps 0.9, F3) at D 30.068824; nice 10.
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "vac5 start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # matter tag D dx [options]
  m=$1 tag=$2 D=$3 dx=$4; shift 4
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" code/vac_run.py "$m" "runs/vac_$tag" "$D" "$dx" "$@" \
    > "runs/vac_$tag.log" 2>&1
  echo "vac_$tag exit $? $(date -u '+%H:%M:%S')"
}
( one matter D30_dx4e-4_main 30.068824 4e-4 ) &
( one matter D30_dx4e-4_eps0.9 30.068824 4e-4 --eps=0.9 ) &
( one matter_F3 D30_dx4e-4_F3 30.068824 4e-4 ) &
wait
echo "vac5 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
