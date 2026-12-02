#!/bin/bash
# #1156: is the seed rounding or truncation? D 30.068824, dx 2e-4 (unmodified code): planted white noise at 1e-14,
# 1e-12, 1e-10 of A at t = 0, and the Gaussian's width 2 and 0.5; 3 at a time at nice 10, each capped at 900 s.
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "vac2 start $(date -u '+%Y-%m-%d %H:%M:%S')"
one() {  # tag [options]
  tag=$1; shift
  perl -e 'alarm shift; exec @ARGV or die' 900 nice -n 10 "$PY" code/vac_run.py matter "runs/vac_$tag" 30.068824 2e-4 "$@" \
    > "runs/vac_$tag.log" 2>&1
  echo "vac_$tag exit $? $(date -u '+%H:%M:%S')"
}
( one D30_dx2e-4_noise1e-14 --noise=1e-14; one D30_dx2e-4_noise1e-12 --noise=1e-12 ) &
( one D30_dx2e-4_noise1e-10 --noise=1e-10; one D30_dx2e-4_w2 --width=2 ) &
( one D30_dx2e-4_w0.5 --width=0.5; one D30_dx2e-4_noise1e-12_s2 --noise=1e-12 --seed=2 ) &
wait
echo "vac2 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
