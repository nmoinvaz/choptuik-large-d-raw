#!/bin/bash
# #1156: near-vacuum runs at D 30.068824, dx 2e-4 (unmodified code, then one ingredient changed at a time), and
# D 20.043653, dx 1e-4; 3 at a time at nice 10, each capped at 900 s.
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "vac1 start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # matter tag D dx [options]
  m=$1 tag=$2 D=$3 dx=$4; shift 4
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" code/vac_run.py "$m" "runs/vac_$tag" "$D" "$dx" "$@" \
    > "runs/vac_$tag.log" 2>&1
  echo "vac_$tag exit $? $(date -u '+%H:%M:%S')"
}
( one matter D30_dx2e-4_main 30.068824 2e-4; one matter D30_dx2e-4_eps0 30.068824 2e-4 --eps=0;
  one matter D30_dx2e-4_eps0.9 30.068824 2e-4 --eps=0.9 ) &
( one matter D30_dx2e-4_cfl0.1 30.068824 2e-4 --cfl=0.1; one matter_F3 D30_dx2e-4_F3 30.068824 2e-4 ) &
( one matter D20_dx1e-4_main 20.043653 1e-4; one matter D20_dx1e-4_eps0 20.043653 1e-4 --eps=0 ) &
wait
echo "vac1 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
