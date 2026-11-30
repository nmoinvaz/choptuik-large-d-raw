#!/bin/bash
# air_build.sh <base|A|B>: hp variant release build on macbook-air-m3 (#1122): the default release profile (fat LTO, one
# codegen unit) as on mm5; rustc 1.100.0, nice 10, 4 jobs, target-cpu=native, strip off. Logs to ~/Source/i1122/out_<V>/.
# Starts when the 1-min load is under 2 (cap 2 h). Hand stop: memory pressure level 4 (critical, "red"), or swap above
# 8 GB, kills the build's process group.
{
V=$1
R=$HOME/Source/i1122
OUT=$R/out_$V
export PATH=$HOME/.cargo/bin:$R/venv/bin:/opt/homebrew/bin:$PATH
export RUSTUP_TOOLCHAIN=1.100.0
PY=$R/venv/bin/python
mkdir -p $OUT
cd $R/hp_$V/hp || exit 2
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 CARGO_PROFILE_RELEASE_STRIP=false
export CARGO_TARGET_DIR=$R/target_$V PYO3_PYTHON=$PY
[ -e "$CARGO_TARGET_DIR" ] && { echo "$CARGO_TARGET_DIR exists" > $OUT/exit.txt; exit 2; }
T0=$(date +%s)
while :; do
  L=$(sysctl -n vm.loadavg | awk '{print $2}')
  awk -v l=$L 'BEGIN{exit !(l<2)}' && break
  [ $(( $(date +%s) - T0 )) -gt 7200 ] && { echo "load stayed above 2 for 2 h" > $OUT/exit.txt; exit 3; }
  sleep 20
done
{ date -u '+start %F %H:%M:%S UTC'; hostname; rustc -V; maturin -V; git -C .. rev-parse HEAD; grep '^multidouble = { git' Cargo.toml | cut -c1-150
  echo "RUSTFLAGS=$RUSTFLAGS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS STRIP=$CARGO_PROFILE_RELEASE_STRIP profile=release (fat LTO, CGU 1) nice 10"
  uptime; echo "waited $(( $(date +%s) - T0 )) s for load < 2"; sysctl -n kern.memorystatus_vm_pressure_level vm.swapusage; pmset -g therm 2>&1 | head -4
  ps -axo pcpu,rss,command | sort -nr | head -4 | cut -c1-120; } > $OUT/env.txt
: > $OUT/watch.log
set -m
nice -n 10 /usr/bin/time -l -o $OUT/time.txt maturin build --release -i $PY --out $R/dist_$V > $OUT/build.log 2>&1 &
BPID=$!
PEAK=0
while kill -0 $BPID 2>/dev/null; do
  RSS=$(ps -axo rss,comm | awk '$2 ~ /(rustc|cargo|maturin|clang|\/cc|\/ld|rust-lld)$/ {s+=$1} END{print s+0}')
  SW=$(sysctl -n vm.swapusage | awk '{gsub("M","",$6); print int($6)}')
  PL=$(sysctl -n kern.memorystatus_vm_pressure_level)
  [ "$RSS" -gt "$PEAK" ] && PEAK=$RSS
  echo "$(date -u +%H:%M:%S) build_rss_kB $RSS swap_MB $SW pressure $PL load $(sysctl -n vm.loadavg | tr -d '{}') $(pmset -g therm 2>&1 | grep -E 'CPU_Speed_Limit' | tr -d ' ')" >> $OUT/sample.log
  if [ "$PL" -ge 4 ] || [ "$SW" -gt 8192 ]; then
    echo "$(date -u +%H:%M:%S) HAND STOP: pressure level $PL, build rss $RSS kB, swap $SW MB" >> $OUT/watch.log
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
  # smoke: every module the checks import
  echo "$(HP_DIR=$R/hp_A/hp PYTHONPATH=$R/site_$V:$R/hp_A/hp $PY -c 'import hpkernel, multidouble, numpy, mpmath, scipy; from form_s import make_solver_s; from octo_corrector import load_o; print("imports ok", multidouble.__file__)' 2>&1 | tail -3)" > $OUT/smoke.txt
fi
exit
}
