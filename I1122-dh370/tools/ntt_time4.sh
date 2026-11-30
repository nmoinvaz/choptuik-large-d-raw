#!/bin/bash
# ntt_time4.sh: series::ntt user CPU time on dh370 (#1122). Native (target-cpu=native, avx2 holds): forced base T0 against the
# gated rule T5 (713da19). Generic x86-64 (SSE2): T0, T3 (356e5cb, forced) and T5. The load of the machine is not ours, so the
# measure is user CPU seconds (/usr/bin/time %U) of the three tests together, 3 test threads, two rounds.
{
R=$HOME/Source/i1122; OUT=$R/raw/I1122-dh370/nttt
unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS
b() { # tree tag [flags]
  cd $R/wt_$1; local V=$2; shift 2
  [ -s $OUT/bin_$V.txt ] && [ -x "$(cat $OUT/bin_$V.txt)" ] && return
  echo "$(date -u +%T) build $V" >> $OUT/log.txt
  RUSTFLAGS="$*" nice -n 10 env CARGO_BUILD_JOBS=2 CARGO_TARGET_DIR=$R/tgt_$V cargo test --release --lib --no-run > $OUT/build_$V.log 2>&1
  echo "$(date -u +%T) build $V exit $?" >> $OUT/log.txt
  grep -o "/deps/multidouble-[0-9a-f]*" $OUT/build_$V.log | head -1 | sed "s|^|$R/tgt_$V/release|" > $OUT/bin_$V.txt
}
M=$R/md; git -C $M fetch -q origin wip/i1122-n24-main 2>&1 | tail -1
[ -d $R/wt_T5 ] || git -C $M worktree add --detach $R/wt_T5 713da19 >/dev/null 2>&1
echo "T5 $(git -C $R/wt_T5 rev-parse --short HEAD)" >> $OUT/trees.txt
b T5 T5
b T0 T0n -C target-cpu=native
b T5 T5n -C target-cpu=native
t() { # tag tree round
  cd $R/wt_$2
  RUSTC_BOOTSTRAP=1 /usr/bin/time -f "$1 round $3 wall %e user %U sys %S load $(cut -d' ' -f1 /proc/loadavg)" -a -o $OUT/ntt4_times.txt \
    nice -n 10 $(cat $OUT/bin_$1.txt) series::ntt --test-threads=3 -Z unstable-options --report-time > $OUT/ntt4_${1}_$3.log 2>&1
  echo "$(date -u +%T) $1 round $3 exit $?" >> $OUT/log.txt
}
for round in 1 2; do t T0n T0 $round; t T5n T5 $round; t T0 T0 $round; t T5 T5 $round; t T3 T3 $round; done
echo "$(date -u +%T) ntt4 done" >> $OUT/log.txt
exit
}
