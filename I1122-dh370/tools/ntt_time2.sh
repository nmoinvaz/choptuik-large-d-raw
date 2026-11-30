#!/bin/bash
# ntt_time2.sh: after ntt_time.sh ends, build C31 (aa0ed69) as T4 and time series::ntt, T0 against T4, with per-test times
{
R=$HOME/Source/i1122; M=$R/md; OUT=$R/raw/I1122-dh370/nttt
while systemctl --user is-active --quiet i1122-ntt; do sleep 20; done
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS
cd $M; git fetch -q origin wip/i1122-c31-main 2>&1 | tail -1
[ -d $R/wt_T4 ] || git -C $M worktree add --detach $R/wt_T4 aa0ed69 >/dev/null 2>&1
echo "T4 $(git -C $R/wt_T4 rev-parse --short HEAD)" >> $OUT/trees.txt
cd $R/wt_T4
echo "$(date -u +%T) build T4" >> $OUT/log.txt
nice -n 10 env CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR=$R/tgt_T4 cargo test --release --lib --no-run > $OUT/build_T4.log 2>&1
echo "$(date -u +%T) build T4 exit $?" >> $OUT/log.txt
grep -o "/deps/multidouble-[0-9a-f]*" $OUT/build_T4.log | head -1 | sed "s|^|$R/tgt_T4/release|" > $OUT/bin_T4.txt
for round in 1 2 3; do for V in T0 T4; do
  cd $R/wt_$V
  RUSTC_BOOTSTRAP=1 /usr/bin/time -f "$V round $round wall %e user %U sys %S load $(cut -d' ' -f1 /proc/loadavg)" -a -o $OUT/ntt2_times.txt \
    nice -n 10 $(cat $OUT/bin_$V.txt) series::ntt --test-threads=2 -Z unstable-options --report-time > $OUT/ntt2_${V}_$round.log 2>&1
done; done
echo "$(date -u +%T) ntt2 done" >> $OUT/log.txt
exit
}
