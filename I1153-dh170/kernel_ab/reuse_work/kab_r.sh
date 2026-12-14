#!/bin/bash
# R = 2ea9fb0f (wip/reuse-ab): waits for the G unit, then reuse_ and cols_ tests, low-memory build, timings M9 R M9 R R M9, LBR perf of R; beside job 2
K=~/Source/choptuik-large-d-raw/I1153-dh170/kernel_ab/reuse_work
P=~/Source/i1274-scratch/perf
while systemctl --user is-active -q kabg; do sleep 30; done
echo "$(date -u +%R) kabg ended, start"
cd ~/Source/choptuik-kab-r/hp
for t in reuse_ cols_; do
  echo "$(date -u +%R) test $t start"
  RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 /usr/bin/time -v nice -n 10 cargo test --locked --profile release-dev --lib $t -- --nocapture > $K/test_r_$t.log 2> $K/test_r_$t.err
  rc=$?; echo "$(date -u +%R) test $t exit $rc"
  if [ $rc -ne 0 ]; then echo "TEST $t FAILED, stopping"; exit 1; fi
done
cd ~/Source/choptuik-kab-r
source ~/Source/venv-kab-r/bin/activate
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=4
echo "$(date -u +%R) build r start"
/usr/bin/time -v nice -n 10 bash hp/build.sh > $K/build_r.log 2> $K/build_r.err
rc=$?; echo "$(date -u +%R) build r exit $rc"
deactivate
if [ $rc -ne 0 ]; then echo "BUILD FAILED, stopping"; exit 1; fi
n=0
for b in M9 R M9 R R M9; do
  n=$((n+1)); l=${b,,}
  cd ~/Source/choptuik-kab-$l/hp
  echo "$(date -u +%R) run $n build $b load $(cut -d' ' -f1-3 /proc/loadavg)"
  ~/Source/venv-kab-$l/bin/python step_timing_check.py --driver=installed --threads 4 --reps 6 > $K/time_${n}_$b.log 2>&1
  rc=$?
  echo "$(date -u +%R) run $n build $b exit $rc"
done
cd ~/Source/choptuik-kab-r/hp
echo "$(date -u +%R) R record start load $(cut -d' ' -f1-3 /proc/loadavg)"
mkdir -p $K/callgraph
perf record -e cycles:u --user-callchains --call-graph=lbr -F 999 -o $P/R_cg.data -- ~/Source/venv-kab-r/bin/python step_timing_check.py --driver=installed --threads=4 --reps=3 > $P/R_cg_run.log 2> $K/callgraph/R_record.err
echo "$(date -u +%R) R record exit $?"
R="perf report -i $P/R_cg.data --no-children --call-graph=callee,0.5 --max-stack=6 --stdio"
$R -S __memmove_avx_unaligned_erms > $K/callgraph/R_memmove_callers.txt 2>/dev/null
perf report -i $P/R_cg.data --no-children --call-graph=callee,0.02 --max-stack=6 -S __memset_avx2_unaligned_erms --stdio > $K/callgraph/R_memset_callers.txt 2>/dev/null
$R --symbol-filter=extend_with > $K/callgraph/R_extend_with_callers.txt 2>/dev/null
perf report -i $P/R_cg.data --no-children --sort symbol --stdio -g none | head -60 > $K/callgraph/R_top.txt 2>/dev/null
echo "$(date -u +%R) R reports done"
