#!/bin/bash
# ntt_time.sh: x86-64 baseline (SSE2) test binaries of multidouble trees, built -j2 at nice 10, then the lib tests timed:
# `series::ntt` three rounds alternating the trees, then the whole lib suite with per-test times (#1122)
{
R=$HOME/Source/i1122; M=$R/md; OUT=$R/raw/I1122-dh370/nttt; mkdir -p $OUT
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS
cd $M; git fetch -q origin perf/relax-forced-inlining perf/relax-forced-inlining-5.1 main 2>&1 | tail -1
for p in "T0 09af079" "T1 bba0002" "T3 356e5cb"; do set -- $p
  [ -d $R/wt_$1 ] || git -C $M worktree add --detach $R/wt_$1 $2 >/dev/null 2>&1
  echo "$1 $(git -C $R/wt_$1 rev-parse --short HEAD)" >> $OUT/trees.txt
done
for V in T0 T1 T3; do
  cd $R/wt_$V
  echo "$(date -u +%T) build $V" >> $OUT/log.txt
  nice -n 10 env CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR=$R/tgt_$V cargo test --release --lib --no-run > $OUT/build_$V.log 2>&1
  echo "$(date -u +%T) build $V exit $?" >> $OUT/log.txt
  grep -o "/deps/multidouble-[0-9a-f]*" $OUT/build_$V.log | head -1 | sed "s|^|$R/tgt_$V/release|" > $OUT/bin_$V.txt
done
for round in 1 2 3; do for V in T0 T1 T3; do
  cd $R/wt_$V
  /usr/bin/time -f "$V round $round wall %e user %U sys %S load $(cut -d' ' -f1 /proc/loadavg)" -a -o $OUT/ntt_times.txt \
    nice -n 10 $(cat $OUT/bin_$V.txt) series::ntt --test-threads=2 > $OUT/ntt_${V}_$round.log 2>&1
done; done
for V in T0 T1; do
  cd $R/wt_$V
  echo "$(date -u +%T) full $V" >> $OUT/log.txt
  RUSTC_BOOTSTRAP=1 /usr/bin/time -f "$V full wall %e user %U sys %S" -a -o $OUT/full_times.txt \
    nice -n 10 $(cat $OUT/bin_$V.txt) -Z unstable-options --report-time --test-threads=4 > $OUT/full_$V.log 2>&1
done
echo "$(date -u +%T) done" >> $OUT/log.txt
exit
}
