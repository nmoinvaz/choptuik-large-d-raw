#!/bin/bash
# #1294 fft test on macm3: D's FFT form against the dense products (hp/fft_dmat_check.py, main 55e8acb2), four commands in order.
# A BAD verdict does not stop the next command. Nothing else may run on the machine: refuse to start beside a rii.py.
set -uo pipefail
export PATH=$HOME/.cargo/bin:$PATH
F=$HOME/Source/choptuik-large-d-raw/I1294-macm3/fft
S=$HOME/Source/scratch-1294/inputs
PY=$HOME/Source/venv-1294/bin/python
A=$S/lift1231_D3.7200_M128.npz
B=$S/small_D3.0140_M192.npz
unset HP_FFT_DMAT
cd $HOME/Source/choptuik-1294/hp
if pgrep -f 'rii.py' > /dev/null; then
  echo "refused: a rii.py is running $(date -u '+%F %H:%M:%S') UTC" >> $F/chain.out
  exit 3
fi
sample() {
  local root=$1
  while kill -0 "$root" 2>/dev/null; do
    P=$(ps -axo pid=,rss=,pcpu=,command= | awk '$4 !~ /caffeinate|nice|time|perl|bash/ && /fft_dmat_check\.py/ {print $1, $2, $3; exit}')
    echo "$(date -u +%H:%M:%S) $(sysctl -n vm.loadavg) free+inactive+spec GB $(vm_stat | awk '/page size/ {ps=$8} /Pages free/ {f=$3} /Pages inactive/ {i=$3} /Pages speculative/ {s=$3} END {printf "%.1f", (f+i+s)*ps/1e9}') cmd pid/rss KB/cpu% ${P:-none} others $(ps -Ao pcpu=,pid=,comm= -r | awk -v p="${P%% *}" '$2!=p' | head -2 | awk '{n=split($3,a,"/"); printf "%s%% %s; ", $1, a[n]}')" >> "$F/sample.log"
    sleep 15
  done
}
: > $F/sample.log
sample $$ &
SP=$!
run() {
  local name=$1 lim=$2
  shift 2
  echo "$name start $(date -u '+%F %H:%M:%S') UTC" >> $F/chain.out
  ps -Ao pcpu=,rss=,comm= -r | head -6 > $F/top_before_$name.txt
  caffeinate -is nice -n 10 /usr/bin/time -l perl -e 'alarm shift; exec @ARGV' $lim $PY fft_dmat_check.py "$@" > $F/$name.log 2>&1
  local rc=$?
  echo "$name end $(date -u '+%F %H:%M:%S') UTC exit $rc" >> $F/chain.out
  echo $rc > $F/$name.exit
}
echo "chain start $(date -u '+%F %H:%M:%S') UTC, $(git -C $HOME/Source/choptuik-1294 rev-parse HEAD), HP_FFT_DMAT '${HP_FFT_DMAT:-}'" >> $F/chain.out
run speed_A 7200 speed $A --match out --plan stored --threads 4 --reps 5
run rate_A 3600 rate $A --match out --plan stored --threads 4 --strict
run speed_B 14400 speed $B --tilt --match out --plan stored --threads 4 --reps 3
run rate_B 10800 rate $B --tilt --match out --plan stored --threads 4 --strict
echo "chain end $(date -u '+%F %H:%M:%S') UTC" >> $F/chain.out
kill $SP 2>/dev/null
