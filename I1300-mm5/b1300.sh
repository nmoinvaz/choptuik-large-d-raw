#!/bin/zsh -l
# #1300's synthetic bench (packed vs strided scratch on the cols path) at 32635abd, multidouble 10.4.0 from crates.io
W=$HOME/Source/t5-1300-bench
L=$W/bench1300.log
cd $W/hp || exit 1
{
  echo "# start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, $(git rev-parse --short=8 HEAD), $(sysctl -n machdep.cpu.brand_string), load $(sysctl -n vm.loadavg)"
  sed -i '' 's/^multidouble = "=10.3.0"/multidouble = "=10.4.0"/' Cargo.toml
  grep '^multidouble' Cargo.toml | cut -c1-40
  nice -n 10 cargo update -p multidouble --precise 10.4.0 2>&1 | tail -3
  export RUSTFLAGS="-C target-cpu=native --cfg hp_lane_series"
  echo "# build $(date -u '+%H:%M:%S')"
  nice -n 10 cargo test --profile release-dev --lib bench_packed --no-run 2>&1 | tail -3
  echo "# run $(date -u '+%H:%M:%S'), load $(sysctl -n vm.loadavg)"
  nice -n 10 cargo test --profile release-dev --lib bench_packed -- --ignored --nocapture 2>&1 | grep -E "M=|test result|panicked|differ"
  echo "# control PACK_MUT_ULP $(date -u '+%H:%M:%S')"
  PACK_MUT_ULP=1 nice -n 10 cargo test --profile release-dev --lib bench_packed -- --ignored --nocapture 2>&1 | grep -E "test result|panicked|differ" | head -3
  echo "# end $(date -u '+%Y-%m-%d %H:%M:%S') UTC, load $(sysctl -n vm.loadavg)"
} > $L 2>&1
