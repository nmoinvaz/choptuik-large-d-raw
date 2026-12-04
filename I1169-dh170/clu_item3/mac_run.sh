#!/bin/bash
# mac_run.sh: two points of #473's D 30.0688 M64 evals (made on macOS by bfe5fd54) whose det M head differs in bits from
# dh170's Linux runs, run on this machine with two modules, and the plan they run on:
#   arg point   lambda 1.0877727272727267+4.79811235253509i  arg det   stored 0x1.b634323559aa0p+0   dh170 ...58aa0p+0
#   pmin point  lambda 4.047931818181818+4.79811235253509i   min|u_kk| stored 0x1.bd344c627b4f8p-15  dh170 ...b4f7p-15
# modules: b473, the modecount_cx of bfe5fd54 (multidouble 4.0.0, libm hypot, ln, atan2: the commit that made the stored
# file), and v1, hp 90fa4f57's modecount_cx on multidouble 6.4.0 plus the libm-free hypot, ln and atan2 of b96e7ba
# (item3_640_clu.patch, applied to the 6.4.0 tag). Both are driven by their own commit's Python (modecount_common.py) on the
# hpkernel of PY, which makes the plan (libm powf) and the Taylor segments the matrix is built on.
#
#   PY=<venv python> HP=<hp checkout> RAW=<raw-data clone> WORK=<new dir> OUT=<new dir> ./mac_run.sh [setup|build|libm|run|all]
#
# PY is the venv python that has hpkernel (main's: dh170's was built from f3ef2182, whose hp/src, hp/python and Cargo.toml
# equal main's), numpy and mpmath, with cargo on PATH; HP is a git checkout of choptuik-large-d that has both commits (git
# fetch first); RAW is a clone of choptuik-large-d-raw (the two stored files only); WORK holds the worktrees and the
# multidouble clone; OUT
# receives the logs and json (a task folder of the raw clone, to be pushed). MD_URL gives another remote for multidouble
# (default SSH), JOBS the cargo jobs (default 4). Each stage skips what is already done and refuses to overwrite an output.
# `libm` runs libm_probe.py: this platform's hypot, ln and atan2 (the functions 6.4.0's clu_logdet takes from libm) against
# the correctly rounded value and against dh170's glibc outputs (libm_linux.json), on inputs no libm call makes.
# `run` first compares the plan with dh170's (plan_compare.py: PLAN EQUAL or PLAN DIFFERS with the ends): if it differs,
# the det values below it are on another plan and are read with that, not against the stored value alone.
set -eu
: "${PY:?}" "${HP:?}" "${RAW:?}" "${WORK:?}" "${OUT:?}"
here=$(cd "$(dirname "$0")" && pwd)
stage=${1:-all}
state=$RAW/I609-macm3/states/modecount_state_D30.0688_M64.npz
evals=$RAW/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl
points=1.0877727272727267,4.79811235253509:4.047931818181818,4.79811235253509
md=$WORK/multidouble-640
export VIRTUAL_ENV=$(cd "$(dirname "$PY")/.." && pwd)
export PATH=$VIRTUAL_ENV/bin:$PATH
export CARGO_BUILD_JOBS=${JOBS:-4}
mkdir -p "$WORK" "$OUT"

setup() {
  [ -d "$WORK/cx-b473" ] || git -C "$HP" worktree add --detach "$WORK/cx-b473" bfe5fd54
  [ -d "$WORK/cx-v1" ] || git -C "$HP" worktree add --detach "$WORK/cx-v1" 90fa4f57
  if [ ! -d "$md" ]; then
    git clone -q "${MD_URL:-git@github.com:nmoinvaz/multidouble.git}" "$md"
    git -C "$md" checkout -q 6.4.0
    git -C "$md" apply "$here/item3_640_clu.patch"
  fi
  # the patch is src/linalg.rs only: the tree is b96e7ba's
  git -C "$md" diff --stat | tail -n 1
  grep -q '^\[patch.crates-io\]' "$WORK/cx-v1/hp/modecount_cx/Cargo.toml" ||
    printf '\n[patch.crates-io]\nmultidouble = { path = "%s" }\n' "$md" >> "$WORK/cx-v1/hp/modecount_cx/Cargo.toml"
}

build() {
  for v in b473 v1; do
    cx=$WORK/cx-$v/hp
    ls "$cx"/modecount_cx/build/modecount_cx.*so >/dev/null 2>&1 && { echo "$v: built"; continue; }
    # the pinned crates come from crates.io; the build itself is offline. V1's lock changes (the patched crate has no
    # registry source), so it cannot be --locked
    (cd "$cx/modecount_cx" && if [ "$v" = v1 ]; then cargo fetch; else cargo fetch --locked; fi)
    (cd "$cx" && /usr/bin/time -p bash modecount_build.sh)
  done
}

libm() {
  [ -e "$OUT/libm.json" ] && { echo "$OUT/libm.json exists"; return; }
  "$PY" -I "$here/libm_probe.py" 20000 1 --against="$here/libm_linux.json" --out="$OUT/libm.json" 2>&1 |
    tee "$OUT/libm_probe.log" || true
  echo "libm_probe exit ${PIPESTATUS[0]}" | tee -a "$OUT/libm_probe.log"
}

run() {
  "$PY" -I -c "import hpkernel, numpy, mpmath, platform; print('hpkernel', hpkernel.__file__); print('numpy', numpy.__version__, platform.platform())"
  ls -l "$("$PY" -I -c 'import hpkernel, os; print(os.path.dirname(hpkernel.__file__))')"/*.so
  [ -e "$OUT/plan.json" ] || "$PY" -I "$here/plan_probe.py" "$WORK/cx-v1/hp" "$state" "$OUT/plan.json" --M=64 2>&1 | tee "$OUT/plan.log"
  echo "dh170 plan (Linux x86-64, hpkernel of f3ef2182): sha256 49ee78f3ef229818, 33 ends, segments per node [8, 6, 6, 6, 7]"
  "$PY" -I "$here/plan_compare.py" "$here/plan_d30m64_v0.json" "$OUT/plan.json" 2>&1 | tee "$OUT/plan_compare.log" || true
  for v in b473 v1; do
    [ -e "$OUT/det_$v.json" ] && { echo "$OUT/det_$v.json exists"; continue; }
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 "$PY" -I "$here/sample_det.py" "$WORK/cx-$v/hp" "$state" "$evals" \
      "$OUT/det_$v.json" --M=64 --points=$points --matrix 2>&1 | tee "$OUT/det_$v.log" || true
  done
  echo
  echo "== plan"; grep -h '^PLAN' "$OUT/plan_compare.log"
  for v in b473 v1; do
    echo "== $v"; grep -h '  lambda \|arg det\|pmin\|matrix sha' "$OUT/det_$v.log" | cut -c1-200
  done
  [ -e "$OUT/libm_probe.log" ] && { echo "== libm"; grep -h 'differs\|control\|exit' "$OUT/libm_probe.log" | cut -c1-220; }
  echo "== dh170, Linux x86-64: arg point ...58aa0p+0 and pmin point ...b4f7p-15 with b473, V0 and v1 alike"
}

case $stage in
  setup) setup ;;
  build) build ;;
  libm) libm ;;
  run) run ;;
  all) setup; build; libm; run ;;
esac
