#!/bin/bash
# build.sh <A|B>: hp variant release build on mm5 (#1122): the default release profile (fat LTO, one codegen unit), as
# fastmul7-site was built; nice 10, 4 jobs, target-cpu=native, strip off. Logs to ~/Source/i1122/out_<V>/.
# Hand stop: build processes' RSS above 24 GB, or swap above 1.5 GB, kills the build's process group.
{
V=$1
R=$HOME/Source/i1122
OUT=$R/out_$V
export PATH=$HOME/.cargo/bin:$HOME/venv-314/bin:/opt/homebrew/bin:$PATH
PY=$HOME/venv-314/bin/python
mkdir -p $OUT
cd $R/hp_$V/hp || exit 2
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 CARGO_PROFILE_RELEASE_STRIP=false
export CARGO_TARGET_DIR=$R/target_$V PYO3_PYTHON=$PY
[ -e "$CARGO_TARGET_DIR" ] && { echo "$CARGO_TARGET_DIR exists" > $OUT/exit.txt; exit 2; }
LIM_KB=25165824
{ date -u '+start %F %H:%M:%S UTC'; hostname; rustc -V; maturin -V; git -C .. rev-parse HEAD; grep '^multidouble = { git' Cargo.toml | cut -c1-150
  echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS STRIP=$CARGO_PROFILE_RELEASE_STRIP profile=release (fat LTO, CGU 1) nice 10"
  uptime; ps -axo pid,pcpu,rss,etime,command | grep 'form_s.py' | grep -v grep | cut -c1-140; } > $OUT/env.txt
: > $OUT/watch.log
set -m
nice -n 10 /usr/bin/time -l -o $OUT/time.txt maturin build --release -i $PY --out $R/dist_$V > $OUT/build.log 2>&1 &
BPID=$!
PEAK=0
while kill -0 $BPID 2>/dev/null; do
  RSS=$(ps -axo rss,comm | awk '$2 ~ /(rustc|cargo|maturin|clang|\/cc|\/ld|rust-lld)$/ {s+=$1} END{print s+0}')
  SW=$(sysctl -n vm.swapusage | awk '{gsub("M","",$6); print int($6)}')
  [ "$RSS" -gt "$PEAK" ] && PEAK=$RSS
  F=$(ps -axo pcpu,rss,command | grep 'form_s.py' | grep -v grep | awk '{c+=$1; r+=$2} END{printf "form_s cpu%% %d rss_kB %d", c, r}')
  echo "$(date -u +%H:%M:%S) build_rss_kB $RSS swap_MB $SW load $(sysctl -n vm.loadavg | tr -d '{}') $F" >> $OUT/sample.log
  if [ "$RSS" -gt $LIM_KB ] || [ "$SW" -gt 1536 ]; then
    echo "$(date -u +%H:%M:%S) HAND STOP: build rss $RSS kB, swap $SW MB" >> $OUT/watch.log
    kill -TERM -$BPID 2>/dev/null; sleep 5; kill -KILL -$BPID 2>/dev/null
    break
  fi
  sleep 10
done
wait $BPID; rc=$?
set +m
echo "peak build rss (sampled, 10 s) $PEAK kB" >> $OUT/watch.log
echo "exit $rc" > $OUT/exit.txt
date -u '+end %F %H:%M:%S UTC' >> $OUT/env.txt
if [ $rc = 0 ]; then
  W=$(ls $R/dist_$V/*.whl | head -1)
  shasum -a 256 $W > $OUT/wheel.sha256
  mkdir -p $R/site_$V
  $PY -m zipfile -e $W $R/site_$V
  echo "$(PYTHONPATH=$R/site_$V $PY -c 'import hpkernel; print(hpkernel.__file__, hpkernel.isa())' 2>&1)" > $OUT/site.txt
fi
exit
}
