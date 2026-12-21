#!/bin/zsh
# PR 8's checks on the Mac, from hp/ of the worktree, each step's rc in run.out; usage: run.sh STEP...
OUT=/Users/nathan/Source/raw-1239o/I1239-mac/rulings/pr8
RAW=/Users/nathan/Source/choptuik-large-d-raw
PY=/Users/nathan/Source/venv-i1239o/bin/python
cd /Users/nathan/Source/octo-1239/hp
step() {
  local name=$1; shift
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') start $name at $(git rev-parse --short HEAD): $*" >> $OUT/run.out
  nice -n 10 $PY -u "$@" > $OUT/$name.log 2>&1
  local rc=$?
  echo "$(date -u '+%Y-%m-%d %H:%M:%S') $name rc $rc" >> $OUT/run.out
}
for s in "$@"; do
  case $s in
    newton_od) step newton_od newton_od_check.py --threads=3 ;;
    mutate_offset) step mutate_offset newton_od_check.py --threads=3 --mutate=offset ;;
    subspace) step subspace subspace_check.py --threads=3 ;;
    mutate_lu) step mutate_lu subspace_check.py --threads=3 --cases=od --mutate=lu ;;
    mutate_sign) step mutate_sign subspace_check.py --threads=3 --cases=od --mutate=sign ;;
    mutate_seed) step mutate_seed subspace_check.py --threads=3 --cases=od --mutate=seed ;;
    planted) step planted octo_corrector.py planted $RAW T129-win2/chain/anm_pin3_D180.5246.npz --threads 3 --qd 0 \
               --out $OUT/planted ;;
    wall) step wall octo_corrector.py wall $RAW T129-win2/chain2/pred_pin3_D194.2746.npz --threads 3 --out $OUT/wall ;;
    *) echo "unknown step $s" >> $OUT/run.out ;;
  esac
done
echo "$(date -u '+%Y-%m-%d %H:%M:%S') done" >> $OUT/run.out
