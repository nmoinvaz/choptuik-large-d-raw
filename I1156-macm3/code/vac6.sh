#!/bin/bash
# #1156: the rest of the refinement series for the gate graph: D 30.068824 at dx 1e-4 (unmodified, eps 0.9, F3) and
# D 20.043653 at dx 2e-4 (unmodified); nice 10, 4 at a time, each capped at 900 s.
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "vac6 start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # matter tag D dx [options]
  m=$1 tag=$2 D=$3 dx=$4; shift 4
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" code/vac_run.py "$m" "runs/vac_$tag" "$D" "$dx" "$@" \
    > "runs/vac_$tag.log" 2>&1
  echo "vac_$tag exit $? $(date -u '+%H:%M:%S')"
}
( one matter D30_dx1e-4_main 30.068824 1e-4 ) &
( one matter D30_dx1e-4_eps0.9 30.068824 1e-4 --eps=0.9 ) &
( one matter_F3 D30_dx1e-4_F3 30.068824 1e-4 ) &
( one matter D20_dx2e-4_main 20.043653 2e-4 ) &
wait
echo "vac6 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
