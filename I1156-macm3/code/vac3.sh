#!/bin/bash
# #1156: rounding or truncation? D 30.068824, dx 2e-4: per-step relative noise eta 1e-15, 1e-14, 1e-13 (matter_noise),
# eta 0 through the same copy (must equal main's run), and width 2 at dx 4e-4 and 1e-4 (main's code); nice 10, 3 at a
# time, each capped at 900 s.
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "vac3 start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # matter tag D dx [options]
  m=$1 tag=$2 D=$3 dx=$4; shift 4
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" code/vac_run.py "$m" "runs/vac_$tag" "$D" "$dx" "$@" \
    > "runs/vac_$tag.log" 2>&1
  echo "vac_$tag exit $? $(date -u '+%H:%M:%S')"
}
( ELL_NOISE_ETA=0 one matter_noise D30_dx2e-4_step0 30.068824 2e-4; ELL_NOISE_ETA=1e-15 one matter_noise D30_dx2e-4_step1e-15 30.068824 2e-4 ) &
( ELL_NOISE_ETA=1e-14 one matter_noise D30_dx2e-4_step1e-14 30.068824 2e-4; ELL_NOISE_ETA=1e-13 one matter_noise D30_dx2e-4_step1e-13 30.068824 2e-4 ) &
( one matter D30_dx4e-4_w2 30.068824 4e-4 --width=2; one matter D30_dx1e-4_w2 30.068824 1e-4 --width=2 ) &
wait
echo "vac3 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
