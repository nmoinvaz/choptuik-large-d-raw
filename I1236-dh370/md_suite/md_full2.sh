#!/bin/bash
# md_full.sh with the grep/head filters removed and taskset dropped (all 12 cpus); every line goes to the log
cd ~/Source/multidouble-dd
D=~/Source/i1236-raw-stage/I1236-dh370/md_suite
T="nice -n 10"
rc=0
run() {
  tag=$1; shift
  echo "=== $tag: $*" | tee -a $D/md_suite.log
  date -u '+%F %T' | tee -a $D/md_suite.log
  "$@" > $D/$tag.log 2>&1
  e=$?
  echo "exit $e" >> $D/$tag.log
  echo "$tag exit $e" | tee -a $D/md_suite.log
  date -u '+%F %T' | tee -a $D/md_suite.log
  [ $e -ne 0 ] && rc=1
}
run default $T cargo test --release
run avx2 $T env RUSTFLAGS="-C target-feature=+avx2,+fma" cargo test --release --target-dir target-avx2
run native $T env RUSTFLAGS="-C target-cpu=native" cargo test --release --target-dir target-native
run portable $T cargo test --release --features portable --target-dir target-portable
echo "=== done rc=$rc" | tee -a $D/md_suite.log
date -u '+%F %T' | tee -a $D/md_suite.log
exit $rc
