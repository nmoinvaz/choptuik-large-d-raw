#!/bin/bash
# the 12-10 kernel (venv-1239s) and main's (venv-fft, FFT off), alternated: bench_step at M 256 (highm15_D3.7000, untilted, own plan), 4 threads
cd ~/Source/choptuik-tiltcols/hp || exit 9
unset HP_FFT_DMAT
O=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/kab/m256
mkdir -p $O
ST=~/Source/choptuik-large-d/hp/data/lowD_states/highm15_D3.7000_M256.npz
n=0
for k in old fft old fft; do
  n=$((n+1))
  case $k in old) P=~/Source/venv-1239s/bin/python;; fft) P=~/Source/venv-fft/bin/python;; esac
  echo "=== $k $n $(date -u '+%H:%M:%S') load $(sysctl -n vm.loadavg)"
  /usr/bin/time -l nice -n 10 timeout 3600 $P i1295/bench_step.py step $O/${k}_$n $ST --threads 4 --no_tilt --plan own --allow_unraw 2>&1 | grep -E "newton|call|Error|error|Traceback|real|user|maximum resident" | tail -8
  echo "rc ${PIPESTATUS[0]}"
done
echo "=== end $(date -u '+%H:%M:%S')"
