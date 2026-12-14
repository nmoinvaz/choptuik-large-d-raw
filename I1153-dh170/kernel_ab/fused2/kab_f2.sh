#!/bin/bash
# F2 = 441d6f30c: cols_ bit test, low-memory build, timings Y F2 F F2 Y F (+ X X), perf record and annotate of F2; beside job 2
K=~/Source/choptuik-large-d-raw/I1153-dh170/kernel_ab/fused2
P=~/Source/i1274-scratch/perf
cd ~/Source/choptuik-kab-f2/hp
echo "$(date -u +%R) test start"
RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 /usr/bin/time -v nice -n 10 cargo test --locked --profile release-dev --lib cols_ -- --nocapture > $K/test_f2.log 2> $K/test_f2.err
rc=$?; echo "$(date -u +%R) test exit $rc"
if [ $rc -ne 0 ]; then echo "TEST FAILED, stopping"; exit 1; fi
cd ~/Source/choptuik-kab-f2
source ~/Source/venv-kab-f2/bin/activate
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=4
echo "$(date -u +%R) build start"
/usr/bin/time -v nice -n 10 bash hp/build.sh > $K/build_f2.log 2> $K/build_f2.err
rc=$?; echo "$(date -u +%R) build exit $rc"
deactivate
if [ $rc -ne 0 ]; then echo "BUILD FAILED, stopping"; exit 1; fi
n=0
for b in Y F2 F F2 Y F X X; do
  n=$((n+1))
  case $b in X) w=choptuik-1274; v=venv-1274;; *) w=choptuik-kab-${b,,}; v=venv-kab-${b,,};; esac
  cd ~/Source/$w/hp
  echo "$(date -u +%R) run $n build $b load $(cut -d' ' -f1-3 /proc/loadavg)"
  ~/Source/$v/bin/python step_timing_check.py --driver=installed --threads 4 --reps 6 > $K/time_${n}_$b.log 2>&1
  echo "$(date -u +%R) run $n build $b exit $?"
done
cd ~/Source/choptuik-kab-f2/hp
perf record -e cycles:u -F 999 -o $P/F2_flat.data -- ~/Source/venv-kab-f2/bin/python step_timing_check.py --driver=installed --threads=4 --reps=3 > $P/F2_flat_run.log 2> $K/F2_record.err
echo "$(date -u +%R) F2 record exit $?"
S='<_hpkernel::model::Dss<10> as multishoot::equations::Equations<10>>::taylor_coeffs::<multidouble::dual::plain::Fun<multidouble::simd::backend::Avx2, 4>>'
perf report -i $P/F2_flat.data --no-children --sort symbol --stdio | head -60 > $K/F2_top.txt
perf annotate -i $P/F2_flat.data --stdio --no-source -s "$S" > $K/F2_annotate.txt 2> $K/F2_annotate.err
echo "$(date -u +%R) F2 annotate exit $?"
