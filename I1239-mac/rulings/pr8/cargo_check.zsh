#!/bin/zsh
# main's merge gate on the final commit, then the python-feature check of the middle commit; each through the shared lock.
# The crate's sources are touched first: the middle commit shares the final's target dir, and cargo judges freshness by mtime.
LOCK=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/afb99455-a815-419f-becf-38b07aee7d3a/scratchpad/cargo_a.lock
WT=/Users/nathan/Source/octo-1239
C2=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/i1239o/wt_c2
run() {
  local dir=$1; shift
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') $(git -C $dir rev-parse --short HEAD) $dir: $*"
  touch $dir/src/*.rs(N) $dir/src/**/*.rs(N)
  (cd $dir || exit 9; nice -n 10 lockf -k $LOCK env CARGO_BUILD_JOBS=3 "$@" 2>&1 | grep -v '^ *\(Compiling\|Checking\) [^hm]'; exit ${pipestatus[1]})
  local rc=$?
  echo "rc $rc $(date -u '+%H:%M:%S')"
}
run $WT/hp cargo check --locked --all-targets
run $WT/hp/modecount_cx cargo check --locked --all-targets
run $WT/hp cargo check --locked --all-targets --features python
run $C2/hp cargo check --locked --all-targets --features python --target-dir $WT/hp/target
