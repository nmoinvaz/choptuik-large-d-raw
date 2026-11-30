#!/bin/bash
# ntt_time3.sh: the gated rule (N24, 713da19): series::ntt on generic x86-64 (SSE2) against T0/T3, and on a native build
# (target-cpu=native: avx2 holds) against the forced base; per-test times
{
R=$HOME/Source/i1122; M=$R/md; OUT=$R/raw/I1122-dh370/nttt
while systemctl --user is-active --quiet i1122-ntt; do sleep 20; done
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS
cd $M; git fetch -q origin wip/i1122-n24-main 2>&1 | tail -1
[ -d $R/wt_T5 ] || git -C $M worktree add --detach $R/wt_T5 713da19 >/dev/null 2>&1
echo "T5 $(git -C $R/wt_T5 rev-parse --short HEAD)" >> $OUT/trees.txt
b() { # tree tag [flags]
  cd $R/wt_$1; local V=$2; shift 2
  echo "$(date -u +%T) build $V" >> $OUT/log.txt
  RUSTFLAGS="$*" nice -n 10 env CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR=$R/tgt_$V cargo test --release --lib --no-run > $OUT/build_$V.log 2>&1
  echo "$(date -u +%T) build $V exit $?" >> $OUT/log.txt
  grep -o "/deps/multidouble-[0-9a-f]*" $OUT/build_$V.log | head -1 | sed "s|^|$R/tgt_$V/release|" > $OUT/bin_$V.txt
}
b T5 T5
b T0 T0n -C target-cpu=native
b T5 T5n -C target-cpu=native
t() { # tag tree round
  cd $R/wt_$2
  RUSTC_BOOTSTRAP=1 /usr/bin/time -f "$1 round $3 wall %e user %U sys %S load $(cut -d' ' -f1 /proc/loadavg)" -a -o $OUT/ntt3_times.txt \
    nice -n 10 $(cat $OUT/bin_$1.txt) series::ntt --test-threads=2 -Z unstable-options --report-time > $OUT/ntt3_${1}_$3.log 2>&1
}
for round in 1 2 3; do t T0 T0 $round; t T3 T3 $round; t T5 T5 $round; t T0n T0 $round; t T5n T5 $round; done
echo "$(date -u +%T) ntt3 done" >> $OUT/log.txt
exit
}
