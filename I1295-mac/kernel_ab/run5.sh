#!/bin/bash
# tilted Newton step on W37 (M 320, stored plan, valley match), 4 threads: before 37da2258 (venv-1239s),
# after it (bench-lowd/venv-base, 9781a75f), and near main (venv-fft, FFT off); palindrome order
cd ~/Source/choptuik-tiltcols/hp || exit 9
unset HP_FFT_DMAT
O=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/kab/tilt
mkdir -p $O
ST=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/kab/w37/nh30975h22w_D3.009750_M320.npz
n=0
for k in old mid main main mid old; do
  n=$((n+1))
  case $k in old) P=~/Source/venv-1239s/bin/python;; mid) P=~/Source/bench-lowd/venv-base/bin/python;; main) P=~/Source/venv-fft/bin/python;; esac
  echo "=== $k $n $(date -u '+%H:%M:%S') load $(sysctl -n vm.loadavg)"
  /usr/bin/time -l nice -n 10 timeout 5400 $P i1295/bench_step.py step $O/${k}_$n $ST --threads 4 --plan stored --allow_unraw 2>&1 | grep -E "newton|call|jacobian|Error|error|Traceback|real|user|maximum resident" | tail -8
  echo "rc ${PIPESTATUS[0]}"
done
echo "=== end $(date -u '+%H:%M:%S')"
