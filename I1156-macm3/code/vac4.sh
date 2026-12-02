#!/bin/bash
# #1156: bit sensitivity. A = 1e-10 and A = 1e-10 (1 + 1e-9) at D 30.068824 dx 2e-4 (width 1 and 2), and at D 20.043653
# dx 1e-4 and dx 4e-4 (width 1, where the code converges at 4e-4); nice 10, 3 at a time, each capped at 900 s.
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "vac4 start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # tag D dx [options]
  tag=$1 D=$2 dx=$3; shift 3
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" code/vac_run.py matter "runs/vac_$tag" "$D" "$dx" "$@" \
    > "runs/vac_$tag.log" 2>&1
  echo "vac_$tag exit $? $(date -u '+%H:%M:%S')"
}
( one D30_dx2e-4_Ab 30.068824 2e-4 --A=1.0000000001e-10; one D30_dx2e-4_w2_Ab 30.068824 2e-4 --width=2 --A=1.0000000001e-10 ) &
( one D20_dx1e-4_Ab 20.043653 1e-4 --A=1.0000000001e-10 ) &
( one D20_dx4e-4_main 20.043653 4e-4; one D20_dx4e-4_Ab 20.043653 4e-4 --A=1.0000000001e-10 ) &
wait
echo "vac4 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
