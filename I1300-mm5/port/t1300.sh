#!/bin/zsh -l
# #1300 port (abe5d47e): bit tests in the default and the packed build, then bench_packed and its control
W=$HOME/Source/t5-1300-bench
L=$W/port1300.log
cd $W || exit 1
{
  git checkout -q -- . && git fetch -q origin wip/i1300-lean && git checkout -q --detach origin/wip/i1300-lean
  echo "# start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, $(git rev-parse --short=8 HEAD), load $(sysctl -n vm.loadavg)"
  cd hp
  echo "## default build: cols_ tests"
  RUSTFLAGS="-C target-cpu=native" nice -n 10 cargo test --profile release-dev --lib cols_ 2>&1 | grep -E "^test |test result|panicked|differ"
  echo "## packed build (--cfg hp_lane_series): cols_ tests"
  export RUSTFLAGS="-C target-cpu=native --cfg hp_lane_series"
  nice -n 10 cargo test --profile release-dev --lib cols_ 2>&1 | grep -E "^test |test result|panicked|differ"
  echo "## packed build: bench_packed, $(date -u '+%H:%M:%S'), load $(sysctl -n vm.loadavg)"
  nice -n 10 cargo test --profile release-dev --lib bench_packed -- --ignored --nocapture 2>&1 | grep -E "M=|test result|panicked|differ"
  echo "## control PACK_MUT_ULP"
  PACK_MUT_ULP=1 nice -n 10 cargo test --profile release-dev --lib bench_packed -- --ignored --nocapture 2>&1 | grep -E "test result|panicked|differ" | head -3
  echo "# end $(date -u '+%Y-%m-%d %H:%M:%S') UTC, load $(sysctl -n vm.loadavg)"
} > $L 2>&1
